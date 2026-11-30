/* ===== The bundle picture (Kelly and Murray, Figure 2), for every system =====
   © Computational Classnotes · CC BY-NC-SA 4.0
   Q = M × G drawn as the shape space M (a sheet) with a fibre {x} × G standing over each shape.
   The gait c(t) is a loop in M; its horizontal lift c*(t) climbs the fibres as the connection dictates
   (g' = g ξ, ξ = −A(x) x', eq. 29). The lift does not close: on the starting fibre the gap between c*(0)
   and c*(1) is the geometric phase h = g(0)⁻¹ g(1). The motion increment is the same h seen from the world. */
const GP_SYSTEMS = (() => {
  const TAU = 2 * Math.PI, ease = u => u * u * (3 - 2 * u);
  const polygon = V => { const n = V.length; return s => { s = ((s % 1) + 1) % 1; const k = Math.min(n - 1, Math.floor(s * n)), u = ease(s * n - k), a = V[k], b = V[(k + 1) % n]; return a.map((v, i) => v + u * (b[i] - v)); }; };
  return [
    { id: 'sphere', name: 'Parallel transport on a sphere', group: 'SO(2)', axes: ['longitude φ', 'colatitude θ₀'], fibres: ['α'], fibreIdx: [2], fibre: 0, th0: Math.PI / 3,
      shape: s => [TAU * s, Math.PI / 3],
      lift: (s, sys) => [0, 0, -TAU * s * Math.cos(sys.th0)],
      note: 'The fibre is the angle α of the carried vector against the local frame. Round a circle of latitude it falls behind by 2π cos θ₀, which modulo 2π is the solid angle 2π(1 − cos θ₀) of the cap.' },
    { id: 'twowheel', name: 'Two-wheeled robot', group: 'SE(2)', axes: ['φ₁ = (ψ₁+ψ₂)/2', 'φ₂ = (ψ₁−ψ₂)/2'], fibres: ['x', 'y', 'θ'], fibre: 1,
      shape: s => [0.5 * (Math.cos(TAU * s) - 1), 0.5 * Math.sin(TAU * s)], xi: (x, d) => [d[0], 0, d[1]],
      note: 'Roll and turn in a circle of shapes: the curvature (0, ab, 0) points sideways, so the lift climbs the y fibre.' },
    { id: 'car', name: 'Kinematic car: parallel parking', group: 'SE(2)', axes: ['steering φ', 'drive ψ'], fibres: ['x', 'y', 'θ'], fibre: 1,
      shape: s => [0.4 * Math.sin(2 * TAU * s), 1 - Math.cos(TAU * s)], xi: (x, d) => [d[1], 0, Math.tan(x[0]) * d[1]],
      note: 'A figure eight of steering and driving. Its two lobes enclose curvature of opposite sign in θ, which cancels, and leave a pure sideways step in y.' },
    { id: 'fixed', name: 'Robot with fixed orientation', group: 'SE(2)', axes: ['steering θ', 'rolling ψ'], fibres: ['x', 'y', 'θ'], fibre: 1,
      shape: s => [Math.sin(TAU * s), 1 - Math.cos(TAU * s)], xi: (x, d) => [Math.cos(x[0]) * d[1], Math.sin(x[0]) * d[1], 0],
      note: 'The Lissajous gait 1–1 of Figure 10. G reduces to the translations ℝ², so the phase is the area integral of the curvature.' },
    { id: 'space', name: 'Planar space robot', group: 'SO(2)', axes: ['left arm ψ₁', 'right arm ψ₂'], fibres: ['x', 'y', 'θ'], fibre: 2,
      shape: polygon([[0, -1.2], [1.2, -1.2], [1.2, 0], [0, 0]]),
      xi: (x, d) => { const D = 3.5 + Math.cos(x[0]) + Math.cos(x[1]); return [0, 0, -(((1 + 0.5 * Math.cos(x[0])) / D) * d[0] + ((1 + 0.5 * Math.cos(x[1])) / D) * d[1])]; },
      note: 'Zero angular momentum makes the connection. The body angle swings far during the stroke and comes back short by −0.0867 rad: the phase is a small remainder of a large excursion.' },
    { id: 'inchworm', name: 'Inchworm: the caterpillar gait', group: 'ℝ', axes: ['rear contact l_r', 'hump span l_h'], fibres: ['x', 'y', 'θ'], fibre: 0,
      shape: polygon([[0, 1 / 3, 1 / 3], [0, 1 / 6, 1 / 3], [2 / 3, 1 / 6, 1 / 3], [2 / 3, 1 / 3, 1 / 3]]),
      xi: (x, d) => { const f = (1 - x[0] - x[2]) / (1 - x[2]); return [-f * (d[1] - d[2]), 0, 0]; },
      note: 'Three legs of the square move nothing: the lift runs flat. One leg carries the hump, and the lift climbs 1/6.' },
    { id: 'sidewinder', name: 'Sidewinding snake', group: 'ℝ²', axes: ['rear contact l_r', 'hump span l_h'], fibres: ['x', 'y', 'θ'], fibre: 0,
      shape: polygon([[0, 1 / 3, 0, 1 / 3], [0, 0, 1 / 6, 1 / 3], [2 / 3, 0, 1 / 6, 1 / 3], [2 / 3, 1 / 3, 0, 1 / 3]]),
      xi: (x, d) => { const f = (1 - x[0] - x[3]) / (1 - x[3]); return [-f * (d[1] - d[3]), -f * d[2], 0]; },
      note: 'The hump is lifted and shifted sideways, carried, and laid down: the lift gains 1/3 in x and −1/6 in y.' },
    { id: 'tripod', name: 'Six-legged tripod gait', group: 'SE(2)', axes: ['leg angle φ₁', 'leg height h₁'], proj: [0, 2], fibres: ['x', 'y', 'θ'], fibre: 0, start: [0, 0, -0.032],
      shape: s => { const t = TAU * s, h = (1 + Math.tanh(6 * Math.sin(t))) / 2; return [0.16 * (1 - Math.cos(t)), 0.16 * (1 + Math.cos(t)), h, 1 - h]; },
      xi: (x, d) => { const a = x[2] > x[3] ? x[2] - x[3] : 0, b = x[3] > x[2] ? x[3] - x[2] : 0; return [a * d[0] + b * d[1], 0, 0.2 * (a * d[0] - b * d[1])]; },
      note: 'Legs 1-4-5 and 2-3-6 alternate: each tripod sweeps back while on the ground and forward in the air. The lift climbs in x on every stride; the small start angle −0.032 balances the turn.' }
  ];
})();

