from pathlib import Path

ICONS = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'chevron': '<path d="M6 9l6 6 6-6"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    'camera': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
    'star': '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.200 9.500l6.1-.9z"/>',
    'share': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.900l7.600-3.800M8.200 13.100l7.600 3.800"/>',
    'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'expand': '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    'flame': '<path d="M12 3c1 4 5 5.500 5 10a5 5 0 0 1-10 0c0-2 1-3.500 2-4.500 0 2 1 3 2 3 0-3-1-5 1-8.500z"/>',
}
W = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
PHOTOS = ['taco-platter', 'catering-spread', 'grill-cook', 'event-guests', 'salsa-bar', 'celebration-table']


def sprite():
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg style="display:none" aria-hidden="true">{syms}</svg>'


def icon(name, cls='icon-embed-xsmall'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-{name}"/></svg></span>'


def img(cls, key, alt, eager=False):
    return f'<img src="lib-image:{key}" alt="{alt}" class="{cls}" loading="{"eager" if eager else "lazy"}">'


def logo(cls):
    return f'<a href="#" class="{cls}" aria-label="Home"><svg viewBox="0 0 150 34" width="150" height="34" aria-hidden="true"><circle cx="17" cy="17" r="13" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M9 19a8 8 0 0 1 16 0z" fill="currentColor"/><text x="40" y="23" font-family="inherit" font-size="16" font-weight="700" fill="currentColor">Logo</text></svg></a>'


def navbar7():
    socials = ''.join(f'<a href="#" class="navbar7_social" aria-label="{label}">{icon(ic, "navbar7_social-icon")}</a>' for ic, label in (('camera', 'Photo profile'), ('star', 'Review profile'), ('share', 'Social profile'), ('pin', 'Map listing')))
    link = lambda t: f'<a href="#" class="navbar7_link">{t}</a>'
    return f'''
<header class="navbar7_component">
  <a href="#main" class="navbar7_skip">Skip to main content</a>
  <div class="navbar7_utility">
    <div class="padding-global">
      <div class="container-large">
        <div class="navbar7_utility-inner">
          <a href="tel:+15550100000" class="navbar7_phone">{icon('phone', 'navbar7_phone-icon')}<span>(555) 010-0000</span></a>
          <div class="navbar7_socials">{socials}</div>
        </div>
      </div>
    </div>
  </div>
  <div class="padding-global">
    <div class="container-large">
      <div class="navbar7_container">
        {logo('navbar7_logo')}
        <nav class="navbar7_menu" id="navbar7-menu" aria-label="Main">
          <div class="navbar7_links">
            {link('Home')}{link('About')}{link('Services')}
            <div class="navbar7_dropdown">
              <a href="#" class="navbar7_dropdown-toggle" aria-expanded="false" aria-controls="navbar7-list"><span>Locations</span>{icon('chevron', 'navbar7_chevron')}</a>
              <div class="navbar7_dropdown-list" id="navbar7-list">
                <a href="#" class="navbar7_dropdown-link">{icon('pin', 'navbar7_dropdown-icon')}<span>Location one</span></a>
                <a href="#" class="navbar7_dropdown-link">{icon('pin', 'navbar7_dropdown-icon')}<span>Location two</span></a>
              </div>
            </div>
            {link('Pricing')}{link('Blog')}{link('Contact')}
          </div>
        </nav>
        <div class="navbar7_actions">
          <a href="#" class="navbar7_rate">{icon('star', 'navbar7_rate-icon')}<span>Rate us</span></a>
          <a href="#" class="button is-small">Get a quote</a>
          <a href="#" class="navbar7_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="navbar7-menu">{icon('menu', 'icon-embed-small')}</a>
        </div>
      </div>
    </div>
  </div>
</header>'''


def header14():
    return f'''
<section class="section_header14" id="main">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="header14_component">
          <div class="header14_photo is-left">{img('header14_image', 'taco-platter', 'Platter of freshly made tacos', True)}</div>
          <div class="header14_content">
            <p class="text-style-tagline">Hero tagline: what you cater</p>
            <h1 class="heading-style-h1">Hero headline for food that brings people together</h1>
            <p class="text-size-large">Subline: the events you serve and the area you cover, in one sentence.</p>
            <div class="button-group"><a href="#" class="button">Book now</a><a href="#" class="button is-secondary">View the menu</a></div>
          </div>
          <div class="header14_photo is-right">{img('header14_image', 'catering-spread', 'Catering table set up for an event', True)}<div class="header14_badge">{icon('flame', 'header14_badge-icon')}<span>Badge line</span></div></div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout19():
    thumbs = ''.join(f'<a href="#" class="layout19_thumb">{img("layout19_image", PHOTOS[i % 6], f"Photo of menu item {W[i]}")}</a>' for i in range(7))
    return f'''
<section class="section_layout19">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout19_component">
          <div class="layout19_content">
            <p class="text-style-tagline">About us</p>
            <h2 class="heading-style-h2">Intro headline about how the food is made</h2>
            <p class="text-size-medium">Intro paragraph: where the recipes come from, what is cooked on site and the kinds of events you serve, with <strong>key service terms</strong> in bold. Two or three sentences.</p>
            <a href="#" class="button is-link"><span>Read our story</span>{icon('arrow', 'icon-1x1-xsmall')}</a>
          </div>
          <div class="layout19_strip" aria-label="Menu highlights">{thumbs}</div>
        </div>
      </div>
    </div>
  </div>
</section>'''


GALLERY_JS = '''<script>(function(){var s=document.currentScript.closest('section');if(!s)return;var t=s.querySelector('.gallery1_track'),n=s.querySelector('.gallery1_count'),sl=[].slice.call(s.querySelectorAll('.gallery1_slide'));if(!t||!sl.length)return;function step(){return sl[0].getBoundingClientRect().width+parseFloat(getComputedStyle(t).columnGap||0)}function upd(){var i=Math.min(sl.length,Math.round(t.scrollLeft/step())+1);if(n)n.textContent=i+' / '+sl.length}[].slice.call(s.querySelectorAll('[data-scroll]')).forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();var d=b.getAttribute('data-scroll')==='next'?1:-1,end=t.scrollLeft+t.clientWidth>=t.scrollWidth-2,left=d>0&&end?0:d<0&&t.scrollLeft<2?t.scrollWidth:t.scrollLeft+d*step();t.scrollTo({left:left,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})})});t.addEventListener('scroll',function(){requestAnimationFrame(upd)},{passive:true});upd()})();</script>'''


def gallery1():
    slides = ''.join(f'''
          <figure class="gallery1_slide">
            <div class="gallery1_image-wrapper">{img('gallery1_image', PHOTOS[i % 6], f'Event photo {W[i]}')}</div>
            <figcaption class="gallery1_caption">Caption for photo {W[i]}</figcaption>
          </figure>''' for i in range(8))
    return f'''
