/* ===== Spider walking, as in spider/spider_core.wl =====
   © Computational Classnotes · CC BY-NC-SA 4.0
   Eight legs on the prosoma, lengths in body lengths. Each leg's own phase s = (τ − φᵢ) mod 2π: on the ground for s < 2πD, the foot
   swept back from +A to −A by half a cosine, then carried forward in the air. The body velocity is the one that makes the feet on the
   ground slip least (viscous-like friction, no inertia); one stride of τ is the product of its small motions. */
const LEGS = ["L1", "L2", "L3", "L4", "R1", "R2", "R3", "R4"];
const HIPX = [0.12, 0.04, -0.04, -0.12], BETA = [50, 80, 105, 135].map(d => d * Math.PI / 180), REACH = [1.0, 0.85, 0.8, 1.0];
const HIPS = HIPX.map(x => [x, 0.1]).concat(HIPX.map(x => [x, -0.1])), SIDES = [1, 1, 1, 1, -1, -1, -1, -1];
const PHASES = { tetrapod: [0, 1, 0, 1, 1, 0, 1, 0].map(v => v * Math.PI), wave: [3, 2, 1, 0, 1, 0, 3, 2].map(v => v * Math.PI / 2) };
const TWO_PI = 2 * Math.PI;
function legPhase(tau, i, p) { const s = (tau - PHASES[p.gait][i]) % TWO_PI; return s < 0 ? s + TWO_PI : s; }
function stanceQ(tau, i, p) { return !(p.lost || []).includes(LEGS[i]) && (p.lift === false || legPhase(tau, i, p) < TWO_PI * p.duty); }
function legAmp(i, p) { return p.A * (1 - Math.max(0, -SIDES[i] * p.k)); }   // k > 0 shortens the right legs' sweep (k = 1 holds them, k = 2 reverses them); no leg ever sweeps more than A
function swingAngle(tau, i, p) { const s = legPhase(tau, i, p), D = p.duty;
  return legAmp(i, p) * (s < TWO_PI * D ? Math.cos(s / (2 * D)) : -Math.cos((s - TWO_PI * D) / (2 * (1 - D)))); }
function footHeight(tau, i, p) { const s = legPhase(tau, i, p), D = p.duty;
  return stanceQ(tau, i, p) ? 0 : 0.16 * Math.sin(Math.PI * (s - TWO_PI * D) / (TWO_PI * (1 - D))); }
function foot(tau, i, p) { const j = i % 4, a = BETA[j] - swingAngle(tau, i, p);
  return [HIPS[i][0] + REACH[j] * Math.cos(a), HIPS[i][1] + SIDES[i] * REACH[j] * Math.sin(a)]; }
function solve3(K, F) {   // Gaussian elimination with partial pivoting
  const A = K.map((r, i) => r.concat([F[i]]));
  for (let c = 0; c < 3; c++) { let piv = c; for (let r = c + 1; r < 3; r++) if (Math.abs(A[r][c]) > Math.abs(A[piv][c])) piv = r; [A[c], A[piv]] = [A[piv], A[c]];
    for (let r = c + 1; r < 3; r++) { const f = A[r][c] / A[c][c]; for (let j = c; j < 4; j++) A[r][j] -= f * A[c][j]; } }
  const x = [0, 0, 0]; for (let r = 2; r >= 0; r--) { let s = A[r][3]; for (let j = r + 1; j < 3; j++) s -= A[r][j] * x[j]; x[r] = s / A[r][r]; }
  return x;
}
function connectionAt(tau, p) {   // −𝒜(τ): (v_x, v_y, ω) per unit of gait phase
  const d = 1e-5, K = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], F = [0, 0, 0];
  for (let i = 0; i < 8; i++) { if (!stanceQ(tau, i, p)) continue;
    const q = foot(tau, i, p), qp = foot(tau + d, i, p), qm = foot(tau - d, i, p), dq = [(qp[0] - qm[0]) / (2 * d), (qp[1] - qm[1]) / (2 * d)];
    const M = [[1, 0, -q[1]], [0, 1, q[0]]];
    for (let a = 0; a < 3; a++) { for (let b = 0; b < 3; b++) K[a][b] += M[0][a] * M[0][b] + M[1][a] * M[1][b]; F[a] += M[0][a] * dq[0] + M[1][a] * dq[1]; } }
  return solve3(K, F).map(x => -x);
}
function expSE2([vx, vy, w]) { if (Math.abs(w) < 1e-12) return [vx, vy, w]; const s = Math.sin(w), c = Math.cos(w); return [(s*vx - (1 - c)*vy)/w, ((1 - c)*vx + s*vy)/w, w]; }
function compose([x, y, t], [a, b, u]) { const c = Math.cos(t), s = Math.sin(t); return [x + c*a - s*b, y + s*a + c*b, t + u]; }
const wrap = t => Math.atan2(Math.sin(t), Math.cos(t));
function stride(p, n = 720) { let g = [0, 0, 0]; const h = TWO_PI / n;
  for (let k = 1; k <= n; k++) { const xi = connectionAt((k - 0.5) * h, p); g = compose(g, expSE2(xi.map(v => v * h))); } return [g[0], g[1], wrap(g[2])]; }
if (typeof module !== "undefined") module.exports = { stride, connectionAt, foot, stanceQ, swingAngle, HIPS, LEGS };
