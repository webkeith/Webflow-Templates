from pathlib import Path

ICONS = {
    'chevron': '<path d="M6 9l6 6 6-6"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'check': '<path d="M5 12l5 5L20 7"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'minus': '<path d="M5 12h14"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'truck': '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7z"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'social': '<rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.5"/>',
    'cookie': '<circle cx="12" cy="12" r="9"/><circle cx="9" cy="9" r="1"/><circle cx="15" cy="13" r="1"/><circle cx="10" cy="15.5" r="1"/>',
}
W = ['one', 'two', 'three', 'four', 'five', 'six']
ARROW = '<span class="icon-1x1-xsmall" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-arrow"/></svg></span>'


def sprite():
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg style="display:none" aria-hidden="true">{syms}</svg>'


def icon(name, cls='icon-embed-xsmall'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-{name}"/></svg></span>'


def img(cls, key, alt, eager=False):
    return f'<img src="lib-image:{key}" alt="{alt}" class="{cls}" loading="{"eager" if eager else "lazy"}">'


def logo(cls):
    return f'<a href="#" class="{cls}" aria-label="Home"><svg viewBox="0 0 150 32" width="150" height="32" aria-hidden="true"><path d="M2 22h20l6-12h-20z" fill="currentColor"/><text x="36" y="22" font-family="inherit" font-size="16" font-weight="800" letter-spacing="1" fill="currentColor">LOGO</text></svg></a>'


SWITCH_JS = '''<script>(function(){var s=document.currentScript.closest('section');if(!s||s.querySelector('.is-grid'))return;var tabs=[].slice.call(s.querySelectorAll('[role=tab]')),panes=[].slice.call(s.querySelectorAll('[role=tabpanel]'));if(!tabs.length)return;s.classList.add('is-paged');var cur=0;function show(i,f){cur=i;tabs.forEach(function(t,j){var on=i===j;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;t.classList.toggle('is-active',on);panes[j].hidden=!on});if(f)tabs[i].focus()}tabs.forEach(function(t,i){t.addEventListener('click',function(e){e.preventDefault();show(i)});t.addEventListener('keydown',function(e){var n=tabs.length;if(e.key==='ArrowRight'||e.key==='ArrowDown'){e.preventDefault();show((i+1)%n,1)}if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();show((i-1+n)%n,1)}})});[].slice.call(s.querySelectorAll('[data-switch]')).forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();var n=tabs.length;show(b.getAttribute('data-switch')==='next'?(cur+1)%n:(cur-1+n)%n)})});show(0)})();</script>'''


def navbar3():
    groups = [('Services', 4), ('About', 3), ('Contact', 2)]
    dd = ''
    for gi, (label, n) in enumerate(groups):
        links = ''.join(f'<a href="#" class="navbar3_dropdown-link">{label} link {W[i]}</a>' for i in range(n))
        dd += f'''
            <div class="navbar3_dropdown">
              <a href="#" class="navbar3_dropdown-toggle" aria-expanded="false" aria-controls="navbar3-dd-{gi}"><span>{label}</span>{icon('chevron', 'navbar3_chevron')}</a>
              <nav class="navbar3_dropdown-list" id="navbar3-dd-{gi}" aria-label="{label}">{links}</nav>
            </div>'''
    return f'''
<header class="navbar3_component">
  <a href="#main" class="navbar3_skip">Skip to main content</a>
  <div class="padding-global">
    <div class="container-large">
      <div class="navbar3_container">
        {logo('navbar3_logo')}
        <div class="navbar3_menu" id="navbar3-menu">
          <div class="navbar3_links">
            <a href="#" class="navbar3_link">Home</a>{dd}
            <a href="#" class="navbar3_link">Solutions</a>
            <a href="#" class="navbar3_link">Tracking</a>
          </div>
        </div>
        <div class="navbar3_actions">
          <a href="#" class="navbar3_login">Log in</a>
          <a href="#" class="button is-small">Get a quote</a>
          <a href="#" class="navbar3_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="navbar3-menu">{icon('menu', 'icon-embed-small')}</a>
        </div>
      </div>
    </div>
  </div>
</header>'''


def header7():
    return f'''
<section class="section_header7" id="main">
  {img('header7_bg', 'truck-highway', '', True)}
  <div class="header7_overlay"></div>
  <div class="padding-global">
    <div class="container-large">
      <div class="header7_component">
        <p class="text-style-tagline">Hero tagline</p>
        <h1 class="heading-style-h1 text-style-allcaps">Hero headline for the core logistics promise</h1>
        <p class="text-size-large">Lead sentence: who you ship for, how far and what makes it reliable.</p>
        <p class="header7_text">Supporting sentence about tracking, visibility or service coverage.</p>
        <div class="button-group"><a href="#" class="button">Primary action</a><a href="#" class="button is-inverse">Secondary action</a></div>
      </div>
    </div>
  </div>
</section>'''


def header8():
    return '''
<section class="section_header8">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="header8_component">
          <p class="header8_label">Section label</p>
          <h1 class="heading-style-h1 text-style-allcaps">Page headline</h1>
          <p class="text-size-medium text-style-muted">Short page introduction or tagline.</p>
          <p class="header8_notice">Notice line: service advisory, seasonal delays or other important note.</p>
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature11():
    keys = ['freight-loading', 'warehouse-dock', 'truck-highway']
    cards = ''.join(f'''
          <div class="feature11_card">
            <div class="feature11_image-wrapper">{img('feature11_image', k, 'Photo representing this service')}</div>
            <div class="feature11_head">
              <h3 class="heading-style-h5 text-style-allcaps">Solution name {W[i]}</h3>
              <div class="feature11_toggle">{icon('plus', 'feature11_plus')}{icon('minus', 'feature11_minus')}</div>
            </div>
            <div class="feature11_body">
              <p class="text-style-muted">Solution description: what it is, the problem it solves and the main benefit, in two sentences.</p>
              <a href="#" class="button is-link">Read more {ARROW}</a>
            </div>
          </div>''' for i, k in enumerate(keys))
    return f'''
<section class="section_feature11">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="feature11_intro">
          <div class="feature11_intro-text">
            <h2 class="heading-style-h2 text-style-allcaps">Solutions headline</h2>
            <p class="text-size-medium text-style-muted">Company introduction: years in business, region served and what clients rely on you for.</p>
            <p class="text-style-muted">Second paragraph about technology, communication or compliance.</p>
          </div>
          {img('feature11_intro-image', 'warehouse-dock', 'Warehouse loading dock with trailers backed in')}
        </div>
        <div class="feature11_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout10():
    keys = ['truck-highway', 'feature-laptop', 'freight-loading', 'warehouse-dock']
    tabs = ''.join(f'<a href="#layout10-pane-{i}" class="layout10_dot{" is-active" if i == 0 else ""}" role="tab" id="layout10-tab-{i}" aria-controls="layout10-pane-{i}" aria-selected="{"true" if i == 0 else "false"}" aria-label="Service {i + 1}">0{i + 1}</a>' for i in range(4))
    panes = ''.join(f'''
            <div class="layout10_pane" role="tabpanel" id="layout10-pane-{i}" aria-labelledby="layout10-tab-{i}">
              <div class="layout10_pane-text">
                <h3 class="heading-style-h3 text-style-allcaps">Service name {W[i]}</h3>
                <p class="text-size-medium text-style-muted">Service description: modes, coverage and what is included, in two or three sentences.</p>
                <a href="#" class="button is-link">Learn about this service {ARROW}</a>
              </div>
              {img('layout10_image', k, 'Photo illustrating this service')}
            </div>''' for i, k in enumerate(keys))
    return f'''
<section class="section_layout10">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout10_header">
          <div class="layout10_header-text">
            <h2 class="heading-style-h2 text-style-allcaps">Services overview headline</h2>
            <p class="text-size-medium text-style-muted">Short introduction to tailored services for different shipping needs.</p>
          </div>
          <div class="layout10_controls">
            <a href="#" class="layout10_arrow" data-switch="prev" aria-label="Previous service">{icon('arrow', 'layout10_arrow-icon is-prev')}</a>
            <div class="layout10_dots" role="tablist" aria-label="Services">{tabs}</div>
            <a href="#" class="layout10_arrow" data-switch="next" aria-label="Next service">{icon('arrow', 'layout10_arrow-icon')}</a>
          </div>
        </div>
        <div class="layout10_component">{panes}
        </div>
        <div class="layout10_script" data-wf-embed>{SWITCH_JS}</div>
      </div>
    </div>
  </div>
</section>'''


def layout11():
    zones = [('Next day', 3), ('2–3 days', 8), ('3–4 days', 6), ('4–5 days', 8), ('5–6 days', 5)]
    tabs = ''.join(f'<a href="#layout11-pane-{i}" class="layout11_tab{" is-active" if i == 0 else ""}" role="tab" id="layout11-tab-{i}" aria-controls="layout11-pane-{i}" aria-selected="{"true" if i == 0 else "false"}"><span class="layout11_tab-number">{i + 1}</span><span>{label}</span></a>' for i, (label, n) in enumerate(zones))
    panes = ''.join(f'''
            <div class="layout11_zone is-zone{i + 1}" role="tabpanel" id="layout11-pane-{i}" aria-labelledby="layout11-tab-{i}">
              <div class="layout11_zone-head"><span class="layout11_swatch"></span><h3 class="heading-style-h5 text-style-allcaps">{label}</h3></div>
              <ul class="layout11_states">{''.join(f'<li>State name</li>' for _ in range(n))}</ul>
            </div>''' for i, (label, n) in enumerate(zones))
    return f'''
<section class="section_layout11">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout11_header">
          <div>
            <h2 class="heading-style-h2 text-style-allcaps">Transit times headline</h2>
            <p class="text-size-medium text-style-muted">Explain how transit times are counted (business days from pickup) and when they vary.</p>
          </div>
          <a href="#" class="button">Get a rate quote</a>
        </div>
        <div class="layout11_tabs" role="tablist" aria-label="Transit zones">{tabs}</div>
        <div class="layout11_component">{panes}
        </div>
        <div class="layout11_script" data-wf-embed>{SWITCH_JS}</div>
      </div>
    </div>
  </div>
</section>'''


def layout12():
    items = ''.join(f'<li class="layout12_item">{icon("check", "layout12_check")}<span>Capability or service feature {W[i]}</span></li>' for i in range(6))
    return f'''
<section class="section_layout12">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout12_component">
          <div class="layout12_content">
            <h2 class="heading-style-h2 text-style-allcaps">Service headline</h2>
            <p class="text-size-medium text-style-muted">Service overview: what you deliver, for whom, and the business value.</p>
            <p class="text-style-muted">Second paragraph about network, carriers or capabilities.</p>
            <p class="text-weight-semibold">Lead-in line for the list below:</p>
            <ul class="layout12_list">{items}</ul>
            <a href="#" class="button">Request a quote</a>
          </div>
          {img('layout12_image', 'freight-loading', 'Freight being loaded onto a trailer')}
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout13():
    zone_of = [1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 2, 3, 4, 5, 3, 4, 5, 4, 5, 4, 5, 5]
    tiles = ''.join(f'<a href="#" class="layout13_tile is-zone{z}" aria-label="Region {i + 1}, zone {z}">R{i + 1}</a>' for i, z in enumerate(zone_of))
    legend = ''.join(f'<li class="layout13_legend-item"><span class="layout13_swatch is-zone{i + 1}"></span><span>{label}</span></li>' for i, label in enumerate(['Next day', '2–3 days', '3–4 days', '4–5 days', '5–6 days']))
    return f'''
<section class="section_layout13">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout13_component">
          <div class="layout13_intro">
            <h2 class="heading-style-h3 text-style-allcaps">Service area headline</h2>
            <p class="text-style-muted">Short explanation of the coverage map and how zones relate to delivery times.</p>
            <ul class="layout13_legend" aria-label="Map legend">{legend}</ul>
          </div>
          <nav class="layout13_map" aria-label="Service regions">{tiles}</nav>
        </div>
      </div>
    </div>
  </div>
</section>'''


def faq5():
    items = ''.join(f'''
          <div class="faq5_item">
            <div class="faq5_question"><h3 class="heading-style-h6 text-style-allcaps">Frequently asked question {W[i]}?</h3><div class="faq5_toggle">{icon('plus', 'faq5_plus')}{icon('minus', 'faq5_minus')}</div></div>
            <div class="faq5_answer"><p class="text-style-muted">Answer in two or three sentences, with a link to <a href="#" class="text-link">a related resource</a> where useful.</p></div>
          </div>''' for i in range(5))
    return f'''
<section class="section_faq5">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="faq5_component">
          <h2 class="heading-style-h2 text-style-allcaps">Frequently asked questions</h2>
          <div class="faq5_list">{items}
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def footer3():
    form = '''<form action="#" method="post" class="footer3_form"><label class="hide" for="footer3-email">Email address</label><input class="form_input" id="footer3-email" type="email" name="email" placeholder="Email address" autocomplete="email" required><button class="form_button" type="submit">Subscribe</button></form><p class="form_note">By subscribing you agree to the privacy policy and consent to receive updates.</p>'''
    contacts = ''.join(f'<a href="{h}" class="footer3_contact">{icon(i, "icon-1x1-xsmall")}<span>{t}</span></a>' for i, t, h in (('pin', 'Street address, City, ST 00000', '#'), ('phone', '000.000.0000', 'tel:+10000000000'), ('mail', 'dispatch@example.com', 'mailto:dispatch@example.com')))
    links = ''.join(f'<a href="#" class="footer3_link">Quick link {W[i]}</a>' for i in range(4))
    socials = ''.join(f'<a href="#" class="footer3_social" aria-label="Social profile {i}">{icon("social")}</a>' for i in range(1, 5))
    return f'''
<footer class="footer3_component">
  <div class="padding-global">
    <div class="container-large">
      <div class="footer3_top">
        <div class="footer3_brand">{logo('footer3_logo')}<div class="footer3_contacts">{contacts}</div></div>
        <div class="footer3_column"><p class="footer3_title">Quick links</p>{links}</div>
        <div class="footer3_column"><p class="footer3_title">Connect</p><div class="footer3_socials">{socials}</div></div>
        <div class="footer3_newsletter">
          <p class="footer3_title">Newsletter headline: get the latest news and updates</p>
          <div class="footer3_form-wrapper" data-wf-embed>{form}</div>
        </div>
      </div>
      <div class="footer3_bottom"><p class="text-size-small">© 2026 Company name. All rights reserved.</p><a href="#" class="footer3_link" data-consent-open>Cookie preferences</a></div>
    </div>
  </div>
</footer>'''


CONSENT_JS = '''<script>(function(){var s=document.currentScript.closest('.section_consent1');if(!s||s.dataset.ready)return;s.dataset.ready='1';var KEY='consent-prefs',bar=s.querySelector('.consent1_banner'),dlg=s.querySelector('.consent1_dialog'),boxes=[].slice.call(s.querySelectorAll('input[data-consent]')),last;var saved=null;try{saved=JSON.parse(localStorage.getItem(KEY))}catch(e){}s.classList.add('is-js');document.body.appendChild(s);dlg.setAttribute('role','dialog');dlg.setAttribute('aria-modal','true');dlg.hidden=true;bar.hidden=!!saved;if(saved)boxes.forEach(function(b){b.checked=!!saved[b.dataset.consent]});function store(v){var o={};boxes.forEach(function(b){o[b.dataset.consent]=v===null?b.checked:v});try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}document.dispatchEvent(new CustomEvent('consentchange',{detail:o}));bar.hidden=true;close()}function focusables(){return [].slice.call(dlg.querySelectorAll('a[href],button,input')).filter(function(e){return !e.disabled})}function open(e){if(e)e.preventDefault();last=document.activeElement;dlg.hidden=false;s.classList.add('is-dialog');var f=focusables();if(f.length)f[0].focus()}function close(e){if(e)e.preventDefault();if(dlg.hidden)return;dlg.hidden=true;s.classList.remove('is-dialog');if(last&&last.focus)last.focus()}s.addEventListener('click',function(e){var a=e.target.closest('[data-consent-action]');if(!a)return;e.preventDefault();var k=a.getAttribute('data-consent-action');if(k==='accept')store(true);if(k==='reject')store(false);if(k==='save')store(null);if(k==='prefs')open();if(k==='close')close()});document.addEventListener('click',function(e){if(e.target.closest('[data-consent-open]'))open(e)});document.addEventListener('keydown',function(e){if(dlg.hidden)return;if(e.key==='Escape')close(e);if(e.key==='Tab'){var f=focusables(),a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}})})();</script>'''


def consent1():
    cats = [('essential', 'Essential', 'Required for the site to work. Always on.', True), ('marketing', 'Marketing', 'Used to show relevant ads and measure campaigns.', False), ('personalization', 'Personalization', 'Remembers choices such as region or language.', False), ('analytics', 'Analytics', 'Helps us understand how the site is used.', False)]
    rows = ''.join(f'''<div class="consent1_category"><div><p class="consent1_category-title">{name}</p><p class="consent1_category-text">{text}</p></div><label class="consent1_switch"><input type="checkbox" data-consent="{key}"{" checked disabled" if req else ""}><span class="consent1_slider"></span><span class="hide">{name}</span></label></div>''' for key, name, text, req in cats)
    dialog = f'''<div class="consent1_dialog" aria-labelledby="consent1-title"><div class="consent1_dialog-head"><p class="consent1_dialog-title" id="consent1-title">Privacy preference center</p><a href="#" class="consent1_close" data-consent-action="close" aria-label="Close">×</a></div><p class="consent1_text">Short explanation of how the site uses storage and that visitors can choose which categories to allow.</p>{rows}<div class="consent1_actions"><a href="#" class="consent1_button is-ghost" data-consent-action="reject">Reject all</a><a href="#" class="consent1_button is-ghost" data-consent-action="accept">Allow all</a><a href="#" class="consent1_button" data-consent-action="save">Save my preferences</a></div></div>
{CONSENT_JS}'''
    return f'''
<section class="section_consent1" aria-label="Cookie consent">
  <div class="consent1_banner">
    <div class="consent1_banner-text">{icon('cookie', 'consent1_icon')}<p class="consent1_text">Cookie notice: short sentence about storing cookies to improve the site, with a link to the <a href="#" class="text-link">privacy policy</a>.</p></div>
    <div class="consent1_actions"><a href="#" class="consent1_button is-ghost" data-consent-action="prefs">Preferences</a><a href="#" class="consent1_button" data-consent-action="accept">Accept all</a></div>
  </div>
  <div class="consent1_embed" data-wf-embed>{dialog}</div>
</section>'''


FONTS = 'https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&display=swap'


def build():
    body = [navbar3(), '<main class="main-wrapper">', header7(), feature11(), layout10(), layout11(), faq5(),
            header8(), layout12(), layout13(), consent1(), '</main>', footer3()]
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Linehaul — Logistics &amp; freight</title>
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