<section class="section_gallery1">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="gallery1_header">
          <div class="gallery1_heading"><p class="text-style-tagline">Gallery</p><h2 class="heading-style-h2">Photo slider headline</h2></div>
          <div class="gallery1_controls">
            <p class="gallery1_count" aria-live="polite">1 / 8</p>
            <a href="#" class="gallery1_arrow" data-scroll="prev" aria-label="Previous photos">{icon('arrow', 'gallery1_arrow-icon is-prev')}</a>
            <a href="#" class="gallery1_arrow" data-scroll="next" aria-label="Next photos">{icon('arrow', 'gallery1_arrow-icon')}</a>
          </div>
        </div>
        <div class="gallery1_track" role="region" aria-label="Event photos" tabindex="0">{slides}
        </div>
        <div class="gallery1_script" data-wf-embed>{GALLERY_JS}</div>
      </div>
    </div>
  </div>
</section>'''


def menu1():
    mains = ''.join(f'''
              <div class="menu1_item">
                <div class="menu1_item-top"><h4 class="menu1_item-name">Menu item {W[i]}</h4><span class="menu1_dots"></span><p class="menu1_price">$00</p></div>
                <p class="menu1_item-text">Short description: how it is prepared and what it is served with.</p>
              </div>''' for i in range(5))
    rows = lambda label, n: ''.join(f'<div class="menu1_row"><p class="menu1_row-name">{label} {W[i]}</p><span class="menu1_dots"></span><p class="menu1_price">$0</p></div>' for i in range(n))
    chips = ''.join(f'<span class="menu1_chip">Salsa or topping {W[i]}</span>' for i in range(6))
    return f'''
