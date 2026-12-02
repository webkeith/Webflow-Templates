from pathlib import Path

ICONS = {
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'chevron': '<path d="M6 9l6 6 6-6"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'check': '<path d="M5 12l5 5L20 7"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    'star': '<path fill="currentColor" d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'badge': '<circle cx="12" cy="9" r="6"/><path d="M9 14l-1 7 4-2 4 2-1-7"/>',
    'route': '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h6"/>',
    'hospital': '<path d="M4 21V5h16v16M9 21v-4h6v4M12 8v5M9.5 10.5h5"/>',
    'users': '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0M16 4a3 3 0 0 1 0 6M21 20a6 6 0 0 0-4-5.6"/>',
    'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'chat': '<path d="M4 5h16v11H8l-4 4z"/>',
    'social': '<rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.5"/>',
}
ARROW = '<span class="icon-1x1-xsmall" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-arrow"/></svg></span>'
PHONE = '(000) 000-0000'
TEL = 'tel:+10000000000'
W = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']


def sprite():
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg style="display:none" aria-hidden="true">{syms}</svg>'


def icon(name, cls='icon-embed-xsmall'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-{name}"/></svg></span>'


def img(cls, key, alt, eager=False):
    load = 'eager' if eager else 'lazy'
    return f'<img src="lib-image:{key}" alt="{alt}" class="{cls}" loading="{load}">'


def logo(cls='navbar2_logo'):
    return f'<a href="#" class="{cls}" aria-label="Home"><svg viewBox="0 0 140 32" width="140" height="32" aria-hidden="true"><rect x="1" y="4" width="24" height="24" rx="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 20l5-9 5 9" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="34" y="22" font-family="inherit" font-size="15" font-weight="700" fill="currentColor">Logo</text></svg></a>'


def checks(n, text='Reassuring benefit statement'):
    return ''.join(f'<li class="check-list_item">{icon("check", "check-list_icon")}<span>{text}</span></li>' for _ in range(n))


def phone_block(cls='phone-block', dark=False):
    mod = f'{cls} is-dark' if dark else cls
    return f'<div class="{mod}"><span class="phone-block_icon">{icon("phone")}</span><div><p class="phone-block_label">Available 24/7</p><a href="{TEL}" class="phone-block_number">{PHONE}</a></div></div>'


def reviews(n, cls='review'):
    return ''.join(f'''<div class="{cls}_card">
              <div class="{cls}_stars" aria-label="5 out of 5 stars">{''.join(icon('star', 'review_star') for _ in range(5))}</div>
              <p class="{cls}_quote">"Short review quote from a patient or family member goes here."</p>
              <div class="{cls}_author"><span class="review_avatar" aria-hidden="true">{chr(65 + i)}</span><div><p class="text-weight-semibold text-size-small">Reviewer name</p><p class="text-size-tiny text-style-muted">Date of review</p></div></div>
            </div>''' for i in range(n))


def rating():
    return '<div class="rating"><p class="rating_value">4.9</p><div><div class="rating_stars" aria-hidden="true">' + ''.join(icon('star', 'review_star') for _ in range(5)) + '</div><p class="text-size-small text-style-muted">Average from 000+ reviews</p></div></div>'


NAV_JS_NOTE = ''


def navbar2():
    groups = [('Services', 6), ('Patients & families', 3), ('Conditions', 9)]
    dd = ''
    for gi, (label, n) in enumerate(groups):
        links = ''.join(f'<a href="#" class="navbar2_dropdown-link">{label[:-1] if label.endswith("s") else label} link {W[i]}</a>' for i in range(n))
        dd += f'''
          <div class="navbar2_dropdown">
            <a href="#" class="navbar2_dropdown-toggle" aria-expanded="false" aria-controls="navbar2-dd-{gi}"><span>{label}</span>{icon('chevron', 'navbar2_chevron')}</a>
            <nav class="navbar2_dropdown-list" id="navbar2-dd-{gi}" aria-label="{label}">{links}</nav>
          </div>'''
    msg = 'Announcement: short service update goes here. Call the 24/7 line for the fastest help.'
    return f'''
<header class="navbar2_component">
  <div class="navbar2_announcement" role="region" aria-label="Announcement">
    <div class="navbar2_ticker"><p class="navbar2_ticker-text">{msg}</p><p class="navbar2_ticker-text" aria-hidden="true">{msg}</p></div>
  </div>
  <div class="navbar2_bar">
    <div class="padding-global">
      <div class="container-large">
        <div class="navbar2_container">
          {logo()}
          <div class="navbar2_menu" id="navbar2-menu">
            <div class="navbar2_links">{dd}
              <a href="#" class="navbar2_link">For professionals</a>
              <a href="#" class="navbar2_link">Coverage</a>
              <a href="#" class="navbar2_link">Contact</a>
              <a href="#" class="navbar2_link">Blog</a>
            </div>
          </div>
          <div class="navbar2_actions">
            {phone_block('navbar2_phone')}
            <a href="{TEL}" class="button is-accent is-small">{icon('phone', 'icon-1x1-xsmall')}<span>Call now</span></a>
            <a href="#" class="navbar2_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="navbar2-menu">{icon('menu', 'icon-embed-small')}</a>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="navbar2_callbar">
    <a href="{TEL}" class="button is-accent is-small">Call now</a>
    <a href="#" class="button is-secondary is-small" data-callback-open>Request callback</a>
  </div>
</header>'''


def header5():
    return f'''
<section class="section_header5">
  <div class="padding-global">
    <div class="container-large">
      <div class="header5_component">
        <div class="header5_content">
          <p class="text-style-tagline is-accent">Hero tagline</p>
          <h1 class="heading-style-h1">Hero headline that reassures and states the outcome</h1>
          <p class="text-size-medium text-style-muted">Hero description: who you help, how fast and where, in one or two calm, specific sentences.</p>
          <div class="header5_actions">
            <a href="{TEL}" class="button is-accent is-large">{icon('phone', 'icon-1x1-xsmall')}<span>Call for immediate help</span></a>
            {phone_block()}
          </div>
          <p class="header5_alt text-size-small">Can't call right now? <a href="#" class="text-link" data-callback-open>Request a call back</a></p>
        </div>
        <div class="header5_collage">
          {img('header5_image is-main', 'aircraft-exterior', 'Medical aircraft on the tarmac at dusk', True)}
          {img('header5_image is-top', 'medical-crew', 'Clinical team preparing a patient for transport')}
          {img('header5_image is-bottom', 'patient-care', 'Nurse caring for a patient on board')}
        </div>
      </div>
    </div>
  </div>
  <div class="header5_reviews">
    <div class="padding-global"><div class="container-large"><div class="header5_reviews-inner">
      {rating()}
      <div class="marquee" aria-label="Patient reviews"><div class="marquee_track">{reviews(6)}</div><div class="marquee_track" aria-hidden="true">{reviews(6)}</div></div>
    </div></div></div>
  </div>
</section>'''


def header6():
    return f'''
<section class="section_header6">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="header6_component">
          <div class="header6_content">
            <p class="text-style-tagline is-accent">Page tagline</p>
            <h1 class="heading-style-h2">Service page headline goes here</h1>
            <p class="text-size-medium text-style-muted">Service description: what this service is, who it is for, and what the visitor should do next.</p>
            <p class="text-style-muted">Optional second paragraph with supporting detail about coordination, coverage or insurance.</p>
            <div class="button-group"><a href="{TEL}" class="button is-accent">Call us today</a><a href="#" class="button is-secondary">Request a quote</a></div>
          </div>
          <div class="header6_media">
            {img('header6_image is-main', 'patient-care', 'Clinical team caring for a patient')}
            {img('header6_image is-overlap', 'aircraft-exterior', 'Medical aircraft ready for departure')}
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def cta2():
    return f'''
<section class="section_cta2">
  <div class="padding-global">
    <div class="container-large">
      <div class="cta2_component">
        <div class="cta2_content">
          <h2 class="heading-style-h3">Call-to-action headline for immediate help</h2>
          {phone_block('phone-block', True)}
        </div>
        <div class="button-group"><a href="{TEL}" class="button is-accent">Call now</a><a href="#" class="button is-inverse" data-callback-open>Request callback</a></div>
      </div>
    </div>
  </div>
</section>'''


def cta3():
    return f'''
<section class="section_cta3">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="cta3_component">
          <div class="cta3_content">
            <h2 class="heading-style-h3">Closing headline for professionals or families</h2>
            <p class="text-style-muted">One supporting sentence about what happens after they reach out.</p>
            <a href="#" class="button is-primary">Arrange a transport</a>
          </div>
          {img('cta3_image', 'medical-crew', 'Clinical team loading a stretcher into an aircraft')}
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature9():
    icons = ['clock', 'star', 'shield', 'heart', 'badge', 'users']
    items = ''.join(f'''
          <div class="feature9_item">
            <span class="feature9_icon">{icon(ic)}</span>
            <h3 class="heading-style-h6">Feature title {W[i]}</h3>
            <p class="text-style-muted">Feature description in one or two short sentences.</p>
          </div>''' for i, ic in enumerate(icons))
    return f'''
<section class="section_feature9">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header is-center">
          <p class="text-style-tagline is-accent">Why choose us</p>
          <h2 class="heading-style-h2">Trust and safety headline</h2>
          <p class="text-size-medium text-style-muted">Short introduction to certifications, experience and care standards.</p>
        </div>
        <div class="feature9_list">{items}
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature10():
    icons = ['route', 'heart', 'hospital', 'users', 'doc', 'chat']
    items = ''.join(f'''
          <div class="feature10_card">
            <span class="feature10_icon">{icon(ic)}</span>
            <h3 class="heading-style-h6">Service included {W[i]}</h3>
            <p class="text-size-small text-style-muted">What the team handles for the family at this step.</p>
          </div>''' for i, ic in enumerate(icons))
    return f'''
<section class="section_feature10">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header is-center">
          <p class="text-style-tagline is-accent">What's included</p>
          <h2 class="heading-style-h2">One call, everything coordinated</h2>
          <p class="text-size-medium text-style-muted">Short description of the end-to-end service.</p>
        </div>
        <div class="feature10_list">{items}
        </div>
        <div class="feature10_footer">
          <div class="button-group"><a href="#" class="button is-secondary" data-callback-open>Request callback</a><a href="{TEL}" class="button is-accent">Start with a call</a></div>
          {phone_block()}
        </div>
      </div>
    </div>
  </div>
</section>'''


def process4():
    steps = ''
    for i in range(1, 4):
        arrow = f'<span class="process4_arrow">{icon("arrow")}</span>' if i < 3 else ''
        steps += f'''
          <li class="process4_item">
            <p class="process4_label">Step <span class="process4_number">0{i}</span></p>
            <h3 class="heading-style-h5">Step heading {W[i-1]}</h3>
            <p class="text-style-muted">Step description: what happens and who handles it.</p>
            {arrow}
          </li>'''
    return f'''
<section class="section_process4">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header is-center">
          <p class="text-style-tagline is-accent">How it works</p>
          <h2 class="heading-style-h2">Process headline</h2>
          <p class="text-size-medium text-style-muted">Typical timeline or readiness statement.</p>
        </div>
        <ol class="process4_list">{steps}
        </ol>
      </div>
    </div>
  </div>
</section>'''


def layout4():
    return f'''
<section class="section_layout4">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout4_component">
          {img('layout4_image', 'medical-crew', 'Clinical team transferring a patient from ambulance to aircraft')}
          <div class="layout4_content">
            <p class="text-style-tagline is-accent">Tagline</p>
            <h2 class="heading-style-h2">Empathy headline for families</h2>
            <p class="text-size-medium text-style-muted">Acknowledge the situation and explain how the team supports the family.</p>
            <ul class="check-list">{checks(4)}</ul>
            <a href="{TEL}" class="button is-accent">{icon('phone', 'icon-1x1-xsmall')}<span>Call now</span></a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout5():
    return f'''
<section class="section_layout5">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout5_component">
          <div class="layout5_content">
            <span class="layout5_icon">{icon('shield')}</span>
            <h2 class="heading-style-h2">Insurance or coverage headline</h2>
            <p class="text-size-medium text-style-muted">Explain that the team checks benefits and handles authorisation.</p>
            <a href="{TEL}" class="layout5_button"><span>Call to check your coverage</span><span class="layout5_arrow">{icon('arrow', 'icon-1x1-xsmall')}</span></a>
            <p class="text-size-small text-style-muted">No obligation. Short reassurance note.</p>
          </div>
          <div class="layout5_media">
            {img('layout5_image', 'patient-care', 'Nurse checking on a patient during transport')}
            <div class="layout5_card">
              <p class="text-weight-semibold">Our specialists will:</p>
              <ul class="check-list is-compact">{checks(5, 'Specialist task')}</ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


TABS_JS = '''<script>(function(){var s=document.currentScript.closest('.section_layout6');if(!s)return;var tabs=[].slice.call(s.querySelectorAll('[role=tab]')),panes=[].slice.call(s.querySelectorAll('[role=tabpanel]'));s.classList.add('is-js');function show(i,f){tabs.forEach(function(t,j){var on=i===j;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;t.classList.toggle('is-active',on);panes[j].hidden=!on});if(f)tabs[i].focus()}tabs.forEach(function(t,i){t.addEventListener('click',function(e){e.preventDefault();show(i)});t.addEventListener('keydown',function(e){var k=e.key,n=tabs.length;if(k==='ArrowRight'||k==='ArrowDown'){e.preventDefault();show((i+1)%n,1)}if(k==='ArrowLeft'||k==='ArrowUp'){e.preventDefault();show((i-1+n)%n,1)}})});show(0)})();</script>'''


def layout6():
    names = ['Condition one', 'Condition two', 'Condition three', 'Condition four', 'Condition five', 'Condition six']
    keys = ['patient-care', 'medical-crew', 'aircraft-exterior', 'patient-care', 'medical-crew', 'aircraft-exterior']
    tabs = ''.join(f'<a href="#layout6-pane-{i}" class="layout6_tab{" is-active" if i == 0 else ""}" role="tab" id="layout6-tab-{i}" aria-controls="layout6-pane-{i}" aria-selected="{"true" if i == 0 else "false"}"><span>{n}</span>{ARROW}</a>' for i, n in enumerate(names))
    panes = ''.join(f'''
            <div class="layout6_pane" role="tabpanel" id="layout6-pane-{i}" aria-labelledby="layout6-tab-{i}">
              <div class="layout6_pane-content">
                <h3 class="heading-style-h4">{n}</h3>
                <p class="text-style-muted">Condition description: how the team supports this type of patient during transport.</p>
                <ul class="check-list">{checks(4, 'Care capability')}</ul>
                <div class="button-group"><a href="#" class="button is-secondary is-small">Learn more</a><a href="{TEL}" class="button is-accent is-small">Call now</a></div>
              </div>
              {img('layout6_image', k, 'Photo illustrating care for this condition')}
            </div>''' for i, (n, k) in enumerate(zip(names, keys)))
    return f'''
<section class="section_layout6">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header">
          <p class="text-style-tagline is-accent">Conditions</p>
          <h2 class="heading-style-h2">Conditions we help with</h2>
          <p class="text-size-medium text-style-muted">Short introduction to the patient types and specialties covered.</p>
        </div>
        <div class="layout6_component">
          <div class="layout6_tabs" role="tablist" aria-label="Conditions">{tabs}</div>
          <div class="layout6_panes">{panes}
          </div>
        </div>
        <div class="layout6_script" data-wf-embed>{TABS_JS}</div>
      </div>
    </div>
  </div>
</section>'''


def layout7():
    rows = ''
    for i in range(3):
        mod = ' is-reversed' if i % 2 else ''
        media = (f'<div class="layout7_media">{img("layout7_image", "aircraft-exterior", "Medical aircraft interior prepared for a patient")}</div>' if i != 1 else
                 f'<div class="layout7_media is-stacked">{img("layout7_image", "medical-crew", "Clinical crew at work")}<span class="layout7_badge">{icon("badge", "icon-embed-small")}<span>Award or accreditation label</span></span></div>')
        extra = f'<ul class="check-list">{checks(3, "Key point for this topic")}</ul>' if i != 2 else ''
        rows += f'''
          <div class="layout7_row{mod}">
            {media}
            <div class="layout7_content">
              <h3 class="heading-style-h3">Content row heading {W[i]}</h3>
              <p class="text-style-muted">Rich-text paragraph explaining the topic in plain language. Link to <a href="#" class="text-link">a related page</a> where helpful.</p>
              {extra}
              <a href="{TEL}" class="button is-link">Call us today {ARROW}</a>
            </div>
          </div>'''
    return f'''
<section class="section_layout7">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout7_list">{rows}
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout8():
    tiles = ''.join(f'<a href="#" class="layout8_tile" aria-label="Region {i}">R{i}</a>' for i in range(1, 37))
    cities = ''.join(f'<a href="#" class="layout8_city">City name {i}</a>' for i in range(1, 17))
    return f'''
<section class="section_layout8">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="layout8_component">
          <div class="layout8_intro">
            <p class="text-style-tagline is-accent">Coverage</p>
            <h2 class="heading-style-h2">Coverage area headline</h2>
            <p class="text-size-medium text-style-muted">Explain the service area and how to find a local page.</p>
          </div>
          <nav class="layout8_map" aria-label="Regions served">{tiles}</nav>
        </div>
        <div class="layout8_cities">
          <h3 class="heading-style-h5">Locations by city</h3>
          <nav class="layout8_city-list" aria-label="Cities served">{cities}</nav>
        </div>
      </div>
    </div>
  </div>
</section>'''


def layout9():
    cards = ''.join(f'''
          <div class="layout9_card">
            <h3 class="heading-style-h6">Facility name {W[i]}</h3>
            <p class="text-size-small text-style-muted">Short description of the facility and why it matters for transfers.</p>
            <a href="#" class="layout9_detail">{icon('pin', 'icon-1x1-xsmall')}<span>Street address, City, ST 00000</span></a>
            <a href="{TEL}" class="layout9_detail">{icon('phone', 'icon-1x1-xsmall')}<span>{PHONE}</span></a>
          </div>''' for i in range(6))
    return f'''
<section class="section_layout9">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header">
          <h2 class="heading-style-h3">Directory heading (airports, hospitals)</h2>
          <p class="text-style-muted">Short note on how this list is used.</p>
        </div>
        <div class="layout9_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def stats3():
    stats = ''.join(f'<div class="stats3_item"><p class="stats3_value">{v}</p><p class="stats3_label">Stat label</p></div>' for v in ('00,000+', '50', '40+', '0,000+'))
    return f'''
<section class="section_stats3">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="stats3_component">
          <h2 class="heading-style-h3">Scale and reach headline</h2>
          <div class="stats3_list">{stats}</div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def testimonial3():
    return f'''
<section class="section_testimonial3">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="testimonial3_header">
          <div>
            <p class="text-style-tagline is-accent">Reviews</p>
            <h2 class="heading-style-h2">Families trust us when it matters most</h2>
          </div>
          {rating()}
        </div>
      </div>
    </div>
  </div>
  <div class="marquee is-section" aria-label="Patient reviews"><div class="marquee_track">{reviews(8)}</div><div class="marquee_track" aria-hidden="true">{reviews(8)}</div></div>
  <div class="padding-global"><div class="container-large"><div class="testimonial3_footer">
    <a href="#" class="button is-link">More patient stories {ARROW}</a>
    <a href="{TEL}" class="button is-accent">Call for immediate help</a>
  </div></div></div>
</section>'''


def faq4():
    items = ''.join(f'''
          <div class="faq4_item">
            <div class="faq4_question"><h3 class="heading-style-h6">Frequently asked question {W[i]}?</h3>{icon('plus', 'faq4_icon')}</div>
            <div class="faq4_answer"><p class="text-style-muted">Answer to the question in two or three plain sentences. Point to the phone line when a conversation is faster.</p></div>
          </div>''' for i in range(6))
    return f'''
<section class="section_faq4">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="section-header is-center">
          <h2 class="heading-style-h2">Frequently asked questions</h2>
          <p class="text-style-muted">Optional intro: our team is available 24/7 for anything not covered here.</p>
        </div>
        <div class="faq4_list">{items}
        </div>
      </div>
    </div>
  </div>
</section>'''


def logo3():
    items = ''.join(f'<div class="logo3_item"><span class="logo3_badge">{icon("badge", "icon-embed-small")}</span><h3 class="heading-style-h6">Certification name {W[i]}</h3></div>' for i in range(8))
    return f'''
<section class="section_logo3">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="section-header is-center"><h2 class="heading-style-h3">Certifications and accreditations</h2></div>
        <div class="logo3_list">{items}</div>
      </div>
    </div>
  </div>
</section>'''


def form_html(prefix, last='Diagnosis or reason for transport', button='Request a call'):
    return f'''<form action="#" method="post"><div class="form_grid">
<div class="form_field"><label class="form_label" for="{prefix}-first">First name *</label><input class="form_input" id="{prefix}-first" name="first" type="text" autocomplete="given-name" required></div>
<div class="form_field"><label class="form_label" for="{prefix}-last">Last name *</label><input class="form_input" id="{prefix}-last" name="last" type="text" autocomplete="family-name" required></div>
<div class="form_field"><label class="form_label" for="{prefix}-email">Email *</label><input class="form_input" id="{prefix}-email" name="email" type="email" autocomplete="email" required></div>
<div class="form_field"><label class="form_label" for="{prefix}-phone">Phone *</label><input class="form_input" id="{prefix}-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div class="form_field is-full"><label class="form_label" for="{prefix}-msg">{last}</label><textarea class="form_input is-textarea" id="{prefix}-msg" name="message" rows="3"></textarea></div>
<div class="form_field is-full"><button class="form_button" type="submit">{button}</button><p class="form_note">Short privacy note. We only use these details to contact you.</p></div>
</div></form>'''


def contact4():
    return f'''
<section class="section_contact4">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="contact4_component">
          {img('contact4_bg', 'city-skyline', '')}
          <div class="contact4_content">
            <span class="contact4_icon">{icon('chat')}</span>
            <h2 class="heading-style-h2">Closing headline: you don't have to do this alone</h2>
            <p class="text-size-medium">Short reassurance: the team is available around the clock to review the situation and explain options.</p>
            <a href="{TEL}" class="button is-accent is-large">{icon('phone', 'icon-1x1-xsmall')}<span>Call for immediate help</span></a>
            {phone_block('phone-block', True)}
          </div>
          <div class="contact4_card">
            <h3 class="heading-style-h5">Request a call &amp; information</h3>
            <div class="contact4_form" data-wf-embed>{form_html('c4')}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def contact5():
    details = ''.join(f'<a href="{href}" class="contact5_detail">{icon(ic, "icon-1x1-xsmall")}<span><span class="contact5_detail-label">{lab}</span><span class="contact5_detail-value">{val}</span></span></a>'
                      for ic, lab, val, href in (('phone', 'Toll-free', PHONE, TEL), ('phone', 'International', PHONE, TEL), ('doc', 'Fax', PHONE, '#'), ('pin', 'Address', 'Street address, City, ST 00000', '#'), ('mail', 'Media contact', 'email@example.com', 'mailto:email@example.com')))
    return f'''
<section class="section_contact5">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="contact5_component">
          <div class="contact5_content">
            <h2 class="heading-style-h2">Contact section headline</h2>
            <p class="text-size-medium text-style-muted">Explain response times and when to call instead of filling in the form.</p>
            <div class="contact5_details">{details}</div>
          </div>
          <div class="contact5_card">
            <h3 class="heading-style-h5">Contact form heading</h3>
            <p class="text-size-small text-style-muted">Fill out this form and the team will contact you promptly.</p>
            <div class="contact5_form" data-wf-embed>{form_html('c5', 'Message', 'Send message')}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


POPUP_JS = '''<script>(function(){var s=document.currentScript.closest('.section_contact6');if(!s||s.dataset.ready||!document.querySelector('[data-callback-open]'))return;s.dataset.ready='1';var d=s.querySelector('.contact6_dialog'),x=s.querySelector('.contact6_close'),last;s.classList.add('is-js');s.setAttribute('role','dialog');s.setAttribute('aria-modal','true');s.setAttribute('aria-labelledby','contact6-title');s.hidden=true;document.body.appendChild(s);function f(){return [].slice.call(d.querySelectorAll('a[href],button,input,select,textarea')).filter(function(e){return !e.disabled&&e.offsetParent!==null})}function open(e){if(e)e.preventDefault();last=document.activeElement;s.hidden=false;document.documentElement.classList.add('is-locked');var q=f();if(q.length)q[0].focus()}function close(e){if(e)e.preventDefault();s.hidden=true;document.documentElement.classList.remove('is-locked');if(last)last.focus()}document.addEventListener('click',function(e){var t=e.target.closest('[data-callback-open]');if(t)open(e)});x.addEventListener('click',close);s.addEventListener('click',function(e){if(e.target===s)close(e)});document.addEventListener('keydown',function(e){if(s.hidden)return;if(e.key==='Escape')close(e);if(e.key==='Tab'){var q=f(),a=q[0],z=q[q.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}})})();</script>'''


def contact6():
    return f'''
<section class="section_contact6">
  <div class="padding-global">
    <div class="contact6_dialog">
      <a href="#" class="contact6_close" aria-label="Close">{icon('close', 'icon-embed-xsmall')}</a>
      <div class="contact6_intro">
        <h2 class="heading-style-h4" id="contact6-title">Popup headline: request a call back</h2>
        <p class="text-size-small text-style-muted">Short line: prefer to talk now? Call the 24/7 line.</p>
        <a href="{TEL}" class="button is-accent is-small">{icon('phone', 'icon-1x1-xsmall')}<span>Call now</span></a>
      </div>
      <div class="contact6_form" data-wf-embed>{form_html('c6')}</div>
      <div class="contact6_script" data-wf-embed>{POPUP_JS}</div>
    </div>
  </div>
</section>'''


def blog4():
    keys = ['aircraft-exterior', 'medical-crew', 'patient-care', 'city-skyline']
    cards = ''.join(f'''
          <a href="#" class="blog4_card">
            <div class="blog4_image-wrapper">{img('blog4_image', k, 'Social post photo')}</div>
            <p class="text-size-small">Social post caption preview goes here…</p>
            <div class="blog4_meta">{icon('heart', 'icon-1x1-xsmall')}<span>000</span>{icon('chat', 'icon-1x1-xsmall')}<span>00</span></div>
          </a>''' for k in keys)
    socials = ''.join(f'<a href="#" class="blog4_social" aria-label="Social profile {i}">{icon("social")}</a>' for i in range(1, 4))
    return f'''
<section class="section_blog4">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="section-header is-center">
          <h2 class="heading-style-h2">Follow us on social media</h2>
          <p class="text-style-muted">Short line about the stories shared on social channels.</p>
        </div>
        <div class="blog4_list">{cards}
        </div>
        <div class="blog4_footer"><a href="#" class="button is-secondary">Follow us {ARROW}</a><div class="blog4_socials">{socials}</div></div>
      </div>
    </div>
  </div>
</section>'''


def blog5():
    items = ''.join(f'''
          <a href="#" class="blog5_card">
            <div class="blog5_image-wrapper">{img('blog5_image', k, 'Patient story cover photo')}</div>
            <div class="blog5_content">
              <h2 class="heading-style-h4">Patient story name {W[i]}</h2>
              <p class="text-style-muted">Story excerpt: the situation, the challenge and how the journey ended, in two or three sentences.</p>
              <span class="button is-link">Read the story {ARROW}</span>
            </div>
          </a>''' for i, k in enumerate(['patient-care', 'medical-crew']))
    return f'''
<section class="section_blog5">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="blog5_list">{items}
        </div>
      </div>
    </div>
  </div>
</section>'''


def footer2():
    col = lambda title, n: f'<div class="footer2_column"><p class="footer2_title">{title}</p>' + ''.join(f'<a href="#" class="footer2_link">{title} link {W[i]}</a>' for i in range(n)) + '</div>'
    socials = ''.join(f'<a href="#" class="footer2_social" aria-label="Social profile {i}">{icon("social")}</a>' for i in range(1, 6))
    return f'''
<footer class="footer2_component">
  <div class="padding-global">
    <div class="container-large">
      <div class="footer2_top">
        <div class="footer2_brand">
          {logo('footer2_logo')}
          <p class="text-size-small">Short company description for the footer: what you do and where.</p>
          <a href="#" class="footer2_contact">{icon('pin', 'icon-1x1-xsmall')}<span>Street address, City, ST 00000</span></a>
          <a href="{TEL}" class="footer2_contact">{icon('phone', 'icon-1x1-xsmall')}<span>{PHONE}</span></a>
        </div>
        {col('Quick links', 8)}
        {col('Information', 6)}
        <div class="footer2_column"><p class="footer2_title">Get in touch</p><div class="footer2_socials">{socials}</div></div>
      </div>
      <div class="footer2_bottom">
        <p class="text-size-tiny">© 2026 Company name. All rights reserved. Legal disclaimer placeholder about operators and regulatory status.</p>
        <div class="footer2_legal"><a href="#" class="footer2_link">Terms and conditions</a><a href="#" class="footer2_link">Privacy policy</a></div>
      </div>
    </div>
  </div>
</footer>'''


FONTS = 'https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap'


def build():
    body = [navbar2(), '<main class="main-wrapper">', header5(), cta2(), feature9(), process4(), feature10(), layout4(), stats3(),
            layout5(), testimonial3(), layout6(), faq4(), contact4(), blog4(), header6(), layout7(), logo3(), contact5(), blog5(),
            layout8(), layout9(), cta3(), contact6(), '</main>', footer2()]
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Altitude: Medical &amp; emergency services</title>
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
