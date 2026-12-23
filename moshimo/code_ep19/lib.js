// もしも法 新しい形（3DCG）の共通部品：丸い木の人形・文字の板・雪・花火・カメラ
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
export const C = { cream: '#F3E6CB', green: '#1F4A43', red: '#E4532B', gold: '#F2B33D', ink: '#12262B', wood: '#A8713F', woodD: '#6E4526', skin: '#F2C9A2', white: '#FBF6EA' };
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ez = (t, a, d) => { const x = cl((t - a) / d); return x * x * (3 - 2 * x); };
export const eo = (t, a, d) => { const x = cl((t - a) / d); return 1 - (1 - x) ** 3; };
export const back = (t, a, d) => { const x = cl((t - a) / d); return x <= 0 ? 0 : 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2; };
export const lerp = (a, b, k) => a + (b - a) * k;
export const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const MC = {};
export function mat(col, o = {}) {
  const k = col + JSON.stringify(o); if (MC[k]) return MC[k];
  const m = new THREE.MeshStandardMaterial({ color: col, roughness: o.r ?? .82, metalness: o.m ?? 0, side: o.ds ? THREE.DoubleSide : THREE.FrontSide, transparent: !!o.a, opacity: o.a ?? 1 });
  if (o.e) { m.emissive = new THREE.Color(o.e); m.emissiveIntensity = o.ei ?? 1; }
  return MC[k] = m;
}
export function mesh(g, m, x = 0, y = 0, z = 0, sh = true) { const o = new THREE.Mesh(g, typeof m === 'string' ? mat(m) : m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = sh; return o; }
export function box(w, h, d, m, x = 0, y = 0, z = 0, r = 0) { return mesh(r ? new RoundedBoxGeometry(w, h, d, 3, r) : new THREE.BoxGeometry(w, h, d), m, x, y, z); }
export const cyl = (a, b, h, m, x, y, z, s = 20) => mesh(new THREE.CylinderGeometry(a, b, h, s), m, x, y, z);
export const sph = (r, m, x, y, z, s = 18) => mesh(new THREE.SphereGeometry(r, s, Math.max(8, s * .7 | 0)), m, x, y, z);
export const cap = (r, l, m, x, y, z) => mesh(new THREE.CapsuleGeometry(r, l, 5, 12), m, x, y, z);
export const G = (...c) => { const g = new THREE.Group(); c.flat().forEach(o => o && g.add(o)); return g; };
export const at = (o, x, y, z, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; return o; };
export const FONT = '"Noto Sans CJK JP"';
// 文字の板。draw(ctx,w,h) で好きに描く
export function panel(w, h, px, draw, o = {}) {
  const c = document.createElement('canvas'); c.width = Math.round(w * px); c.height = Math.round(h * px); const x = c.getContext('2d'); draw(x, c.width, c.height);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  const m = o.lit ? new THREE.MeshStandardMaterial({ map: t, roughness: .9, transparent: !!o.a }) : new THREE.MeshBasicMaterial({ map: t, transparent: !!o.a, toneMapped: false });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); p.userData = { x, c, t, redraw(f) { x.clearRect(0, 0, c.width, c.height); f(x, c.width, c.height); t.needsUpdate = true; } }; p.receiveShadow = !!o.lit; return p;
}
export function tx(x, s, cx, cy, size, col, al = 'center', w = 900) { x.font = `${w} ${size}px ${FONT}`; x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy + size * .04); }
export function sign(s, w, h, bg, fg, o = {}) { return panel(w, h, o.px ?? 200, (x, W, H) => { x.fillStyle = bg; x.fillRect(0, 0, W, H); if (o.bd) { x.strokeStyle = o.bd; x.lineWidth = H * .05; x.strokeRect(H * .05, H * .05, W - H * .1, H - H * .1); } const L = s.split('\n'), z = Math.min(H / L.length * .68, W / Math.max(...L.map(q => q.length)) * .9); L.forEach((q, i) => tx(x, q, W / 2, H * (i + .5) / L.length, z, fg)); }, { lit: !o.glow }); }
let GT; export function glow(col, s, x, y, z, op = .8) {
  if (!GT) { const c = document.createElement('canvas'); c.width = c.height = 128; const q = c.getContext('2d'); const g = q.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.3, 'rgba(255,255,255,.45)'); g.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = g; q.fillRect(0, 0, 128, 128); GT = new THREE.CanvasTexture(c); }
  const p = new THREE.Sprite(new THREE.SpriteMaterial({ map: GT, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: op })); p.scale.setScalar(s); p.position.set(x, y, z); return p;
}
// ---- 人形（丸い木の人形ふう。身長約1.65）
const HAIRG = new THREE.SphereGeometry(.385, 22, 14, 0, Math.PI * 2, 0, 1.62);
const bodyG = new THREE.LatheGeometry([[0, 0], [.2, 0], [.265, .04], [.275, .16], [.25, .36], [.205, .54], [.15, .62], [0, .64]].map(p => new THREE.Vector2(...p)), 22);
export function doll(o = {}) {
  const g = new THREE.Group(), skin = o.skin ?? C.skin, coat = o.coat ?? C.green, hair = o.hair ?? '#3A2A20', pant = o.pant ?? '#2E3440';
  const up = new THREE.Group(); g.add(up);
  const leg = s => { const p = G(cap(.085, .2, pant, 0, -.16, 0), box(.17, .1, .26, o.shoe ?? '#5A3A26', 0, -.33, .04, .045)); p.position.set(s * .11, .38, 0); g.add(p); return p; };
  const L = leg(-1), R = leg(1);
  up.add(mesh(bodyG, coat, 0, .33, 0));
  if (o.apron) up.add(at(box(.34, .4, .05, o.apron, 0, 0, 0, .02), 0, .58, .245));
  else for (let i = 0; i < 3; i++) up.add(sph(.022, C.cream, 0, .52 + i * .13, .268 - i * .02, 8));
  if (o.scarf) { const s = mesh(new THREE.TorusGeometry(.17, .065, 10, 22), o.scarf, 0, .96, .01); s.rotation.x = Math.PI / 2; up.add(s); const e = box(.11, .3, .05, o.scarf, .09, .8, .24, .02); e.rotation.z = -.12; up.add(e); }
  const arm = s => { const p = G(cap(.068, .27, coat, 0, -.17, 0), sph(.078, skin, 0, -.38, 0, 12)); p.position.set(s * .235, .87, 0); p.rotation.z = s * .22; up.add(p); return p; };
  const aL = arm(-1), aR = arm(1);
  const head = new THREE.Group(); head.position.set(0, 1.0, 0); up.add(head);
  const H = .3; head.add(sph(.36, skin, 0, H, 0, 24));
  for (const s of [-1, 1]) head.add(sph(.065, skin, s * .355, H - .02, 0, 10));
  if (o.style !== 'bald') { const h = mesh(HAIRG, mat(hair, { ds: 1 }), 0, H + .015, 0); h.rotation.x = -.42; head.add(h); for (const [x, y, z, r] of [[-.17, .24, .25, .13], [.03, .27, .27, .13], [.2, .22, .23, .11]]) { const q = sph(r, hair, x, H + y, z, 10); q.scale.set(1.2, .6, .7); head.add(q); } }
  if (o.style === 'bob') { const q = sph(.38, hair, 0, H - .08, -.1, 18); q.scale.set(1.08, 1.05, .82); head.add(q); }
  if (o.style === 'bun') { head.add(sph(.15, hair, 0, H + .4, -.16, 14)); const q = sph(.36, hair, 0, H - .02, -.09, 16); q.scale.set(1.03, .9, .85); head.add(q); }
  if (o.style === 'tail') { const q = cap(.09, .26, hair, 0, H + .02, -.42); q.rotation.x = .4; head.add(q); }
  if (o.style === 'bald') for (const s of [-1, 1]) { const q = sph(.14, hair, s * .3, H + .02, -.1, 10); q.scale.set(.6, 1, 1.3); head.add(q); }
  if (o.hat) { const q = mesh(new THREE.SphereGeometry(.4, 20, 10, 0, 7, 0, 1.45), mat(o.hat, { ds: 1 }), 0, H + .06, 0); q.rotation.x = -.2; head.add(q); head.add(sph(.09, C.cream, 0, H + .49, -.09, 10)); }
  const E = [], B = [];
  for (const s of [-1, 1]) { const e = sph(.042, '#1D1613', s * .13, H - .01, .335, 12); e.scale.set(.85, 1.25, .5); head.add(e); E.push(e); const w = sph(.013, mat('#ffffff', { e: '#ffffff' }), s * .13 + .012, H + .015, .358, 6); head.add(w); const b = box(.1, .022, .02, o.brow ?? hair, s * .135, H + .1, .338, .008); head.add(b); B.push(b); const c = mesh(new THREE.CircleGeometry(.05, 14), mat('#EF8E6B', { a: .55 }), s * .215, H - .085, .292, false); c.rotation.y = s * .62; head.add(c); }
  if (o.glasses) for (const s of [-1, 1]) head.add(mesh(new THREE.TorusGeometry(.078, .011, 8, 20), '#2b2b2b', s * .13, H - .01, .36));
  const M = {}; const mm = '#7A2E22';
  { const t = (r, a, rz, y) => { const q = mesh(new THREE.TorusGeometry(r, .013, 8, 16, a), mm, 0, y, .338); q.rotation.z = rz; return q; }; M.smile = t(.065, Math.PI * .8, Math.PI * 1.1, H - .1); M.sad = t(.06, Math.PI * .7, Math.PI * .15, H - .18); M.flat = box(.09, .016, .02, mm, 0, H - .14, .342, .006); const o1 = sph(.05, mm, 0, H - .145, .325, 12); o1.scale.set(.8, 1.1, .5); M.o = o1; const lg = mesh(new THREE.CircleGeometry(.075, 16, Math.PI, Math.PI), mat(mm, { ds: 1 }), 0, H - .1, .352); M.laugh = lg; }
  Object.values(M).forEach(q => head.add(q));
  g.userData = { L, R, aL, aR, head, up, E, B, M, seed: o.seed ?? 1 };
  g.face = f => { for (const k in M) M[k].visible = k === f; const d = { sad: .32, o: -.12, smile: -.05, flat: .08, laugh: -.12 }[f] ?? 0; B[0].rotation.z = d; B[1].rotation.z = -d; const y = f === 'o' ? .13 : .1; B.forEach(b => b.position.y = H + y); return g; };
  g.blink = t => { const p = (t * .9 + g.userData.seed * 1.7) % 3.1, k = p < .13 ? .12 : 1; E.forEach(e => e.scale.y = 1.25 * k); return g; };
  g.walk = (t, sp = 7, amp = .6) => { const s = Math.sin(t * sp + g.userData.seed); L.rotation.x = s * amp; R.rotation.x = -s * amp; aL.rotation.x = -s * amp * .8; aR.rotation.x = s * amp * .8; up.position.y = Math.abs(Math.cos(t * sp + g.userData.seed)) * .05; up.rotation.z = s * .035; return g; };
  g.idle = t => { const s = Math.sin(t * 1.9 + g.userData.seed * 2); up.scale.y = 1 + s * .008; head.rotation.z = s * .02; return g.blink(t); };
  g.legs = v => { L.visible = R.visible = v; return g; };
  g.face(o.face ?? 'smile'); return g;
}
export function bag(col = C.red, s = 1, label = 'SALE') { const g = G(box(.3, .34, .14, col, 0, -.2, 0, .015), sign(label, .2, .1, C.cream, col)); g.children[1].position.set(0, -.2, .073); const h = mesh(new THREE.TorusGeometry(.07, .01, 6, 14, Math.PI), '#efe3c8', 0, -.03, 0); g.add(h); g.scale.setScalar(s); return g; }
export function gift(w, h, d, col, rib) { return G(box(w, h, d, col, 0, h / 2, 0, .02), box(w * .16, h * 1.02, d * 1.02, rib, 0, h / 2, 0), box(w * 1.02, h * 1.02, d * .16, rib, 0, h / 2, 0), ...[-1, 1].map(s => { const q = mesh(new THREE.TorusGeometry(w * .16, w * .045, 8, 14), rib, s * w * .15, h + w * .1, 0); q.rotation.y = .5 * s; return q; })); }
let ST; const dot = () => { if (!ST) { const c = document.createElement('canvas'); c.width = c.height = 32; const q = c.getContext('2d'); q.fillStyle = '#fff'; q.beginPath(); q.arc(16, 16, 14, 0, 7); q.fill(); ST = new THREE.CanvasTexture(c) } return ST };
export function snow(n, w, h, d, sz = .05) { const g = new THREE.BufferGeometry(), p = new Float32Array(n * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const o = new THREE.Points(g, new THREE.PointsMaterial({ map: dot(), color: '#ffffff', size: sz, transparent: true, opacity: .85, depthWrite: false })); o.frustumCulled = false; o.tick = t => { for (let i = 0; i < n; i++) { p[i * 3] = (rnd(i) - .5) * w + Math.sin(t * .7 + i) * .2; p[i * 3 + 1] = h - ((rnd(i + 999) * h + t * (.55 + rnd(i + 5) * .5)) % h); p[i * 3 + 2] = (rnd(i + 77) - .5) * d; } g.attributes.position.needsUpdate = true; }; o.tick(0); return o; }
export function lights(s, { sky = '#8fb3c9', gr = '#4a3524', hi = .9, key = '#ffe2b8', ki = 2, kp = [3, 6, 4], tgt = [0, 0, 0], sz = 7, bias = -.0008 } = {}) { const h = new THREE.HemisphereLight(sky, gr, hi); const k = new THREE.DirectionalLight(key, ki); k.position.set(...kp); k.target.position.set(...tgt); k.castShadow = true; k.shadow.mapSize.set(1536, 1536); const c = k.shadow.camera; c.left = c.bottom = -sz; c.right = c.top = sz; c.near = .1; c.far = 40; k.shadow.bias = bias; k.shadow.normalBias = .03; k.shadow.radius = 4; s.add(h, k, k.target); return { h, k }; }
export function pt(s, col, i, x, y, z, d = 8) { const p = new THREE.PointLight(col, i, d, 1.6); p.position.set(x, y, z); s.add(p); return p; }
export const cam = (fov = 40) => new THREE.PerspectiveCamera(fov, 9 / 16, .05, 120);
// カメラ：始点→終点、見る先 始点→終点
export function shot(c, k, p0, p1, l0, l1, t = 0, sh = .012) { c.position.set(...p0.map((v, i) => lerp(v, p1[i], k))); c.position.x += Math.sin(t * 1.3) * sh; c.position.y += Math.sin(t * 1.7 + 1) * sh; c.lookAt(...l0.map((v, i) => lerp(v, l1[i], k))); }
