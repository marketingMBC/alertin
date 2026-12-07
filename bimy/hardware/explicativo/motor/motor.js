// motor.js · Escenario 3D por scroll de Meta Build City (web-3d-scroll-mbc)
// Destilado de bimy/landing/v3 (27-nov-2026). Un renderer fijo, un registro de escenas,
// scroll → progreso por sección, fundido entre escenas, una escena activa, pausa fuera de vista,
// prefers-reduced-motion = cuadros fijos. THREE se inyecta: sirve igual con importmap (HTML
// autocontenido) que con `import('three')` en Next.js.
//
// Uso mínimo:
//   const st = crearEscenario({ THREE, canvas: document.querySelector('#gl') });
//   st.registrar('hero', ctx => ({ scene, camera, update(p, dt, t) {...}, rmP: .6 }));
//   st.iniciar();
//
// Contrato de una escena (lo que devuelve la fábrica):
//   scene, camera      obligatorios (PerspectiveCamera)
//   update(p, dt, t)   p = progreso 0..1 de la sección (suavizado), dt en s, t = reloj acumulado
//   rmP                progreso del cuadro fijo con movimiento reducido (default .6)
//   off()              [ox, oy] desplaza el sujeto para dejar aire al texto (default [0,0])
//   cortes             cortes de tarjetas, ej. [0,.2,.45,.7,1] (o data-cortes en la sección)
//   dispose()          liberar lo que no sea geometría/material/textura de la escena

