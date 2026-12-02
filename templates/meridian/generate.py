from pathlib import Path

ICONS = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'arrow-up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
    'chat': '<path d="M4 5h16v11H8l-4 4z"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'users': '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0M16 4a3 3 0 0 1 0 6M21 20a6 6 0 0 0-4-5.6"/>',
    'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'calendar': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
}
W = ['one', 'two', 'three', 'four', 'five', 'six']


def sprite():
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg style="display:none" aria-hidden="true">{syms}</svg>'


def icon(name, cls='icon-embed-xsmall'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-{name}"/></svg></span>'


def img(cls, key, alt, eager=False):
    return f'<img src="lib-image:{key}" alt="{alt}" class="{cls}" loading="{"eager" if eager else "lazy"}">'


def logo(cls):
    return f'<a href="#" class="{cls}" aria-label="Home"><svg viewBox="0 0 150 34" width="150" height="34" aria-hidden="true"><circle cx="17" cy="17" r="13" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M17 4v26M4 17h26" stroke="currentColor" stroke-width="2" fill="none"/><text x="40" y="23" font-family="inherit" font-size="16" font-weight="700" fill="currentColor">Logo</text></svg></a>'


def navbar5():
    links = ''.join(f'<a href="#" class="navbar5_link">Nav link {i}</a>' for i in range(1, 8))
    utility = ''.join(f'<a href="#" class="navbar5_utility-link">{t}</a>' for t in ('Utility link one', 'Utility link two', 'email@example.com'))
    return f'''
<header class="navbar5_component">
  <a href="#main" class="navbar5_skip">Skip to main content</a>
  <div class="navbar5_utility">
    <div class="padding-global">
      <div class="container-large">
        <div class="navbar5_utility-inner">
          <p class="navbar5_utility-text"><strong>Brand name</strong> Short brand line</p>
          <div class="navbar5_utility-links">{utility}</div>
        </div>
      </div>
    </div>
  </div>
  <div class="padding-global">
    <div class="container-large">
      <div class="navbar5_container">
        {logo('navbar5_logo')}
        <nav class="navbar5_menu" id="navbar5-menu" aria-label="Main">
          <div class="navbar5_links">{links}</div>
        </nav>
        <div class="navbar5_actions">
          <a href="#" class="navbar5_signin">Sign in</a>
          <a href="#" class="button is-small">Become a member</a>
          <a href="#" class="navbar5_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="navbar5-menu">{icon('menu', 'icon-embed-small')}</a>
        </div>
      </div>
    </div>
  </div>
</header>'''


def header12():
    pills = ''.join(f'<div class="header12_pill"><span class="header12_pill-number">0{i}</span><span>Pillar label {W[i - 1]}</span></div>' for i in range(1, 4))
    return f'''
<section class="section_header12" id="main">
  {img('header12_bg', 'business-networking', '', True)}
  <div class="header12_overlay"></div>
  <div class="padding-global">
    <div class="container-large">
      <div class="header12_component">
        <p class="text-style-tagline">Hero eyebrow: regions or audience</p>
        <h1 class="heading-style-h1">Hero headline about where opportunity meets connection</h1>
        <p class="text-size-large">Hero description: who the organisation brings together and what members gain, in one or two sentences.</p>
        <div class="button-group"><a href="#" class="button">Primary action</a><a href="#" class="button is-inverse">Secondary action</a></div>
        <p class="header12_line">Short tagline line. Three ideas. One promise.</p>
        <div class="header12_pills">{pills}</div>
      </div>
    </div>
  </div>
</section>'''


def header13():
    items = ''.join(f'''
              <li class="header13_item">
                <a href="#event1" class="header13_link">
                  <span class="header13_place">{icon('pin', 'header13_pin')}<span>Location {W[i]}</span></span>
                  <span class="header13_name">Programme or event name {W[i]}</span>
                  <span class="header13_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span>
                </a>
              </li>''' for i in range(4))
    return f'''
<section class="section_header13">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="header13_component">
          <div class="header13_content">
            <p class="text-style-tagline">Programme eyebrow</p>
            <h1 class="heading-style-h1">Events headline about meeting the right people</h1>
            <p class="text-size-medium text-style-muted">Programme description: what the events are, who they are for and how to take part, in two sentences.</p>
            <div class="button-group"><a href="#event1" class="button">Explore events</a><a href="#" class="button is-secondary">Register interest</a></div>
          </div>
          <div class="header13_index">
            <p class="header13_label">Index label</p>
            <p class="heading-style-h5">Calendar title</p>
            <ol class="header13_list">{items}
            </ol>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout18():
    regions = ''.join(f'''
            <div class="layout18_region">
              <span class="layout18_badge" aria-hidden="true">R{i + 1}</span>
              <div><p class="layout18_name">Region name {W[i]}</p><p class="text-size-small text-style-muted">Short line about this region</p></div>
            </div>''' for i in range(4))
    return f'''
<section class="section_layout18">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout18_component">
          <div class="layout18_media">
            {img('layout18_image', 'architecture', 'City skyline representing an international market')}
            {img('layout18_image is-secondary', 'meeting-conversation', 'Professionals in conversation')}
            <div class="layout18_caption"><p class="text-style-tagline">Caption eyebrow</p><p class="layout18_caption-text">Caption line about a shared outlook.</p></div>
          </div>
          <div class="layout18_content">
            <p class="text-style-tagline">Regions eyebrow</p>
            <h2 class="heading-style-h2">Regions headline: different markets, shared ambitions</h2>
            <p class="text-size-medium text-style-muted">Regions intro: why these markets matter and how the network connects them, in two sentences.</p>
            <div class="layout18_regions">{regions}
            </div>
            <a href="#" class="button">Explore the network</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature18():
    items = ''.join(f'''
            <div class="feature18_item">
              {icon(ic, 'feature18_icon')}
              <div><h3 class="heading-style-h6">Engagement item {W[i]}</h3><p class="text-size-small text-style-muted">Short description of this way to take part.</p></div>
            </div>''' for i, ic in enumerate(['users', 'chat', 'spark']))
    return f'''
<section class="section_feature18">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header">
          <p class="text-style-tagline">Engage eyebrow</p>
          <h2 class="heading-style-h2">Engage headline: stay connected</h2>
          <p class="text-size-medium text-style-muted">Short intro to initiatives and ways to participate.</p>
        </div>
        <div class="feature18_component">
          <a href="#" class="feature18_feature">
            {img('feature18_image', 'conference-stage', 'Audience at a business conference')}
            <div class="feature18_feature-content">
              <p class="text-style-tagline">Feature eyebrow</p>
              <h3 class="heading-style-h3">Feature card headline</h3>
              <p>Feature card description in one or two sentences.</p>
              <span class="feature18_more"><span>View events</span><span class="feature18_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span></span>
            </div>
          </a>
          <div class="feature18_list">{items}
            <a href="#" class="button is-link">Contact the team</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def event1():
    status = ['Proposed', 'Proposed', 'Planned', 'Planned']
    cards = ''
    for i in range(4):
        mod = ' is-planned' if status[i] == 'Planned' else ''
        rows = ''.join(f'<div class="event1_row"><p class="event1_row-label">{l}</p><p class="event1_row-value">{v}</p></div>' for l, v in (('Date', 'To be announced'), ('Venue', 'Venue name or TBA'), ('Focus', 'Focus areas for this event')))
        cards += f'''
          <div class="event1_card">
            <div class="event1_top"><p class="event1_index">0{i + 1} / Region</p><span class="event1_status{mod}">{status[i]}</span></div>
            <div class="event1_place">{icon('pin', 'event1_pin')}<span>City, country</span></div>
            <h3 class="heading-style-h5">Event title {W[i]}: forum, summit or exchange</h3>
            <p class="text-style-muted">Event description: who attends and what they will gain, in one or two sentences.</p>
            <div class="event1_rows">{rows}</div>
            <a href="#" class="event1_button"><span>Register interest</span><span class="event1_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span></a>
          </div>'''
    return f'''
<section class="section_event1" id="event1">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="event1_header">
          <div class="section-header">
            <p class="text-style-tagline">Calendar eyebrow</p>
            <h2 class="heading-style-h2">Explore planned events</h2>
            <p class="text-size-medium text-style-muted">Short intro to the programme and how events are confirmed.</p>
          </div>
          <div class="event1_notice">{icon('info', 'event1_notice-icon')}<p><strong>Planning notice:</strong> listings are proposed or planned, and details are confirmed closer to each date.</p></div>
        </div>
        <div class="event1_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def footer5():
    col = lambda title, n: f'<div class="footer5_column"><p class="footer5_title">{title}</p>' + ''.join(f'<a href="#" class="footer5_link">{title} link {W[i]}</a>' for i in range(n)) + '</div>'
    cards = ''.join(f'<a href="#" class="footer5_card">{icon(ic, "footer5_card-icon")}<span><span class="footer5_card-eyebrow">{e}</span><span class="footer5_card-label">{l}</span></span><span class="footer5_card-arrow">{icon("arrow", "icon-1x1-xsmall")}</span></a>' for ic, e, l in (('mail', 'Get in touch', 'Contact the team'), ('users', 'Join the community', 'Membership enquiries')))
    return f'''
<footer class="footer5_component">
  <div class="padding-global">
    <div class="container-large">
      <div class="footer5_top">
        <div class="footer5_brand">{logo('footer5_logo')}<p class="text-size-small">Short organisation description for the footer: who you connect and where.</p><a href="#" class="button is-small">Become a member</a></div>
        {col('Explore', 5)}
        {col('Network', 5)}
        <div class="footer5_connect"><p class="footer5_title">Connect</p><p class="text-size-small">Short invitation to get in touch.</p><div class="footer5_cards">{cards}</div></div>
      </div>
      <div class="footer5_band">
        <span class="footer5_monogram" aria-hidden="true">L</span>
        <div><p class="footer5_slogan">Slogan in capitals. Shared progress.</p><p class="text-size-small">Supporting slogan line.</p></div>
        <a href="#" class="button is-inverse is-small">Let's connect</a>
      </div>
      <div class="footer5_bottom">
        <p class="text-size-small">© 2026 Organisation name. All rights reserved.</p>
        <div class="footer5_legal"><a href="#" class="footer5_link">Privacy policy</a><a href="#" class="footer5_link">Terms and conditions</a><a href="#main" class="footer5_top-link">Back to top {icon('arrow-up', 'icon-1x1-xsmall')}</a></div>
      </div>
    </div>
  </div>
</footer>'''


FONTS = 'https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap'


def build():
    body = [navbar5(), '<main class="main-wrapper">', header12(), layout18(), feature18(), header13(), event1(), '</main>', footer5()]
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Meridian</title>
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