<section class="section_menu1">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="menu1_header">
          <p class="text-style-tagline">Menu</p>
          <h2 class="heading-style-h2">Catering menu headline</h2>
          <p class="text-size-medium">Short intro: how the menu works, what every package includes and how pricing is set.</p>
        </div>
        <div class="menu1_component">
          <div class="menu1_group is-main">
            <div class="menu1_group-header"><h3 class="heading-style-h4">Category one: mains</h3><p class="menu1_unit">Price per guest</p></div>
            <div class="menu1_items">{mains}
            </div>
          </div>
          <div class="menu1_side">
            <div class="menu1_group">
              <div class="menu1_group-header"><h3 class="heading-style-h4">Category two: included</h3><p class="menu1_unit">Included</p></div>
              <div class="menu1_chips">{chips}</div>
            </div>
            <div class="menu1_group">
              <div class="menu1_group-header"><h3 class="heading-style-h4">Category three: add-ons</h3><p class="menu1_unit">Per guest</p></div>
              <div class="menu1_rows">{rows('Add-on', 3)}</div>
            </div>
            <div class="menu1_group">
              <div class="menu1_group-header"><h3 class="heading-style-h4">Category four: drinks</h3><p class="menu1_unit">Each</p></div>
              <div class="menu1_rows">{rows('Drink', 3)}</div>
            </div>
          </div>
        </div>
        <div class="menu1_footer">
          <p class="menu1_note"><strong>Minimums:</strong> note the minimum guest count, service time and travel area here.</p>
          <a href="#" class="button">Book an event</a>
        </div>
      </div>
    </div>
  </div>