function makeBundle(el, opts = {}) {
  const THREE = window.THREE, TAU = 2 * Math.PI;
  const C = Object.assign({ base: 0xd9d4cc, ink: 0x1d1b19, lift: 0xc8371e, loop: 0x2c6db0, gap: 0x15803d, fibre: 0x8a847c, bg: null, text: '#1d1b19' }, opts.colors || {});
  const r = new THREE.WebGLRenderer({ antialias: true, alpha: true }); r.setPixelRatio(Math.min(devicePixelRatio, 2)); el.prepend(r.domElement);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(36, 1, 0.01, 100); cam.position.set(4.8, 3.9, 6.3);
  const ctl = new THREE.OrbitControls(cam, r.domElement); ctl.target.set(0, 1.2, 0); ctl.enableDamping = true;
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8f877c, 0.9)); const sun = new THREE.DirectionalLight(0xffffff, 0.5); sun.position.set(3, 6, 4); scene.add(sun);
  let world = new THREE.Group(); scene.add(world);
  const st = { sys: null, path: null, n: 1200, cycles: 3, k: 0, s: 0, visible: true, mark: null, markB: null, extent: null };

  function label(text, size = 0.28, color = C.text) {
    const cv = document.createElement('canvas'), g = cv.getContext('2d'), f = 64; g.font = `italic 600 ${f}px "Times New Roman", serif`;
    const w = Math.ceil(g.measureText(text).width) + 16; cv.width = w; cv.height = f + 24; g.font = `italic 600 ${f}px "Times New Roman", serif`; g.fillStyle = color; g.textBaseline = 'middle'; g.fillText(text, 8, cv.height / 2);
    const tex = new THREE.CanvasTexture(cv); tex.minFilter = THREE.LinearFilter; const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: false, transparent: true }));
    sp.scale.set(size * w / cv.height, size, 1); sp.renderOrder = 5; return sp;
  }
  const line = (pts, color, opt = {}) => { const g = new THREE.BufferGeometry().setFromPoints(pts);
    const m = opt.dashed ? new THREE.LineDashedMaterial({ color, dashSize: 0.06, gapSize: 0.05, transparent: true, opacity: opt.opacity ?? 1 }) : new THREE.LineBasicMaterial({ color, transparent: true, opacity: opt.opacity ?? 1 });
    const L = new THREE.Line(g, m); if (opt.dashed) L.computeLineDistances(); return L; };
  const tube = (pts, rad, color, opacity = 1) => new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), Math.max(64, pts.length), rad, 8, false), new THREE.MeshStandardMaterial({ color, roughness: 0.5, transparent: opacity < 1, opacity }));
  const ball = (p, rad, color) => { const m = new THREE.Mesh(new THREE.SphereGeometry(rad, 20, 14), new THREE.MeshStandardMaterial({ color })); m.position.copy(p); return m; };
  const arrowUp = (from, to, color) => { const d = new THREE.Vector3().subVectors(to, from), L = d.length(); if (L < 1e-4) return new THREE.Group();
    return new THREE.ArrowHelper(d.clone().normalize(), from, L, color, Math.min(0.16, L * 0.45), Math.min(0.1, L * 0.3)); };

  /* integrate the lift over several cycles: g' = g ξ in SE(2) coordinates */
  function integrate(sys) {
    const N = st.n * st.cycles, out = [(sys.start || [0, 0, 0]).slice()];
    if (sys.lift) { for (let i = 1; i <= N; i++) out.push(sys.lift(i / st.n, sys)); return out; }
    const sh = sys.shape, d = s => { const h = 1e-5, a = sh(s + h), b = sh(s - h); return a.map((v, i) => (v - b[i]) / (2 * h)); };
    const f = (s, g) => { const xi = sys.xi(sh(s), d(s)), c = Math.cos(g[2]), sn = Math.sin(g[2]); return [c * xi[0] - sn * xi[1], sn * xi[0] + c * xi[1], xi[2]]; };
    let g = (sys.start || [0, 0, 0]).slice(); const h = 1 / st.n;
    for (let i = 0; i < N; i++) { const s = i * h, k1 = f(s, g), k2 = f(s + h / 2, g.map((v, j) => v + h / 2 * k1[j])), k3 = f(s + h / 2, g.map((v, j) => v + h / 2 * k2[j])), k4 = f(s + h, g.map((v, j) => v + h * k3[j]));
      g = g.map((v, j) => v + h / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j])); out.push(g); }
    return out;
  }
  const relative = (a, b) => { const c = Math.cos(a[2]), s = Math.sin(a[2]), dx = b[0] - a[0], dy = b[1] - a[1]; return [c * dx + s * dy, -s * dx + c * dy, b[2] - a[2]]; };

  function build() {
    scene.remove(world); world = new THREE.Group(); scene.add(world);
    const sys = st.sys, P = st.path, k = (sys.fibreIdx || [0, 1, 2])[st.k], n = st.n;
    /* the base: the loop scaled into a sheet of half-width 1.5 */
    const pj = sys.proj || [0, 1], raw = []; for (let i = 0; i <= 240; i++) { const x = sys.shape(i / 240); raw.push([x[pj[0]], x[pj[1]]]); }
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity; raw.forEach(([a, b]) => { x0 = Math.min(x0, a); x1 = Math.max(x1, a); y0 = Math.min(y0, b); y1 = Math.max(y1, b); });
    const sc = 2.2 / Math.max(x1 - x0, y1 - y0, 1e-6), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
    const B = sys.id === 'sphere' ? (s => { const a = TAU * s, rr = 1.1 * Math.sin(sys.th0) + 0.2; return new THREE.Vector3(rr * Math.cos(a), 0, -rr * Math.sin(a)); })
      : (s => { const x = sys.shape(s); return new THREE.Vector3((x[pj[0]] - cx) * sc, 0, -(x[pj[1]] - cy) * sc); });
    /* the sheet M: a soft blob under the loop, like Figure 2 */
    const blob = new THREE.Shape(); for (let i = 0; i <= 64; i++) { const a = TAU * i / 64, rr = 2.15 + 0.22 * Math.sin(3 * a + 0.7) + 0.12 * Math.cos(5 * a); const px = rr * 1.12 * Math.cos(a), py = rr * Math.sin(a); i ? blob.lineTo(px, py) : blob.moveTo(px, py); }
    const sheet = new THREE.Mesh(new THREE.ShapeGeometry(blob), new THREE.MeshStandardMaterial({ color: C.base, roughness: 1, side: THREE.DoubleSide, transparent: true, opacity: 0.85 }));
    sheet.rotation.x = -Math.PI / 2; world.add(sheet);
    const edge = []; for (let i = 0; i <= 64; i++) { const a = TAU * i / 64, rr = 2.15 + 0.22 * Math.sin(3 * a + 0.7) + 0.12 * Math.cos(5 * a); edge.push(new THREE.Vector3(rr * 1.12 * Math.cos(a), 0.002, -rr * Math.sin(a))); }
    world.add(line(edge, C.ink, { opacity: 0.7 }));
    /* the gait c(t) in M */
    const base = []; for (let i = 0; i <= 240; i++) base.push(B(i / 240).setY(0.004));
    world.add(tube(base, 0.018, C.loop));
    /* fibre heights: the chosen fibre coordinate, scaled to fit three cycles */
    let lo = 0, hi = 0; P.forEach(g => { lo = Math.min(lo, g[k]); hi = Math.max(hi, g[k]); });
    const span = Math.max(hi - lo, 1e-6), hs = 2.4 / span, H = v => 0.35 + (v - lo) * hs;
    st.extent = { lo, hi, hs, H, B };
    /* fibres {x} × G at a few shapes, and the starting fibre in ink */
    [0.125, 0.375, 0.625, 0.875].forEach(s => { const p = B(s); world.add(line([p.clone().setY(-0.25), p.clone().setY(3.05)], C.fibre, { opacity: 0.55 })); });
    const p0 = B(0); world.add(line([p0.clone().setY(-0.25), p0.clone().setY(3.1)], C.ink));
    const lf = label("{x} × G", 0.26); lf.position.copy(p0).setY(3.25); world.add(lf);
    /* the horizontal lift c*(t): the first cycle bold, the next ones faint */
    for (let c = 0; c < st.cycles; c++) {
      const pts = []; for (let i = c * n; i <= (c + 1) * n; i += 4) pts.push(B((i % n) / n).setY(H(P[i][k])));
      world.add(c === 0 ? tube(pts, 0.022, C.lift) : tube(pts, 0.012, C.lift, 0.35));
    }
    /* projections π from the lift to the base */
    [0.25, 0.5, 0.75].forEach(s => { const i = Math.round(s * n), q = B(s); world.add(line([q.clone().setY(H(P[i][k])), q.clone().setY(0.01)], C.ink, { dashed: true, opacity: 0.6 })); });
    const ip = Math.round(0.5 * n), lp = label('π', 0.22); lp.position.copy(B(0.5)).setY(H(P[ip][k]) / 2).add(new THREE.Vector3(0.14, 0, 0)); world.add(lp);
    /* the gap on the starting fibre: the geometric phase h, and the cycles that follow */
    const a = p0.clone().setY(H(P[0][k])), b = p0.clone().setY(H(P[n][k]));
    world.add(ball(a, 0.05, C.ink)); world.add(ball(b, 0.06, C.gap));
    for (let c = 2; c <= st.cycles; c++) world.add(ball(p0.clone().setY(H(P[c * n][k])), 0.035, C.gap));
    const gapA = arrowUp(a, b, C.gap); world.add(gapA);
    const lh = label('h', 0.26, '#15803d'); lh.position.copy(a.clone().lerp(b, 0.5)).add(new THREE.Vector3(-0.22, 0, 0)); world.add(lh);
    const lc = label("c(t)", 0.28); lc.position.copy(B(0.62)).add(new THREE.Vector3(0.2, 0.06, 0.1)); world.add(lc);
    const i3 = Math.round(0.38 * n), ls = label("c*(t)", 0.28, '#c8371e'); ls.position.copy(B(0.38)).setY(H(P[i3][k]) + 0.2); world.add(ls);
    const lm = label('M', 0.28); lm.position.set(2.2, 0.05, -1.4); world.add(lm);
    /* moving points */
    st.mark = ball(a.clone(), 0.055, C.lift); st.markB = ball(p0.clone().setY(0.01), 0.045, C.loop); world.add(st.mark, st.markB);
  }
  function set(sys, extra = {}) {
    st.sys = Object.assign({}, sys, extra); if (extra.k !== undefined) st.k = extra.k; else st.k = sys.fibre ?? 0;
    st.path = integrate(st.sys); build(); return info();
  }
  function setFibre(k) { st.k = k; build(); }
  function info() {
    const P = st.path, n = st.n, h = relative(P[0], P[n]), world1 = [P[n][0] - P[0][0], P[n][1] - P[0][1], P[n][2] - P[0][2]];
    return { phase: h, increment: world1, cycles: [1, 2, 3].map(c => P[c * n]) };
  }
  function setS(s) {
    if (!st.path) return; s = ((s % st.cycles) + st.cycles) % st.cycles; st.s = s;
    const i = Math.min(st.path.length - 1, Math.round(s * st.n)), u = (i % st.n) / st.n, E = st.extent;
    st.mark.position.copy(E.B(u)).setY(E.H(st.path[i][(st.sys.fibreIdx || [0, 1, 2])[st.k]])); st.markB.position.copy(E.B(u)).setY(0.01);
  }
  const loop = () => { if (st.visible && el.offsetParent !== null) { const w = el.clientWidth, h = el.clientHeight;
      if (w > 10 && (r.domElement.width !== Math.floor(w * r.getPixelRatio()) || r.domElement.height !== Math.floor(h * r.getPixelRatio()))) { r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
      ctl.update(); r.render(scene, cam); } requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
  return { set, setFibre, setS, info, state: st };
}
