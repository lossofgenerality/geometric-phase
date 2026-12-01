/* ===== Sidewinding, as in sidewinding/sidewind_core.wl =====
   © Computational Classnotes · CC BY-NC-SA 4.0
   16 joints alternating yaw and pitch, 17 links, body length 1. Horizontal wave: joint angles Ah (1 + g(s − 1/2)) sin(2π ξ s − τ);
   vertical wave: Av sin(2π ξ r s − τ + φ), which decides contact (a link touches where it is below zc). The body velocity is the one
   that makes the links in contact slip least (viscous-like friction, no inertia); one cycle of τ is the product of its small motions. */
const NJ = 16, ELL = 1 / (NJ + 1), SJ = Array.from({ length: NJ }, (_, i) => (i + 1) / (NJ + 1));
function waves(tau, p) {
  const xv = p.xi * p.ratio, h = [], v = [];
  for (let i = 0; i < NJ; i++) { h.push(p.Ah * (1 + p.grad * (SJ[i] - 0.5)) * Math.sin(2 * Math.PI * p.xi * SJ[i] - tau)); v.push(p.Av * Math.sin(2 * Math.PI * xv * SJ[i] - tau + p.phi)); }
  return [h, v];
}
function backbone(tau, p) {
  const [h] = waves(tau, p); let head = 0; const th = [], pts = [[0, 0]];
  for (let k = 1; k <= NJ + 1; k++) { th.push(head); if (k <= NJ && k % 2 === 1) head += h[k - 1]; }
  for (let k = 0; k <= NJ; k++) { const l = pts[pts.length - 1]; pts.push([l[0] + ELL * Math.cos(th[k]), l[1] + ELL * Math.sin(th[k])]); }
  const mids = [], z = [];
  for (let k = 0; k <= NJ; k++) { mids.push([(pts[k][0] + pts[k + 1][0]) / 2, (pts[k][1] + pts[k + 1][1]) / 2]);
    z.push(p.Av * Math.sin(2 * Math.PI * p.xi * p.ratio * ((k + 0.5) / (NJ + 1)) - tau + p.phi)); }
  return [mids, th, z];
}
function bodyShape(tau, p) {
  const [m, th, z] = backbone(tau, p); const n = m.length;
  let cx = 0, cy = 0, tb = 0; for (let k = 0; k < n; k++) { cx += m[k][0]; cy += m[k][1]; tb += th[k]; } cx /= n; cy /= n; tb /= n;
  const c = Math.cos(-tb), s = Math.sin(-tb);
  return [m.map(([x, y]) => [c * (x - cx) - s * (y - cy), s * (x - cx) + c * (y - cy)]), th.map(a => a - tb), z];
}
function solve3(K, F) {   // Gaussian elimination with partial pivoting
  const A = K.map((r, i) => r.concat([F[i]]));
  for (let c = 0; c < 3; c++) { let piv = c; for (let r = c + 1; r < 3; r++) if (Math.abs(A[r][c]) > Math.abs(A[piv][c])) piv = r; [A[c], A[piv]] = [A[piv], A[c]];
    for (let r = c + 1; r < 3; r++) { const f = A[r][c] / A[c][c]; for (let j = c; j < 4; j++) A[r][j] -= f * A[c][j]; } }
  const x = [0, 0, 0]; for (let r = 2; r >= 0; r--) { let s = A[r][3]; for (let j = r + 1; j < 3; j++) s -= A[r][j] * x[j]; x[r] = s / A[r][r]; }
  return x;
}
function connectionAt(tau, p, o = {}) {   // −𝒜(τ): (v_x, v_y, ω) per unit of wave phase
  const ct = o.ct ?? 1, cn = o.cn ?? 1, zc = o.zc ?? 0, d = 1e-4;
  const [q, a, z] = bodyShape(tau, p), qp = bodyShape(tau + d, p)[0], qm = bodyShape(tau - d, p)[0];
  const K = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], F = [0, 0, 0];
  for (let k = 0; k < q.length; k++) { if (!(z[k] < zc)) continue;
    const M = [[1, 0, -q[k][1]], [0, 1, q[k][0]]], t = [Math.cos(a[k]), Math.sin(a[k])], n = [-t[1], t[0]];
    const W = [[ct*t[0]*t[0] + cn*n[0]*n[0], ct*t[0]*t[1] + cn*n[0]*n[1]], [ct*t[1]*t[0] + cn*n[1]*n[0], ct*t[1]*t[1] + cn*n[1]*n[1]]];
    const dq = [(qp[k][0] - qm[k][0]) / (2*d), (qp[k][1] - qm[k][1]) / (2*d)];
    const WM = [0, 1].map(i => [0, 1, 2].map(j => W[i][0]*M[0][j] + W[i][1]*M[1][j])), Wd = [W[0][0]*dq[0] + W[0][1]*dq[1], W[1][0]*dq[0] + W[1][1]*dq[1]];
    for (let i = 0; i < 3; i++) { for (let j = 0; j < 3; j++) K[i][j] += M[0][i]*WM[0][j] + M[1][i]*WM[1][j]; F[i] += M[0][i]*Wd[0] + M[1][i]*Wd[1]; } }
  return solve3(K, F).map(x => -x);
}
function expSE2([vx, vy, w]) { if (Math.abs(w) < 1e-12) return [vx, vy, w]; const s = Math.sin(w), c = Math.cos(w); return [(s*vx - (1 - c)*vy)/w, ((1 - c)*vx + s*vy)/w, w]; }
function compose([x, y, t], [a, b, u]) { const c = Math.cos(t), s = Math.sin(t); return [x + c*a - s*b, y + s*a + c*b, t + u]; }
const wrap = t => Math.atan2(Math.sin(t), Math.cos(t));   // the angle of a group element, in (−π, π], as the language reads it
function cycle(p, n = 720, o) { let g = [0, 0, 0]; const h = 2 * Math.PI / n;
  for (let k = 1; k <= n; k++) { const xi = connectionAt((k - 0.5) * h, p, o); g = compose(g, expSE2(xi.map(v => v * h))); } return [g[0], g[1], wrap(g[2])]; }