export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const eo = t => 1 - (1 - t) ** 3;
export const eio = t => (t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
export const ss = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
// ventana: sube entre a-b, baja entre c-d (para que algo aparezca y desaparezca dentro de la sección)
export const win = (a, b, c, d, x) => ss(a, b, x) * (1 - ss(c, d, x));

// Camino de cámara por fotogramas clave: K = [{p, pos:[x,y,z], at:[x,y,z]}, ...] ordenado por p.
// f > 1 aleja la cámara (útil en vertical: f = retrato()).
export function camPath(cam, K, p, f = 1) {
  let i = 0; while (i < K.length - 2 && p > K[i + 1].p) i++;
  const a = K[i], b = K[i + 1], t = eio(cl((p - a.p) / (b.p - a.p)));
  const A = [0, 1, 2].map(k => lerp(a.at[k], b.at[k], t));
  const P = [0, 1, 2].map(k => A[k] + (lerp(a.pos[k], b.pos[k], t) - A[k]) * f);
  cam.position.set(P[0], P[1], P[2]); cam.lookAt(A[0], A[1], A[2]);
}

export function crearEscenario({
  THREE, canvas,
  selector = '[data-escena]',
  post = null,          // (renderer) => ({ composer, renderPass })  · solo escritorio
  fundido = .22,        // fracción de pantalla en que la escena se funde al entrar/salir
  suavizado = .12,      // inercia del progreso (1 = sin inercia)
  anchoMovil = 860,     // bajo esto: una escena construida a la vez (+ la siguiente)
  exposicion = 1.1,
  onListo = null,
} = {}) {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const root = document.documentElement;
  if (RM) root.classList.add('rm');
  let renderer = null;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); } catch (e) { /* sin WebGL */ }
  if (!renderer) {
    root.classList.add('rm', 'sin-3d');
    const nada = () => {};
    return { RM: true, registrar: nada, iniciar: nada, destruir: nada, rotular: nada, probe: () => ({ error: 'sin WebGL' }), estado: () => ({ error: 'sin WebGL' }) };
  }
  renderer.setClearColor(0x000000, 0);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = exposicion;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  const SMALL = innerWidth < 700;
  renderer.setPixelRatio(Math.min(devicePixelRatio, SMALL ? 1.5 : 1.75));

  const VW = { w: 1, h: 1 };
  const esMovil = () => VW.w < anchoMovil;
  const fabricas = new Map();
  const E = [];
  let composer = null, pase = null;
  if (post && !SMALL) { const r = post(renderer); composer = r.composer; pase = r.renderPass; }

  function resize() {
    VW.w = canvas.clientWidth || innerWidth; VW.h = canvas.clientHeight || innerHeight;
    renderer.setSize(VW.w, VW.h, false); composer && composer.setSize(VW.w, VW.h);
    E.forEach(S => { S.fk = ''; S.last = -1; });
  }
  // Desplaza el encuadre con setViewOffset: el sujeto queda a la derecha y el texto respira a la izquierda.
  function fit(S) {
    const [ox, oy] = S.inst.off(); const k = `${VW.w}x${VW.h}:${ox}:${oy}`; if (S.fk === k) return; S.fk = k;
    const cam = S.inst.camera, w = VW.w, h = VW.h, fw = w * (1 + 2 * Math.abs(ox)), fh = h * (1 + 2 * Math.abs(oy));
    cam.aspect = fw / fh;
    if (ox || oy) cam.setViewOffset(fw, fh, fw / 2 - w * (.5 + ox), fh / 2 - h * (.5 + oy), w, h); else cam.clearViewOffset();
    cam.updateProjectionMatrix();
  }
  // Tarjetas del texto que avanzan con el scroll: .tarjeta dentro de la sección, .puntos i b como barra.
  function tarjetas(sec, cortes) {
    const cards = [...sec.querySelectorAll('.tarjeta')], dots = [...sec.querySelectorAll('.puntos i b')];
    if (!cards.length) return () => -1;
    let B = cortes || (sec.dataset.cortes ? sec.dataset.cortes.split(',').map(Number) : null);
    if (!B) B = Array.from({ length: cards.length + 1 }, (_, i) => i / cards.length);
    let cur = -1;
    return p => {
      let i = 0; for (let k = 0; k < B.length - 1; k++) if (p >= B[k]) i = k; i = Math.min(i, cards.length - 1);
      if (i !== cur) { cur = i; cards.forEach((c, j) => c.classList.toggle('on', j === i)); }
      dots.forEach((d, k) => { d.style.transform = `scaleX(${cl((p - B[k]) / (B[k + 1] - B[k]))})`; });
      return i;
    };
  }
  function construir(S) {
    if (!S || S.inst || S.falla) return;
    const f = fabricas.get(S.id);
    if (!f) { S.falla = true; console.warn(`[escena3d] sin fábrica para "${S.id}"`); return; }
    const r = f({ THREE, renderer, RM, movil: esMovil(), sec: S.sec, vw: VW });
    S.inst = { rmP: .6, off: () => [0, 0], ...r };
    S.p = RM ? S.inst.rmP : 0; S.fk = ''; S.last = -1; S.tarj = tarjetas(S.sec, S.inst.cortes);
    if (!RM) S.tarj(0);
  }
  function liberar(S) {
    if (!S.inst) return;
    S.inst.dispose && S.inst.dispose();
    S.inst.scene.traverse(o => {
      o.geometry && o.geometry.dispose();
      const ms = o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : [];
      ms.forEach(m => { for (const k in m) { const v = m[k]; if (v && v.isTexture) v.dispose(); } m.dispose(); });
    });
    S.inst = null;
  }
  // En celular solo viven la escena activa y sus vecinas: el resto se libera (memoria de GPU).
  function memoria(S) {
    const i = E.indexOf(S);
    if (esMovil()) E.forEach((X, j) => { if (Math.abs(j - i) > 1) liberar(X); });
    const sig = E[i + 1]; if (sig && !sig.inst) setTimeout(() => construir(sig), 250);
  }
  function pintar(S) { composer ? composer.render() : renderer.render(S.inst.scene, S.inst.camera); }

  let activa = null, raf = 0, last = 0, reloj = 0, primero = true;
  function elegir() {
    const c = innerHeight / 2;
    for (const S of E) { const r = S.sec.getBoundingClientRect(); if (r.top <= c && r.bottom > c) return [S, r]; }
    return [null, null];
  }
  function frame(now) {
    raf = requestAnimationFrame(frame);
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    const [S, r] = elegir();
    if (!S) { canvas.style.opacity = 0; activa = null; return; }   // pausa: ninguna escena a la vista
    construir(S); if (!S.inst) { canvas.style.opacity = 0; return; }
    const H = innerHeight, c = H / 2, borde = Math.min((c - r.top) / H, (r.bottom - c) / H);
    canvas.style.opacity = S.sec.hasAttribute('data-sin-fundido') ? 1 : cl(borde / fundido);
    if (S !== activa) { activa = S; S.fk = ''; S.last = -1; if (pase) { pase.scene = S.inst.scene; pase.camera = S.inst.camera; } memoria(S); }
    fit(S);
    const objetivo = RM ? S.inst.rmP : cl(-r.top / Math.max(1, r.height - H));
    S.p += (objetivo - S.p) * (RM ? 1 : suavizado); if (Math.abs(objetivo - S.p) < 1e-4) S.p = objetivo;
    if (RM && S.last === S.p) return;                                // cuadro fijo: no se repinta
    S.last = S.p; reloj += dt;
    S.inst.update(S.p, dt, RM ? 3 : reloj);
    S.tarj(S.p);
    pintar(S);
    if (primero) { primero = false; onListo && onListo(); }
  }
  function visib() {
    if (document.hidden) { cancelAnimationFrame(raf); raf = 0; }
    else if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); }
  }
  let ro = null;
  function iniciar() {
    document.querySelectorAll(selector).forEach(sec => E.push({ id: sec.dataset.escena, sec, inst: null, p: 0, fk: '', last: -1 }));
    resize();
    ro = new ResizeObserver(resize); ro.observe(canvas); addEventListener('resize', resize);
    document.addEventListener('visibilitychange', visib);
    last = performance.now(); raf = requestAnimationFrame(frame);
  }
  function destruir() {
    cancelAnimationFrame(raf); raf = 0; ro && ro.disconnect();
    removeEventListener('resize', resize); document.removeEventListener('visibilitychange', visib);
    E.forEach(liberar); composer && composer.dispose && composer.dispose(); renderer.dispose();
    if (window.__escena3d === api) delete window.__escena3d;
  }
  // Rótulo HTML anclado a un punto 3D (globo de diálogo, chapa, etiqueta). o = opacidad 0..1.
  const V = new THREE.Vector3();
  function rotular(el, punto, cam, dx = 0, dy = 0, o = 1) {
    if (o < .01) { el.style.opacity = 0; return; }
    V.copy(punto).project(cam);
    const x0 = (V.x + 1) / 2 * VW.w, y0 = (1 - V.y) / 2 * VW.h, w = el.offsetWidth, h = el.offsetHeight;
    const x = cl(x0 + dx, 10, VW.w - w - 10), y = cl(y0 + dy, 70, VW.h - h - 10);   // nunca fuera de pantalla
    el.style.transform = `translate(${x}px,${y}px)`; el.style.opacity = V.z < 1 ? o : 0;
  }
  // En vertical la cámara se aleja para que el sujeto quepa: dist *= retrato().
  const retrato = (base = 1.25, pw = .8) => Math.max(1, Math.pow(base / (VW.w / VW.h), pw));

  // Verificación (la usa scripts/verificar.mjs): pinta la escena activa y lee el framebuffer en el mismo
  // tick, porque sin preserveDrawingBuffer un pantallazo o toDataURL puede venir vacío.
  function probe() {
    const S = activa; if (!S || !S.inst) return { activa: null, fraccion: 0, colores: 0 };
    pintar(S);
    const g = renderer.getContext(), w = g.drawingBufferWidth, h = g.drawingBufferHeight, px = new Uint8Array(w * h * 4);
    g.readPixels(0, 0, w, h, g.RGBA, g.UNSIGNED_BYTE, px);
    const paso = Math.max(1, Math.floor(Math.sqrt(w * h / 20000))), cuenta = new Map(); let n = 0;
    const muestras = [];
    for (let y = 0; y < h; y += paso) for (let x = 0; x < w; x += paso) {
      const i = (y * w + x) * 4, q = (px[i] >> 4) << 8 | (px[i + 1] >> 4) << 4 | (px[i + 2] >> 4);
      cuenta.set(q, (cuenta.get(q) || 0) + 1); muestras.push(i); n++;
    }
    let fondo = 0, max = 0; cuenta.forEach((v, k) => { if (v > max) { max = v; fondo = k; } });
    const fr = (fondo >> 8 & 15) * 16, fg = (fondo >> 4 & 15) * 16, fb = (fondo & 15) * 16;
    let distintos = 0;
    for (const i of muestras) if (Math.abs(px[i] - fr) + Math.abs(px[i + 1] - fg) + Math.abs(px[i + 2] - fb) > 36) distintos++;
    return { activa: S.id, p: +S.p.toFixed(3), fraccion: +(distintos / n).toFixed(3), colores: cuenta.size, w, h };
  }
  function estado() {
    return { RM, activa: activa && activa.id, p: activa ? +activa.p.toFixed(3) : null,
      construidas: E.filter(S => S.inst).map(S => S.id), escenas: E.map(S => S.id),
      info: { llamadas: renderer.info.render.calls, triangulos: renderer.info.render.triangles, geometrias: renderer.info.memory.geometries, texturas: renderer.info.memory.textures } };
  }
  const api = { RM, renderer, vw: VW, esMovil, retrato, registrar: (id, f) => fabricas.set(id, f), iniciar, destruir, rotular, probe, estado };
  window.__escena3d = api;
  return api;
}
