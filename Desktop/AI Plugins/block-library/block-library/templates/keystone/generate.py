from pathlib import Path

ICONS = {
    'chevron': '<path d="M6 9l6 6 6-6"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'home': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'quote': '<path d="M7 7h4v4c0 3-1.5 5-4 6M14 7h4v4c0 3-1.5 5-4 6"/>',
    'badge': '<circle cx="12" cy="9" r="6"/><path d="M9 14l-1 7 4-2 4 2-1-7"/>',
    'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/>',
    'social': '<rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.5"/>',
    'search': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
}
W = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight']
ARROW = '<span class="icon-1x1-xsmall" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-arrow"/></svg></span>'


def sprite():
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg style="display:none" aria-hidden="true">{syms}</svg>'


def icon(name, cls='icon-embed-xsmall'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-{name}"/></svg></span>'


def img(cls, key, alt, eager=False):
    return f'<img src="lib-image:{key}" alt="{alt}" class="{cls}" loading="{"eager" if eager else "lazy"}">'


def logo(cls):
    return f'<a href="#" class="{cls}" aria-label="Home"><svg viewBox="0 0 150 34" width="150" height="34" aria-hidden="true"><path d="M3 18L17 6l14 12" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="13" y="18" width="8" height="12" rx="1" fill="currentColor"/><text x="40" y="23" font-family="inherit" font-size="16" font-weight="700" fill="currentColor">Logo</text></svg></a>'


def navbar4():
    groups = [('Loans', 6), ('Our team', 2), ('Resources', 2)]
    dd = ''
    for gi, (label, n) in enumerate(groups):
        links = ''.join(f'<a href="#" class="navbar4_dropdown-link">{label} link {W[i]}</a>' for i in range(n))
        dd += f'''
            <div class="navbar4_dropdown">
              <a href="#" class="navbar4_dropdown-toggle" aria-expanded="false" aria-controls="navbar4-dd-{gi}"><span>{label}</span>{icon('chevron', 'navbar4_chevron')}</a>
              <nav class="navbar4_dropdown-list" id="navbar4-dd-{gi}" aria-label="{label}">{links}</nav>
            </div>'''
    return f'''
<header class="navbar4_component">
  <div class="padding-global">
    <div class="container-large">
      <div class="navbar4_container">
        {logo('navbar4_logo')}
        <div class="navbar4_menu" id="navbar4-menu">
          <div class="navbar4_links">{dd}
            <a href="#" class="navbar4_link">Contact</a>
          </div>
        </div>
        <div class="navbar4_actions">
          <a href="#" class="button is-secondary is-small">Calculator</a>
          <a href="#" class="button is-small">Apply now</a>
          <a href="#" class="navbar4_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="navbar4-menu">{icon('menu', 'icon-embed-small')}</a>
        </div>
      </div>
    </div>
  </div>
</header>'''


def header9():
    return f'''
<section class="section_header9">
  {img('header9_bg', 'home-exterior', '', True)}
  <div class="header9_overlay"></div>
  <div class="padding-global">
    <div class="container-large">
      <div class="header9_component">
        {icon('home', 'header9_mark')}
        <h1 class="heading-style-h1">Hero headline about reaching the dream home</h1>
        <p class="text-size-large">Hero description: who you help and how you make home financing feel simple.</p>
        <div class="button-group is-center"><a href="#" class="button is-large">Apply now</a><a href="#" class="button is-inverse is-large">Mortgage calculator</a></div>
      </div>
    </div>
  </div>
</section>'''


def header10():
    return '''
<section class="section_header10">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="header10_component">
          <p class="text-style-tagline">Page tagline</p>
          <h1 class="heading-style-h1">Page headline</h1>
          <div class="header10_bar" aria-hidden="true"><span class="header10_bar-segment"></span><span class="header10_bar-segment is-accent"></span><span class="header10_bar-segment"></span></div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout14():
    return f'''
<section class="section_layout14">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout14_component">
          <div class="layout14_content">
            <p class="text-style-tagline">About us</p>
            <h2 class="heading-style-h2">About headline: your partner in home financing</h2>
            <p class="text-size-medium text-style-muted">About paragraph: what makes the team different, how you guide clients, and the outcome they can expect. Two or three sentences.</p>
            <a href="#" class="button is-link">Learn more about us {ARROW}</a>
          </div>
          <div class="layout14_media">
            <span class="layout14_shape" aria-hidden="true"></span>
            {img('layout14_image', 'family-home', 'Family standing in front of their new home')}
            <span class="layout14_shape is-dots" aria-hidden="true"></span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature12():
    keys = ['meeting-conversation', 'mobile-hand', 'family-home']
    cards = ''.join(f'''
          <div class="feature12_card">
            <div class="feature12_frame">
              <span class="feature12_frame-line" aria-hidden="true"></span>
              <div class="feature12_image-wrapper">{img('feature12_image', k, 'Photo illustrating this benefit')}</div>
            </div>
            <h3 class="heading-style-h5">Benefit title {W[i]}</h3>
            <p class="text-style-muted">Benefit description: what the client gets and why it matters, in one or two sentences.</p>
          </div>''' for i, k in enumerate(keys))
    return f'''
<section class="section_feature12">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="feature12_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature13():
    cards = ''.join(f'''
          <a href="#" class="feature13_card">
            <span class="feature13_tag">Loan type</span>
            <h3 class="heading-style-h4">Loan name {W[i]}</h3>
            <p class="text-style-muted">Who this loan is for and its main advantage, in one or two sentences.</p>
            <span class="feature13_more"><span>Explore this loan</span><span class="feature13_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span></span>
          </a>''' for i in range(6))
    return f'''
<section class="section_feature13">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header is-center">
          <p class="text-style-tagline">Loan options</p>
          <h2 class="heading-style-h2">Loan options headline</h2>
          <p class="text-size-medium text-style-muted">Short intro: there is a loan for first-time buyers and seasoned investors alike.</p>
        </div>
        <div class="feature13_list">{cards}
        </div>
        <div class="feature13_footer">
          <a href="#" class="feature13_button"><span class="feature13_button-inner"><span class="feature13_label">Schedule a call</span><span class="feature13_label" aria-hidden="true">Schedule a call</span></span></a>
        </div>
      </div>
    </div>
  </div>
</section>'''


CAROUSEL_JS = '''<script>(function(){var s=document.currentScript.closest('.section_testimonial4');if(!s)return;var t=s.querySelector('.testimonial4_track');s.querySelectorAll('[data-scroll]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();var c=t.querySelector('.testimonial4_card');var step=c?c.getBoundingClientRect().width+24:t.clientWidth;t.scrollBy({left:b.getAttribute('data-scroll')==='next'?step:-step,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})})})})();</script>'''


def testimonial4():
    cards = ''.join(f'''
          <div class="testimonial4_card">
            {icon('quote', 'testimonial4_quote-icon')}
            <p class="testimonial4_quote">"Client quote about how the team made the home-buying process smoother. Two or three sentences."</p>
            <div class="testimonial4_client">{img('testimonial4_avatar', 'portrait-support', 'Client portrait')}<div><p class="text-weight-semibold">Client name</p><p class="text-size-small text-style-muted">Client</p></div></div>
          </div>''' for _ in range(6))
    return f'''
<section class="section_testimonial4">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="testimonial4_header">
          <div><p class="text-style-tagline">Testimonials</p><h2 class="heading-style-h2">Client testimonials headline</h2></div>
          <div class="testimonial4_controls">
            <a href="#" class="testimonial4_arrow" data-scroll="prev" aria-label="Previous testimonials">{icon('arrow', 'testimonial4_arrow-icon is-prev')}</a>
            <a href="#" class="testimonial4_arrow" data-scroll="next" aria-label="Next testimonials">{icon('arrow', 'testimonial4_arrow-icon')}</a>
          </div>
        </div>
        <div class="testimonial4_track" role="region" aria-label="Testimonials" tabindex="0">{cards}
        </div>
        <div class="testimonial4_script" data-wf-embed>{CAROUSEL_JS}</div>
      </div>
    </div>
  </div>
</section>'''


def cta4():
    return f'''
<section class="section_cta4">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="cta4_component">
          <div class="cta4_content">
            <h2 class="heading-style-h2">Careers headline: grow your career with us</h2>
            <p class="text-size-medium">Short pitch for licensed professionals: support, compensation and freedom.</p>
            <a href="#" class="button is-inverse">Join the team</a>
          </div>
          {img('cta4_image', 'meeting-conversation', 'Loan officers meeting with a client')}
        </div>
      </div>
    </div>
  </div>
  <div class="cta4_bar" aria-hidden="true"></div>
</section>'''


def blog6():
    keys = ['family-home', 'home-exterior', 'workspace-flatlay']
    cards = ''.join(f'''
          <a href="#" class="blog6_card">
            <div class="blog6_image-wrapper">{img('blog6_image', k, 'Article cover photo')}</div>
            <div class="blog6_meta"><span class="blog6_category">Category</span><span class="text-size-small text-style-muted">Jan 1, 2026</span></div>
            <h3 class="heading-style-h5">Article title {W[i]} goes here</h3>
            <p class="text-style-muted">Article excerpt in one or two sentences.</p>
          </a>''' for i, k in enumerate(keys))
    return f'''
<section class="section_blog6">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="blog6_header">
          <div><p class="text-style-tagline">Blog</p><h2 class="heading-style-h2">Blog headline: stay informed</h2><p class="text-size-medium text-style-muted">Short intro to insights and stories for homebuyers.</p></div>
          <a href="#" class="button is-secondary">Read all</a>
        </div>
        <div class="blog6_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


FILTER_JS = '''<script>(function(){var s=document.currentScript.closest('.section_team1');if(!s)return;var loc=s.querySelector('[data-filter-location]'),nm=s.querySelector('[data-filter-name]'),c=s.querySelector('[data-filter-count]'),empty=s.querySelector('.team1_empty');function run(){var l=loc.value,q=nm.value.trim().toLowerCase(),n=0;[].slice.call(s.querySelectorAll('[data-location]')).forEach(function(card){var nameEl=card.querySelector('h3');var ok=(!l||card.getAttribute('data-location')===l)&&(!q||(nameEl&&nameEl.textContent.toLowerCase().indexOf(q)>-1));card.hidden=!ok;if(ok)n++});c.textContent='Showing '+n+' loan officer'+(n===1?'':'s');if(empty)empty.hidden=n>0}loc.addEventListener('change',run);nm.addEventListener('input',run)})();</script>'''


def team1():
    regions = ['Region one', 'Region two', 'Region three']
    opts = ''.join(f'<option>{r}</option>' for r in regions)
    filters = f'''<div class="team1_filters"><div class="team1_field"><label class="form_label" for="team1-location">Location</label><select class="form_input" id="team1-location" data-filter-location><option value="">All locations</option>{opts}</select></div><div class="team1_field"><label class="form_label" for="team1-name">Name</label><input class="form_input" id="team1-name" type="search" placeholder="Search by name" autocomplete="off" data-filter-name></div></div><p class="team1_count" aria-live="polite" data-filter-count>Showing 8 loan officers</p><p class="team1_empty" hidden>No loan officers match these filters. Try another location or name.</p>
{FILTER_JS}'''
    cards = ''.join(f'''
          <div class="team1_card" data-location="{regions[i % 3]}">
            <div class="team1_image-wrapper">{img('team1_image', 'portrait-support', 'Loan officer headshot')}</div>
            <div class="team1_body">
              <span class="team1_region">{regions[i % 3]}</span>
              <h3 class="heading-style-h5">Officer name {W[i]}</h3>
              <a href="mailto:name@example.com" class="team1_contact">{icon('mail', 'icon-1x1-xsmall')}<span>name@example.com</span></a>
              <a href="tel:+10000000000" class="team1_contact">{icon('phone', 'icon-1x1-xsmall')}<span>(000) 000-0000</span></a>
              <div class="team1_actions"><a href="#" class="button is-secondary is-small">Meet officer</a><a href="#" class="button is-small">Apply</a></div>
            </div>
          </div>''' for i in range(8))
    return f'''
<section class="section_team1">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="team1_header">
          <h2 class="heading-style-h2">Talk to a loan specialist headline</h2>
          <p class="text-size-medium text-style-muted">Directory intro: an experienced team ready to guide first-time buyers and investors alike.</p>
        </div>
        <div class="team1_filter-wrapper" data-wf-embed>{filters}</div>
        <div class="team1_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout15():
    founders = ''.join(f'''
            <a href="#" class="layout15_person">
              {img('layout15_avatar', 'portrait-support', 'Founder headshot')}
              <span><span class="layout15_name">Founder name {W[i]}</span><span class="layout15_role">Co-founder &amp; role title</span></span>
              <span class="layout15_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span>
            </a>''' for i in range(2))
    return f'''
<section class="section_layout15">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout15_component">
          <div class="layout15_content">
            <p class="text-style-tagline">Who we are</p>
            <h2 class="heading-style-h2">Company story headline</h2>
            <h3 class="heading-style-h5">Supporting subheading about the founding idea</h3>
            <p class="text-style-muted">Founding story: who started the company, the problem they wanted to fix, and how the team works today. Three or four sentences.</p>
            <a href="#" class="button">Get started</a>
          </div>
          <div class="layout15_people">{founders}
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def footer4():
    col = lambda title, n: f'<div class="footer4_column"><p class="footer4_title">{title}</p>' + ''.join(f'<a href="#" class="footer4_link">{title} link {W[i]}</a>' for i in range(n)) + '</div>'
    form = '<form action="#" method="post" class="footer4_form"><label class="hide" for="footer4-email">Email address</label><input class="form_input" id="footer4-email" type="email" name="email" placeholder="Email address" autocomplete="email" required><button class="form_button" type="submit">Subscribe</button></form><p class="form_note">By subscribing you agree to the privacy policy and consent to receive updates.</p>'
    badges = ''.join(f'<div class="footer4_badge">{icon(ic, "footer4_badge-icon")}<span>{t}</span></div>' for ic, t in (('shield', 'Accreditation badge'), ('home', 'Equal housing badge'), ('badge', 'Award badge')))
    socials = ''.join(f'<a href="#" class="footer4_social" aria-label="Social profile {i}">{icon("social")}</a>' for i in range(1, 5))
    return f'''
<footer class="footer4_component">
  <div class="padding-global">
    <div class="container-large">
      <div class="footer4_top">
        <div class="footer4_brand">{logo('footer4_logo')}<p class="text-size-small">Short company description for the footer.</p><div class="footer4_socials">{socials}</div></div>
        {col('Quick links', 4)}
        {col('Loans', 6)}
        {col('Legal', 3)}
        <div class="footer4_newsletter"><p class="footer4_title">Subscribe</p><p class="text-size-small">Newsletter description: updates, rates and homebuying tips.</p><div class="footer4_form-wrapper" data-wf-embed>{form}</div></div>
      </div>
      <div class="footer4_badges">{badges}</div>
      <p class="footer4_disclaimer">Licensing disclaimer placeholder: company legal name, license numbers, registry ID, licensed states, principal office address and equal-housing statement.</p>
      <div class="footer4_bottom"><p class="text-size-small">© 2026 Company name. All rights reserved.</p><a href="#" class="footer4_link" data-consent-open>Cookie preferences</a></div>
    </div>
  </div>
</footer>'''


FONTS = 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap'


def build():
    body = [navbar4(), '<main class="main-wrapper">', header9(), layout14(), feature12(), feature13(), testimonial4(), cta4(), blog6(),
            header10(), team1(), layout15(), '</main>', footer4()]
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Keystone</title>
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