</section>'''


LIGHTBOX_JS = '''<script>(function(){var s=document.currentScript.closest('section');if(!s)return;var tiles=[].slice.call(s.querySelectorAll('.gallery2_tile')),box=s.querySelector('.gallery2_lightbox');if(!tiles.length||!box)return;var pic=box.querySelector('.gallery2_lightbox-image'),cap=box.querySelector('.gallery2_lightbox-caption'),cur=0,last=null;function show(i){cur=(i+tiles.length)%tiles.length;var im=tiles[cur].querySelector('img');pic.src=im.currentSrc||im.src;pic.alt=im.alt;cap.textContent=(cur+1)+' / '+tiles.length+(im.alt?'  '+im.alt:'')}function open(i){last=document.activeElement;show(i);box.classList.add('is-open');box.setAttribute('aria-hidden','false');document.documentElement.style.overflow='hidden';box.querySelector('[data-lightbox=close]').focus()}function close(){box.classList.remove('is-open');box.setAttribute('aria-hidden','true');document.documentElement.style.overflow='';if(last)last.focus()}tiles.forEach(function(t,i){t.setAttribute('role','button');t.addEventListener('click',function(e){e.preventDefault();open(i)})});box.addEventListener('click',function(e){var b=e.target.closest('[data-lightbox]');if(b){e.preventDefault();var a=b.getAttribute('data-lightbox');if(a==='close')close();else show(cur+(a==='next'?1:-1))}else if(e.target===box)close()});document.addEventListener('keydown',function(e){if(!box.classList.contains('is-open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1);if(e.key==='Tab'){var f=[].slice.call(box.querySelectorAll('a')),a=document.activeElement,k=f.indexOf(a);e.preventDefault();f[(k+(e.shiftKey?-1:1)+f.length)%f.length].focus()}})})();</script>'''


def gallery2():
    mods = ['is-tall', 'is-wide', '', '', '', '']
    tiles = ''.join(f'<a href="#" class="gallery2_tile{" " + mods[i] if mods[i] else ""}" aria-label="Open photo {W[i]}">{img("gallery2_image", PHOTOS[i], f"Gallery photo {W[i]}")}<span class="gallery2_zoom">{icon("expand", "gallery2_zoom-icon")}</span></a>' for i in range(6))
    return f'''
<section class="section_gallery2">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="gallery2_header">
          <div class="gallery2_heading"><p class="text-style-tagline">Why choose us</p><h2 class="heading-style-h2">Photo mosaic headline</h2><p class="text-size-medium">One or two sentences on what guests can expect at your events.</p></div>
          <a href="#" class="button">Book now</a>
        </div>
        <div class="gallery2_component">{tiles}</div>
        <div class="gallery2_lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true">
          <a href="#" class="gallery2_lightbox-button is-close" data-lightbox="close" aria-label="Close photo viewer">{icon('close', 'gallery2_lightbox-icon')}</a>
          <a href="#" class="gallery2_lightbox-button is-prev" data-lightbox="prev" aria-label="Previous photo">{icon('arrow', 'gallery2_lightbox-icon is-prev')}</a>
          <div class="gallery2_lightbox-figure"><img src="lib-image:placeholder" alt="" class="gallery2_lightbox-image" loading="lazy"><p class="gallery2_lightbox-caption">1 / 6</p></div>
          <a href="#" class="gallery2_lightbox-button" data-lightbox="next" aria-label="Next photo">{icon('arrow', 'gallery2_lightbox-icon')}</a>
        </div>
        <div class="gallery2_script" data-wf-embed>{LIGHTBOX_JS}</div>
      </div>
    </div>
  </div>
</section>'''


MORE_JS = '''<script>(function(){var s=document.currentScript.closest('section');if(!s)return;var rows=[].slice.call(s.querySelectorAll('.blog7_item')),b=s.querySelector('.blog7_more'),st=s.querySelector('.blog7_status'),per=5,shown=per;if(!b||rows.length<=per)return;function draw(){rows.forEach(function(r,i){r.style.display=i>=shown?'none':''});b.style.display=shown>=rows.length?'none':'inline-flex';if(st)st.textContent='Showing '+Math.min(shown,rows.length)+' of '+rows.length+' posts'}b.setAttribute('role','button');b.addEventListener('click',function(e){e.preventDefault();var first=rows[shown];shown+=per;draw();if(first){var l=first.querySelector('a');if(l)l.focus()}});draw()})();</script>'''


def blog7():
    items = ''.join(f'''
            <li class="blog7_item">
              <a href="#" class="blog7_link">
                <p class="blog7_date">Mon 00, 2026</p>
                <div class="blog7_body">
                  <p class="blog7_label">Topic label {W[i]}</p>
                  <h2 class="blog7_title">Blog post title {W[i]}: a helpful guide for planning your event</h2>
                  <p class="blog7_text">Post summary in one or two sentences, so readers know what they will learn before they click through.</p>
                </div>
                <span class="blog7_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span>
              </a>
            </li>''' for i in range(9))
    return f'''
<section class="section_blog7">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="blog7_header">
          <p class="text-style-tagline">Blog</p>
          <h1 class="heading-style-h1">Blog page title</h1>
          <p class="text-size-medium">Short line about what the blog covers and who it is for.</p>
        </div>
        <ol class="blog7_list">{items}
        </ol>
        <div class="blog7_footer">
          <p class="blog7_status" aria-live="polite">Showing 9 of 9 posts</p>
          <a href="#" class="blog7_more">Load more posts</a>
        </div>
        <div class="blog7_script" data-wf-embed>{MORE_JS}</div>
      </div>
    </div>
  </div>
</section>'''


FONTS = 'https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700;800&display=swap'


def build():
    body = [navbar7(), '<main class="main-wrapper">', header14(), layout19(), gallery1(), menu1(), gallery2(), blog7(), '</main>']
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cantina</title>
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
