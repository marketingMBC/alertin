// receta.js · Piezas de escena reutilizables (web-3d-scroll-mbc)
// Todas reciben THREE inyectado. Valores por defecto = los de bimy/landing/v3, que Rodrigo aprobó.
// Cambiá colores por los del manual de la marca (skill manuales-marca-mbc), no por gusto.

export const SRGB = t => (t.colorSpace = 'srgb', t);

// Escena base: niebla del color del fondo de la marca, cámara 38° (lente «de cine», poca distorsión).
export function nuevaEscena(THREE, { niebla = 0x160f0a, cerca = 120, lejos = 460, fov = 38 } = {}) {
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(niebla, cerca, lejos);
  const camera = new THREE.PerspectiveCamera(fov, 1, .5, 1600);
  return { scene, camera };
}

// Cielo degradado por shader (sin textura, 0 KB): cenit casi negro, horizonte con el tono de la marca.
// arriba/horizonte/brillo en [r,g,b] 0..1.
export function cielo(THREE, scene, { arriba = [.025, .022, .02], horizonte = [.24, .12, .045], brillo = [.2, .08, .02] } = {}) {
  const v3 = a => `vec3(${a.map(x => x.toFixed(3)).join(',')})`;
  const m = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: 'varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec3 v;void main(){float h=clamp(v.y,-.2,1.);vec3 c=mix(${v3(horizonte)},${v3(arriba)},pow(clamp(h*2.2,0.,1.),.55));c+=${v3(brillo)}*pow(max(0.,1.-abs(h)*7.),3.)*.8;gl_FragColor=vec4(c,1.);}`,
  });
  const s = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16), m); scene.add(s); return s;
}

// Tres luces: hemisférica (relleno), sol cálido (clave) y contraluz frío (recorta siluetas).
// Sin sombras en tiempo real: cuestan mucho en celular y casi no se notan con niebla.
export function luces(THREE, scene, { k = 1, clave = 0xffc690, relleno = [0xf0e4d6, 0x1a130c], contra = 0x9fb0c8 } = {}) {
  scene.add(new THREE.HemisphereLight(relleno[0], relleno[1], 1.15 * k));
  const d = new THREE.DirectionalLight(clave, 2.1 * k); d.position.set(-60, 70, 50); scene.add(d);
  const d2 = new THREE.DirectionalLight(contra, .5 * k); d2.position.set(70, 40, -60); scene.add(d2);
  return { d, d2 };
}

function lcg(seed) { let s = seed; return () => (s = s * 16807 % 2147483647) / 2147483647; }

// Textura de ventanas encendidas (canvas 64×128) para edificios de fondo.
export function texVentanas(THREE, { seed = 9, color = [255, 180, 90], densidad = .2 } = {}) {
  const c = document.createElement('canvas'); c.width = 64; c.height = 128; const g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, 64, 128); const r = lcg(seed);
  for (let y = 0; y < 16; y++) for (let x = 0; x < 6; x++) if (r() < densidad) { g.fillStyle = `rgba(${color[0]},${color[1] - 20 + (r() * 50 | 0)},${color[2]},${.5 + r() * .5})`; g.fillRect(3 + x * 10, 3 + y * 8, 6, 4); }
  return SRGB(new THREE.CanvasTexture(c));
}

// Ciudad de fondo en UNA llamada de dibujo (InstancedMesh). n=130 cajas ≈ 1.560 triángulos.
export function ciudad(THREE, scene, { n = 130, r0 = 170, r1 = 420, color = 0x15120e, ventanas = null, seed = 5, hueco = null } = {}) {
  const m = new THREE.MeshStandardMaterial({ color, roughness: .9, emissive: 0xffffff, emissiveMap: ventanas || texVentanas(THREE), emissiveIntensity: .42 });
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), m, n), d = new THREE.Object3D(), r = lcg(seed);
  for (let i = 0; i < n; i++) {
    const a = r() * Math.PI * 2, R = r0 + (r1 - r0) * r(), h = 8 + r() ** 2 * 55, w = 12 + r() * 18;
    if (hueco && hueco(a, R)) { i--; continue; }   // deja libre el ángulo hacia donde mira la cámara
    d.position.set(Math.cos(a) * R, h / 2, Math.sin(a) * R); d.scale.set(w, h, w * (.6 + r() * .8)); d.rotation.y = r() * Math.PI; d.updateMatrix(); im.setMatrixAt(i, d.matrix);
  }
  scene.add(im); return im;
}

