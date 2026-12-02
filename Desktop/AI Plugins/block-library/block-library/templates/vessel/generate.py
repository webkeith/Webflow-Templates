from pathlib import Path

ICONS = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'bag': '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    'snow': '<path d="M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9"/>',
    'flame': '<path d="M12 21c-3.9 0-6-2.6-6-5.6 0-3.4 2.8-5.4 3.4-8.4 1.6 1.2 2.6 3 2.6 4.6 1-1 1.6-2.4 1.6-3.8 2.4 1.8 4.4 4.4 4.4 7.6 0 3-2.1 5.6-6 5.6z"/>',
    'drop': '<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/>',
    'leaf': '<path d="M5 19c0-8 5-13 15-14-1 10-6 15-14 15"/><path d="M5 19l7-7"/>',
    'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/>',
    'truck': '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7z"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    'refresh': '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4"/>',
    'social': '<rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.5"/>',
}
SWATCHES = [('sage', 'Sage', '#6f8f7a'), ('clay', 'Clay', '#c0704f'), ('stone', 'Stone', '#d8d2c6'), ('ink', 'Ink', '#2b3330')]
W = ['one', 'two', 'three', 'four']


def sprite():
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg style="display:none" aria-hidden="true">{syms}</svg>'


def icon(name, cls='icon-embed-xsmall'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-{name}"/></svg></span>'


def logo(cls):
    return f'<a href="#" class="{cls}" aria-label="Home"><svg viewBox="0 0 140 32" width="140" height="32" aria-hidden="true"><path d="M6 6h18l-2.5 22h-13z" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><path d="M5 6h20" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><text x="34" y="22" font-family="inherit" font-size="16" font-weight="700" fill="currentColor">Logo</text></svg></a>'


THREE_JS = r'''<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js';
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const glOk = (() => { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; } })();
const ease = (t) => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const clamp = (v) => Math.min(1, Math.max(0, v));

function envScene() {
  const s = new THREE.Scene();
  const room = new THREE.Mesh(new THREE.BoxGeometry(20, 12, 20), new THREE.MeshBasicMaterial({ color: 0x6f6a63, side: THREE.BackSide }));
  s.add(room);
  const panel = (w, h, x, y, z, ry, k) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(k, k, k * 0.96) }));
    m.position.set(x, y, z); m.rotation.y = ry; m.lookAt(0, 0, 0); s.add(m);
  };
  panel(8, 4, -6, 4, 4, 0, 5); panel(4, 8, 7, 1, 2, 0, 3); panel(10, 2, 0, -2, -8, 0, 1.6);
  return s;
}

function tumbler(color) {
  const g = new THREE.Group();
  const body = new THREE.MeshPhysicalMaterial({ color, roughness: 0.42, metalness: 0.08, clearcoat: 0.55, clearcoatRoughness: 0.35 });
  const steel = new THREE.MeshStandardMaterial({ color: 0xcfd2d5, roughness: 0.22, metalness: 1 });
  const lid = new THREE.MeshStandardMaterial({ color: 0x24282a, roughness: 0.55, metalness: 0.1 });
  const straw = new THREE.MeshStandardMaterial({ color: 0xe8e2d6, roughness: 0.35, metalness: 0 });
  const pts = [[0, -1.5], [0.6, -1.5], [0.67, -1.48], [0.7, -1.42], [0.72, -1.3], [0.86, 1.02], [0.87, 1.08]].map(([x, y]) => new THREE.Vector2(x, y));
  g.add(new THREE.Mesh(new THREE.LatheGeometry(pts, 72), body));
  const base = new THREE.Mesh(new THREE.CylinderGeometry(0.705, 0.69, 0.1, 72), steel); base.position.y = -1.46; g.add(base);
  const band = new THREE.Mesh(new THREE.CylinderGeometry(0.895, 0.875, 0.16, 72), steel); band.position.y = 1.16; g.add(band);
  const lp = [[0.9, 1.24], [0.905, 1.3], [0.86, 1.37], [0.62, 1.42], [0, 1.44]].map(([x, y]) => new THREE.Vector2(x, y));
  g.add(new THREE.Mesh(new THREE.LatheGeometry(lp, 72), lid));
  const s = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 1.05, 24), straw); s.position.set(0.28, 1.86, 0.05); s.rotation.z = -0.12; g.add(s);
  g.userData.body = body;
  return g;
}

function shadowTexture() {
  const c = document.createElement('canvas'); c.width = 128; c.height = 128;
  const x = c.getContext('2d'); const r = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  r.addColorStop(0, 'rgba(0,0,0,0.34)'); r.addColorStop(0.55, 'rgba(0,0,0,0.12)'); r.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = r; x.fillRect(0, 0, 128, 128);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function init(root) {
  if (root.dataset.ready || reduce || !glOk) return;
  const host = root.querySelector('.product1_canvas');
  const a = root.querySelector('[data-slot="start"]');
  const b = root.querySelector('[data-slot="end"]');
  if (!host || !a || !b) return;
  root.dataset.ready = '1';
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, innerWidth < 768 ? 1.5 : 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.domElement.setAttribute('aria-hidden', 'true');
  host.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 100);
  camera.position.set(0, 0, 12);
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(envScene(), 0.04).texture;
  pm.dispose();
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a7f70, 0.55));
  const key = new THREE.DirectionalLight(0xffffff, 2.1); key.position.set(4, 6, 6); scene.add(key);
  const rim = new THREE.DirectionalLight(0xfff1dc, 1.3); rim.position.set(-5, 2, -4); scene.add(rim);
  const rig = new THREE.Group(); scene.add(rig);
  const model = tumbler(root.dataset.color || '#6f8f7a'); rig.add(model);
  const box = new THREE.Box3().setFromObject(model); const size = box.getSize(new THREE.Vector3());
  model.position.y = -(box.min.y + size.y / 2);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.55), new THREE.MeshBasicMaterial({ map: shadowTexture(), transparent: true, depthWrite: false, toneMapped: false }));
  shadow.position.set(0, -size.y / 2 - 0.08, -0.6); rig.add(shadow);
  let W = 0, H = 0, k = 1, cur = 0, last = performance.now(), raf = 0, visible = false;
  function resize() {
    W = host.clientWidth; H = host.clientHeight;
    renderer.setSize(W, H, false); camera.aspect = W / Math.max(H, 1); camera.updateProjectionMatrix();
    k = (2 * camera.position.z * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2))) / Math.max(H, 1);
  }
  function centre(el, base) { const r = el.getBoundingClientRect(); return { x: r.left + r.width / 2 - base.left, y: r.top + r.height / 2 - base.top, h: r.height }; }
  function target() {
    const top = root.getBoundingClientRect().top + scrollY;
    const rb = b.getBoundingClientRect();
    const end = rb.top + scrollY + rb.height / 2 - innerHeight / 2;
    return clamp((scrollY - top) / Math.max(end - top, 1));
  }
  function frame(now) {
    raf = visible ? requestAnimationFrame(frame) : 0;
    const dt = Math.min((now - last) / 1000, 0.1); last = now;
    cur += (target() - cur) * (1 - Math.exp(-dt * 9));
    const e = ease(cur), base = host.getBoundingClientRect(), A = centre(a, base), B = centre(b, base);
    const x = A.x + (B.x - A.x) * e, y = A.y + (B.y - A.y) * e, h = A.h + (B.h - A.h) * e;
    rig.position.set((x - W / 2) * k, -(y - H / 2) * k, 0);
    rig.scale.setScalar((h * 0.84 * k) / size.y);
    const arc = Math.sin(e * Math.PI), sway = Math.sin(now / 1600) * 0.06;
    model.rotation.set(0.1 + arc * 0.3, -0.55 + e * Math.PI * 2.25 + sway, -0.06 - arc * 0.22);
    shadow.material.opacity = 1 - arc * 0.65;
    root.style.setProperty('--product1-progress', e.toFixed(3));
    renderer.render(scene, camera);
  }
  new ResizeObserver(resize).observe(host); resize();
  new IntersectionObserver(([en]) => { visible = en.isIntersecting; if (visible && !raf) { last = performance.now(); raf = requestAnimationFrame(frame); } }, { rootMargin: '100px' }).observe(root);
  root.querySelectorAll('[data-product-color]').forEach((btn) => btn.addEventListener('click', () => {
    model.userData.body.color.set(btn.dataset.productColor);
    root.querySelectorAll('[data-product-color]').forEach((o) => o.setAttribute('aria-pressed', String(o === btn)));
  }));
  root.classList.add('is-3d');
}
document.querySelectorAll('.product1_component').forEach(init);
</script>'''


def navbar6():
    links = ''.join(f'<a href="#" class="navbar6_link">Nav link {i}</a>' for i in range(1, 5))
    return f'''
<header class="navbar6_component">
  <a href="#main" class="navbar6_skip">Skip to main content</a>
  <div class="padding-global">
    <div class="container-large">
      <div class="navbar6_container">
        {logo('navbar6_logo')}
        <nav class="navbar6_menu" id="navbar6-menu" aria-label="Main"><div class="navbar6_links">{links}</div></nav>
        <div class="navbar6_actions">
          <a href="#" class="navbar6_cart" aria-label="Cart, 0 items">{icon('bag', 'navbar6_cart-icon')}<span class="navbar6_count">0</span></a>
          <a href="#" class="button is-small">Shop now</a>
          <a href="#" class="navbar6_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="navbar6-menu">{icon('menu', 'icon-embed-small')}</a>
        </div>
      </div>
    </div>
  </div>
</header>'''


def slot(kind, label):
    return f'''<div class="product1_slot">
            <div class="product1_figure" data-slot="{kind}">
              <span class="product1_disc" aria-hidden="true"></span>
              <img src="lib-image:tumbler-placeholder" alt="Placeholder tumbler model" class="product1_fallback" loading="{"eager" if kind == "start" else "lazy"}">
            </div>
            <p class="product1_label">{label}</p>
          </div>'''


def product1():
    features = ''.join(f'<li class="product1_feature">{icon(ic, "product1_feature-icon")}<div><p class="product1_feature-title">{t}</p><p class="product1_feature-text">Short benefit line for this feature.</p></div></li>' for ic, t in (('snow', 'Feature title one'), ('flame', 'Feature title two'), ('drop', 'Feature title three'), ('leaf', 'Feature title four')))
    swatches = ''.join(f'<button type="button" class="product1_swatch" data-product-color="{hexv}" aria-pressed="{"true" if i == 0 else "false"}" aria-label="{name}"><span class="product1_swatch-dot is-{key}"></span><span>{name}</span></button>' for i, (key, name, hexv) in enumerate(SWATCHES))
    return f'''
<div class="product1_component" data-color="#6f8f7a">
  <div class="product1_stage" aria-hidden="true"><div class="product1_canvas"></div></div>
  <section class="section_product1-hero" id="main">
    <div class="padding-global">
      <div class="container-large">
        <div class="padding-section-medium">
        <div class="product1_hero">
          <div class="product1_content">
            <p class="text-style-tagline">Product eyebrow</p>
            <h1 class="heading-style-h1">Product headline that names the one thing it does best</h1>
            <p class="text-size-large text-style-muted">Product description: what it is, who it is for and the main benefit, in one or two sentences.</p>
            <div class="button-group"><a href="#" class="button is-large">Shop now</a><a href="#product1-detail" class="button is-secondary is-large">See the details</a></div>
            <div class="product1_meta"><p class="product1_price">$00</p><p class="text-size-small text-style-muted">Short note: shipping, returns or warranty.</p></div>
          </div>
          {slot('start', '3D placeholder model')}
        </div>
        </div>
      </div>
    </div>
  </section>
  <section class="section_product1-detail" id="product1-detail">
    <div class="padding-global">
      <div class="container-large">
        <div class="padding-section-large">
        <div class="product1_detail">
          {slot('end', '3D placeholder model')}
          <div class="product1_content">
            <p class="text-style-tagline">Detail eyebrow</p>
            <h2 class="heading-style-h2">Detail headline about how it is made</h2>
            <p class="text-size-medium">Detail paragraph: materials, construction and why it matters to the person using it every day.</p>
            <ul class="product1_features">{features}</ul>
            <div class="product1_colors"><p class="product1_colors-label">Colour</p><div class="product1_swatches">{swatches}</div></div>
            <div class="button-group"><a href="#" class="button is-inverse-solid">Add to cart</a><a href="#" class="button is-inverse">Compare sizes</a></div>
          </div>
        </div>
        </div>
      </div>
    </div>
  </section>
  <div class="product1_script" data-wf-embed>{THREE_JS}</div>
</div>'''


def feature19():
    cards = ''.join(f'''
          <div class="feature19_card">
            {icon(ic, 'feature19_icon')}
            <p class="feature19_stat">{stat}</p>
            <h3 class="heading-style-h5">Benefit title {W[i]}</h3>
            <p class="text-style-muted">Benefit description in one or two sentences, with the proof behind the number.</p>
          </div>''' for i, (ic, stat) in enumerate((('snow', '00h'), ('flame', '00h'), ('shield', '00 yr'))))
    return f'''
<section class="section_feature19">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="text-align-center">
            <div class="max-width-large align-center">
              <div class="margin-bottom margin-small"><p class="text-style-tagline">Why it works</p></div>
              <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Proof points headline</h2></div>
              <p class="text-size-medium text-style-muted">Short intro to the three numbers that matter most.</p>
            </div>
          </div>
        </div>
        <div class="feature19_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def cta5():
    notes = ''.join(f'<li class="cta5_note">{icon(ic, "cta5_note-icon")}<span>{t}</span></li>' for ic, t in (('truck', 'Shipping note'), ('refresh', 'Returns note'), ('shield', 'Warranty note')))
    return f'''
<section class="section_cta5">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="cta5_component">
          <div class="cta5_content">
            <p class="text-style-tagline">Ready to order</p>
            <h2 class="heading-style-h2">Closing headline with the offer</h2>
            <p class="text-size-medium text-style-muted">One sentence that removes the last doubt before buying.</p>
          </div>
          <div class="cta5_buy">
            <p class="cta5_price">$00 <span class="cta5_compare">$00</span></p>
            <a href="#" class="button is-large">Add to cart</a>
            <ul class="cta5_notes">{notes}</ul>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def footer6():
    col = lambda title: f'<div class="footer6_column"><p class="footer6_title">{title}</p>' + ''.join(f'<a href="#" class="footer6_link">{title} link {W[i]}</a>' for i in range(4)) + '</div>'
    socials = ''.join(f'<a href="#" class="footer6_social" aria-label="Social profile {i}">{icon("social")}</a>' for i in range(1, 4))
    return f'''
<footer class="footer6_component">
  <div class="padding-global">
    <div class="container-large">
      <div class="footer6_top">
        <div class="footer6_brand">{logo('footer6_logo')}<p class="text-size-small">Short brand description for the footer.</p><div class="footer6_socials">{socials}</div></div>
        {col('Shop')}
        {col('Support')}
        {col('Company')}
      </div>
      <div class="footer6_bottom"><p class="text-size-small">© 2026 Brand name. All rights reserved.</p><div class="footer6_legal"><a href="#" class="footer6_link">Privacy policy</a><a href="#" class="footer6_link">Terms</a></div></div>
    </div>
  </div>
</footer>'''


FONTS = 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,600;12..96,700;12..96,800&display=swap'


def build():
    body = [navbar6(), '<main class="main-wrapper">', product1(), feature19(), cta5(), '</main>', footer6()]
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vessel</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="style.css">
</head>
<body>
{sprite()}
<div class="page-wrapper">
{''.join(body)}
</div>
<script src="nav.js"></script>
</body>
</html>
'''
    Path(__file__).with_name('index.html').write_text(html)


if __name__ == '__main__':
    build()