export function suelo(THREE, scene, { color = 0x14110d } = {}) {
  const p = new THREE.Mesh(new THREE.PlaneGeometry(2000, 2000), new THREE.MeshStandardMaterial({ color, roughness: 1 }));
  p.rotation.x = -Math.PI / 2; scene.add(p); return p;
}

// Textura dibujada en canvas (pantallas, chats, paneles dentro de la escena). draw(g, c).
export function texCanvas(THREE, w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw && draw(g, c);
  const t = SRGB(new THREE.CanvasTexture(c)); t.anisotropy = 8; t.userData = { c, g }; return t;
}

// Rótulo 3D (sprite) con título y bajada. Usá la fuente de la marca: espera document.fonts.ready antes.
export function rotulo(THREE, titulo, sub = '', { color = '#FFB551', fuente = 'Montserrat, sans-serif', escala = 1 } = {}) {
  const t = texCanvas(THREE, 512, 160, g => {
    g.fillStyle = 'rgba(16,14,11,.88)'; g.fillRect(0, 0, 512, 160); g.fillStyle = color; g.fillRect(0, 0, 8, 160);
    g.font = `800 52px ${fuente}`; g.fillText(titulo, 28, 66);
    if (sub) { g.fillStyle = '#d8d0c4'; g.font = `600 34px ${fuente}`; g.fillText(sub, 28, 122); }
  });
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthTest: false }));
  s.scale.set(6.4 * escala, 2 * escala, 1); s.renderOrder = 10; return s;
}

// FOTO REAL dentro de la escena: plano texturizado con marco y sombra suave detrás.
// src = URL o data URI (build.py la incrusta). Mantiene la proporción de la foto.
// Devuelve un Group; g.userData.listo es una promesa que resuelve cuando la textura cargó.
export function fotoPlano(THREE, src, { ancho = 8, marco = .12, colorMarco = 0xffffff, sombra = true } = {}) {
  const g = new THREE.Group();
  const mat = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false });   // la foto no pasa por ACES: colores reales
  const foto = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mat); g.add(foto);
  const borde = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: colorMarco })); borde.position.z = -.01; g.add(borde);
  let somb = null;
  if (sombra) { somb = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: .45 })); somb.position.set(.25, -.25, -.05); g.add(somb); }
  const ajustar = asp => { const h = ancho / asp; foto.scale.set(ancho, h, 1); borde.scale.set(ancho + marco * 2, h + marco * 2, 1); somb && somb.scale.set(ancho + marco * 2, h + marco * 2, 1); };
  ajustar(4 / 3);
  g.userData.listo = new THREE.TextureLoader().loadAsync(src).then(t => {
    SRGB(t); t.anisotropy = 8; mat.map = t; mat.needsUpdate = true; ajustar(t.image.width / t.image.height); return g;
  }).catch(() => g);
  g.userData.material = mat; return g;
}

// Parallax de fotos: cada plano a una profundidad z distinta; la cámara avanza y los cercanos pasan más rápido.
// Llamalo en update(p): parallax(fotos, p, { desplazamiento: 6 }).
export function parallax(grupos, p, { desplazamiento = 6, flotar = .25, t = 0 } = {}) {
  grupos.forEach((g, i) => {
    const u = g.userData; if (u.x0 === undefined) { u.x0 = g.position.x; u.y0 = g.position.y; }
    const prof = u.prof ?? (1 + i * .35);
    g.position.x = u.x0 - p * desplazamiento * prof;
    g.position.y = u.y0 + Math.sin(t * .6 + i) * flotar;
  });
}

// Halo radial aditivo (luces que deben «brillar» con bloom): no pasa por tone mapping.
export function halo(THREE, color = 'rgba(255,181,81,.9)', tam = 4) {
  const t = texCanvas(THREE, 128, 128, g => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, color); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }));
  s.scale.setScalar(tam); return s;
}
