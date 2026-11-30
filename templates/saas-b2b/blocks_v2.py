import sys
_main = sys.modules.get('__main__')
g = _main if hasattr(_main, 'ICONS') else __import__('generate')

g.ICONS.update({
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    'external': '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    'dash': '<path d="M6 12h12"/>',
})

A = g.A
icon = g.icon
ph = g.placeholder
WORDS = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']


def header3():
    stats = ''.join(f'<div class="header3_stat"><p class="header3_stat-value">{v}</p><p class="text-size-small text-style-muted">Stat label</p></div>' for v in ('90%', '50+', '24/7'))
    return f'''
<section class="section_header3 background-color-gray">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="header3_component">
          <div class="margin-bottom margin-small"><p class="text-style-tagline">Page tagline</p></div>
          <div class="margin-bottom margin-medium"><h1 class="heading-style-h1">Page headline goes here</h1></div>
          <div class="margin-bottom margin-large"><p class="text-size-medium text-style-muted">Short page introduction. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Suspendisse varius enim in eros elementum tristique.</p></div>
          <div class="button-group is-center">
            <a href="#" class="button">Primary action</a>
            <a href="#" class="button is-secondary">Secondary action</a>
          </div>
          <div class="header3_stats">{stats}</div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def header4():
    form = '''<form action="#" method="post"><div class="form_field-grid">
<div class="form_field"><label class="form_label" for="h4-first">First name</label><input class="form_input" id="h4-first" name="first" type="text" autocomplete="given-name" required></div>
<div class="form_field"><label class="form_label" for="h4-last">Last name</label><input class="form_input" id="h4-last" name="last" type="text" autocomplete="family-name" required></div>
<div class="form_field is-full"><label class="form_label" for="h4-email">Work email</label><input class="form_input" id="h4-email" name="email" type="email" autocomplete="email" required></div>
<div class="form_field is-full"><label class="form_label" for="h4-phone">Phone</label><input class="form_input" id="h4-phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="form_field is-full"><label class="form_label" for="h4-need">What do you need?</label><select class="form_input" id="h4-need" name="need"><option value="">Select one…</option><option>First option</option><option>Second option</option><option>Third option</option></select></div>
<div class="form_field is-full"><button class="form_button is-full" type="submit">Submit request</button><p class="form_note">Short consent note goes here.</p></div>
</div></form>'''
    chips = ''.join(f'<a href="#" class="header4_chip">{icon(i, "icon-1x1-xsmall")}<span>{t}</span></a>' for i, t in (('phone', 'Phone number'), ('mail', 'Email address')))
    return f'''
<section class="section_header4 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="header4_component">
          <div class="header4_content">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Page tagline</p></div>
            <div class="margin-bottom margin-medium"><h1 class="heading-style-h1">Headline with a form</h1></div>
            <div class="margin-bottom margin-large"><p class="text-size-medium text-style-muted">Short introduction that explains what happens after the visitor submits the form.</p></div>
            <div class="header4_chips">{chips}</div>
            {ph('header4_image', 'architecture')}
          </div>
          <div class="header4_card">
            <div class="margin-bottom margin-xsmall"><h2 class="heading-style-h5">Form heading</h2></div>
            <div class="margin-bottom margin-medium"><p class="text-size-small text-style-muted">Short form description.</p></div>
            <div class="header4_form" data-wf-embed>{form}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def process3():
    steps = ''.join(f'''
          <li class="process3_item">
            <span class="process3_number">0{i}</span>
            <div class="process3_body">
              <h3 class="heading-style-h5">Step heading {WORDS[i-1]}</h3>
              <div class="margin-top margin-xsmall"><p class="text-style-muted">Step description. Explain what the visitor needs to do or provide at this stage.</p></div>
              <ul class="process3_list">{''.join('<li>Requirement item</li>' for _ in range(3))}</ul>
            </div>
          </li>''' for i in range(1, 5))
    return f'''
<section class="section_process3 background-color-white">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge">
          <div class="margin-bottom margin-small"><p class="text-style-tagline">Tagline</p></div>
          <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Detailed instructions heading</h2></div>
          <p class="text-size-medium text-style-muted">Introduce the process and what the visitor should prepare before starting.</p>
        </div>
        <ol class="process3_list-wrapper">{steps}
        </ol>
      </div>
    </div>
  </div>
</section>'''


def feature5():
    items = ''.join(f'''
          <div class="feature5_item">
            <span class="feature5_icon">{icon('cube', 'icon-embed-xsmall')}</span>
            <h3 class="heading-style-h6">Feature title {WORDS[i]}</h3>
            <p class="text-style-muted">Feature description in one or two short sentences.</p>
          </div>''' for i in range(6))
    return f'''
<section class="section_feature5 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Tagline</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Feature grid heading</h2></div>
            <p class="text-size-medium text-style-muted">Short section introduction.</p>
          </div>
        </div>
        <div class="feature5_list">{items}
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature6():
    items = ''.join(f'''
          <div class="feature6_item" id="feature6-item-{i}">
            <p class="feature6_number">0{i}</p>
            <h3 class="heading-style-h5">Numbered point heading</h3>
            <p class="text-style-muted">Explain the benefit behind this point. Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>
          </div>''' for i in range(1, 7))
    return f'''
<section class="section_feature6 background-color-gray">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Tagline</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Numbered value points</h2></div>
            <p class="text-size-medium text-style-muted">Short introduction to the numbered list.</p>
          </div>
        </div>
        <div class="feature6_list">{items}
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature7():
    imgs = ['hero-team', 'meeting-conversation', 'portrait-support', 'feature-laptop', 'workspace-flatlay', 'architecture']
    items = ''.join(f'''
          <div class="feature7_card">
            <div class="feature7_image-wrapper">{ph('feature7_image', img)}</div>
            <h3 class="heading-style-h5">Principle heading</h3>
            <p class="text-style-muted">Principle description. Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>
          </div>''' for img in imgs)
    return f'''
<section class="section_feature7 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large align-center text-align-center">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Tagline</p></div>
            <h2 class="heading-style-h2">Values or principles heading</h2>
          </div>
        </div>
        <div class="feature7_list">{items}
        </div>
      </div>
    </div>
  </div>
</section>'''


def feature8():
    return f'''
<section class="section_feature8 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="feature8_component">
          <div class="feature8_content">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Why it matters</p></div>
            <div class="margin-bottom margin-medium"><h2 class="heading-style-h2">Problem statement headline</h2></div>
            <div class="feature8_text">
              <p class="text-size-medium text-style-muted">Describe the problem this audience faces. Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>
              <p class="text-size-medium text-style-muted">Explain the consequences of getting it wrong. Suspendisse varius enim in eros elementum tristique.</p>
            </div>
          </div>
          <div class="feature8_panel">
            <h3 class="heading-style-h5">Checklist heading</h3>
            <ul class="check-list">{g.check_items(5, 'Checklist item describing an outcome')}</ul>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def stats2():
    stats = ''.join(f'<div class="stats2_item"><p class="stats2_value">{v}</p><p class="text-weight-semibold">Stat label</p><p class="text-size-small text-style-muted">Supporting detail</p></div>' for v in ('1,000+', '120', '21', '&lt; 36h'))
    return f'''
<section class="section_stats2 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="stats2_component">
          <div class="stats2_header">
            <p class="text-style-tagline">Data exhibit tagline</p>
            <h2 class="heading-style-h3">Headline that frames the numbers</h2>
          </div>
          <div class="stats2_list">{stats}</div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def testimonial2():
    cards = ''.join(f'''
          <div class="testimonial2_card">
            <h3 class="heading-style-h6">Short testimonial title</h3>
            <p class="text-style-muted">"Customer quote goes here. Keep it to one or two sentences."</p>
            <div class="testimonial2_client"><span class="testimonial1_avatar" aria-hidden="true">{c}</span><div><p class="text-weight-semibold">Name Surname</p><p class="text-size-small text-style-muted">Role, Company</p></div></div>
          </div>''' for c in 'ABCDEF')
    return f'''
<section class="section_testimonial2 background-color-gray">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large align-center text-align-center">
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Testimonials grid heading</h2></div>
            <p class="text-size-medium text-style-muted">Short introduction to customer stories.</p>
          </div>
        </div>
        <div class="testimonial2_list">{cards}
        </div>
        <div class="margin-top margin-xlarge"><div class="button-group is-center"><a href="#" class="button is-secondary">Load more</a></div></div>
      </div>
    </div>
  </div>
</section>'''


def logo2():
    wall = ''.join(g.logo_svg('logo2_logo') for _ in range(12))
    cats = ''.join(f'''
            <div class="logo2_category">
              {ph('logo2_category-image', img)}
              <h3 class="heading-style-h6">Category name</h3>
              <p class="text-size-small text-style-muted">Category description in one sentence.</p>
              <ul class="logo2_names">{''.join('<li>Partner name</li>' for _ in range(4))}</ul>
            </div>''' for img in ('feature-laptop', 'architecture', 'mobile-hand'))
    return f'''
<section class="section_logo2 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge">
          <div class="max-width-large">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Integrations</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Logo wall heading</h2></div>
            <p class="text-size-medium text-style-muted">Short description of the partner network.</p>
          </div>
        </div>
        <div class="logo2_wall">{wall}</div>
        <div class="margin-top margin-xxlarge"><div class="logo2_categories">{cats}
        </div></div>
      </div>
    </div>
  </div>
</section>'''


def pricing2():
    def card(n):
        return f'''
          <div class="pricing2_card">
            <h3 class="heading-style-h6">Package name</h3>
            <p class="text-size-small text-style-muted">Who this package is for</p>
            <div class="pricing1_divider"></div>
            <ul class="pricing1_feature-list">{''.join('<li class="pricing1_feature"><span class="check-list_icon" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-check"/></svg></span><span>Included item</span></li>' for _ in range(n))}</ul>
            <a href="#" class="button is-secondary is-full">Request information</a>
          </div>'''
    return f'''
<section class="section_pricing2 background-color-gray">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Packages</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Role-based packages</h2></div>
            <p class="text-size-medium text-style-muted">Packages without published prices, grouped by role or use case.</p>
          </div>
        </div>
        <div class="pricing2_list">{card(8)}{card(7)}{card(9)}{card(6)}
        </div>
        <div class="margin-top margin-large"><a href="#" class="button is-link">Talk to a specialist{A}</a></div>
      </div>
    </div>
  </div>
</section>'''


def pricing3():
    def card(name, price, featured=False):
        badge = '<span class="pricing1_badge">Most popular</span>' if featured else ''
        cls = 'pricing3_card is-featured' if featured else 'pricing3_card'
        return f'''
          <div class="{cls}">
            {badge}
            <h3 class="heading-style-h5">{name}</h3>
            <p class="text-size-small text-style-muted">One-line package description.</p>
            <div class="margin-top margin-small"><p class="pricing3_price"><span class="text-size-small text-style-muted">starting from</span> <span class="pricing1_price-value">{price}</span></p></div>
            <ul class="pricing1_feature-list">{''.join('<li class="pricing1_feature"><span class="check-list_icon" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#i-check"/></svg></span><span>Included item</span></li>' for _ in range(4))}</ul>
            <a href="#" class="button is-full">Buy now</a>
            <div class="pricing3_qr">
              {ph('pricing3_qr-image', 'placeholder')}
              <div><p class="text-size-small text-weight-semibold">Pay from your phone</p><p class="text-size-small text-style-muted">Scan the code to open checkout.</p></div>
            </div>
          </div>'''
    return f'''
<section class="section_pricing3 background-color-white">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large align-center text-align-center">
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Self-serve purchase heading</h2></div>
            <p class="text-size-medium text-style-muted">Short explanation of what happens after payment.</p>
          </div>
        </div>
        <div class="pricing3_list">{card('Starter package', '$19')}{card('Complete package', '$39', True)}
        </div>
      </div>
    </div>
  </div>
</section>'''


def pricing4():
    rows = ''.join(f'''
            <li class="pricing4_row">
              <span class="pricing4_index">{i:02d}</span>
              <div class="pricing4_name"><p class="text-weight-semibold">Line item name</p><p class="text-size-small text-style-muted">Optional short description of the line item.</p></div>
              <p class="pricing4_price">$X.XX<span class="text-size-small text-style-muted"> / unit</span></p>
            </li>''' for i in range(1, 7))
    return f'''
<section class="section_pricing4 background-color-white">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="margin-bottom margin-large">
          <h2 class="heading-style-h3">Price list heading</h2>
          <div class="margin-top margin-xsmall"><p class="text-style-muted">Short note about how these prices apply.</p></div>
        </div>
        <p class="pricing4_category">Category label</p>
        <ul class="pricing4_list">{rows}
        </ul>
      </div>
    </div>
  </div>
</section>'''


def pricing5():
    check = '<span class="table_check" aria-label="Included"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg></span>'
    dash = '<span class="table_dash" aria-label="Not included">–</span>'
    rows = [('Turnaround', ['24h', '32h', '48h', '90h'])] + [(f'Feature row {WORDS[i]}', [check if j >= i // 2 else dash for j in range(4)]) for i in range(7)]
    body = ''.join(f'<tr><th scope="row">{r}</th>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>' for r, cells in rows)
    table = f'''<div class="table_scroll"><table class="table_matrix"><caption class="hide">Package comparison</caption><thead><tr><th scope="col">Feature</th><th scope="col">Package A</th><th scope="col">Package B</th><th scope="col" class="is-featured">Package C <span class="table_badge">Most popular</span></th><th scope="col">Package D</th></tr></thead><tbody>{body}</tbody></table></div><p class="table_note">Footnote about additional fees or conditions.</p>'''
    return f'''
<section class="section_pricing5 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge"><h2 class="heading-style-h3">What's included in each package</h2></div>
        <div class="pricing5_table" data-wf-embed>{table}</div>
      </div>
    </div>
  </div>
</section>'''


def faq_items(prefix, n):
    return ''.join(f'''
            <div class="{prefix}_item">
              <div class="{prefix}_question"><h3 class="heading-style-h6">Frequently asked question {WORDS[i]}?</h3>{icon('plus', prefix + '_icon')}</div>
              <div class="{prefix}_answer"><p class="text-style-muted">Answer to the question. Keep it short and specific, two or three sentences at most.</p></div>
            </div>''' for i in range(n))


def faq1():
    return f'''
<section class="section_faq1 background-color-white">
  <div class="padding-global">
    <div class="container-small">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge text-align-center">
          <div class="margin-bottom margin-small"><p class="text-style-tagline">FAQ</p></div>
          <h2 class="heading-style-h2">Frequently asked questions</h2>
        </div>
        <div class="faq1_list">{faq_items('faq1', 5)}
        </div>
        <div class="margin-top margin-large text-align-center"><a href="#" class="button is-link">See all questions{A}</a></div>
      </div>
    </div>
  </div>
</section>'''


def faq2():
    return f'''
<section class="section_faq2 background-color-gray">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="faq2_component">
          <div class="faq2_aside">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">FAQ</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h3">Still have questions?</h2></div>
            <div class="margin-bottom margin-medium"><p class="text-style-muted">Short invitation to contact the team.</p></div>
            <a href="#" class="button">Talk to the team</a>
          </div>
          <div class="faq2_list">{faq_items('faq2', 5)}
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def faq3():
    cats = ['Category one', 'Category two', 'Category three', 'Category four']
    chips = '<a href="#faq3-all" class="faq3_chip is-active">All questions</a>' + ''.join(f'<a href="#faq3-cat-{i}" class="faq3_chip">{c}</a>' for i, c in enumerate(cats))
    groups = ''.join(f'''
          <div class="faq3_group" id="faq3-cat-{i}">
            <h2 class="heading-style-h5">{c}</h2>
            <p class="text-size-small text-style-muted">Short category description.</p>
            <div class="faq1_list">{faq_items('faq1', 3)}</div>
          </div>''' for i, c in enumerate(cats))
    return f'''
<section class="section_faq3 background-color-white" id="faq3-all">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <nav class="faq3_chips" aria-label="FAQ categories">{chips}</nav>
        <p class="faq3_count text-size-small text-style-muted">Showing 12 questions across 4 categories</p>
        <div class="faq3_groups">{groups}
        </div>
      </div>
    </div>
  </div>
</section>'''


def contact2():
    form = '''<form action="#" method="post"><div class="form_field-grid">
<div class="form_field"><label class="form_label" for="c2-name">Full name *</label><input class="form_input" id="c2-name" name="name" type="text" autocomplete="name" required></div>
<div class="form_field"><label class="form_label" for="c2-company">Company *</label><input class="form_input" id="c2-company" name="company" type="text" autocomplete="organization" required></div>
<div class="form_field"><label class="form_label" for="c2-email">Work email *</label><input class="form_input" id="c2-email" name="email" type="email" autocomplete="email" required></div>
<div class="form_field"><label class="form_label" for="c2-phone">Phone</label><input class="form_input" id="c2-phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="form_field is-full"><label class="form_label" for="c2-volume">Monthly volume *</label><select class="form_input" id="c2-volume" name="volume" required><option value="">Select volume…</option><option>Range one</option><option>Range two</option><option>Range three</option><option>Range four</option></select></div>
<div class="form_field is-full"><button class="form_button is-full" type="submit">Request a demo</button><p class="form_note">Short privacy note goes here.</p></div>
</div></form>'''
    return f'''
<section class="section_contact2 background-color-gray">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="contact1_component">
          <div>
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Get a demo</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Demo request heading</h2></div>
            <div class="margin-bottom margin-large"><p class="text-size-medium text-style-muted">Short description of what the demo covers.</p></div>
            <ul class="check-list">{g.check_items(4)}</ul>
          </div>
          <div class="contact1_card">
            <div class="margin-bottom margin-xsmall"><h3 class="heading-style-h5">Request a demo</h3></div>
            <div class="margin-bottom margin-medium"><p class="text-style-muted">Short line about response time.</p></div>
            <div class="contact2_form" data-wf-embed>{form}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def contact3():
    info = ''.join(f'''
          <div class="contact3_info">
            <span class="contact3_icon">{icon(ic, 'icon-embed-xsmall')}</span>
            <h3 class="heading-style-h6">{label}</h3>
            <p class="text-style-muted">{value}</p>
          </div>''' for ic, label, value in (('phone', 'Phone', 'Phone number'), ('mail', 'Email', 'Email address'), ('pin', 'Location', 'Street address, City, State ZIP'), ('clock', 'Hours', 'Support hours')))
    links = ''.join(f'''
          <a href="#" class="contact3_link">
            <span class="contact3_icon">{icon(ic, 'icon-embed-xsmall')}</span>
            <span><span class="contact3_link-title">Next step title</span><span class="contact3_link-text">Short supporting line</span></span>
            {icon('arrow')}
          </a>''' for ic in ('doc', 'external', 'phone'))
    return f'''
<section class="section_contact3 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge">
          <div class="margin-bottom margin-small"><p class="text-style-tagline">Other ways to reach us</p></div>
          <h2 class="heading-style-h2">Contact details heading</h2>
        </div>
        <div class="contact3_grid">{info}
        </div>
        <div class="margin-top margin-xxlarge"><h3 class="heading-style-h5">Common next steps</h3></div>
        <div class="margin-top margin-medium"><div class="contact3_links">{links}
        </div></div>
      </div>
    </div>
  </div>
</section>'''


def cta1():
    return f'''
<section class="section_cta1 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-medium">
        <div class="cta1_component">
          {ph('cta1_image', 'meeting-conversation')}
          <div class="cta1_content">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Ready when you are</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Call to action headline</h2></div>
            <div class="margin-bottom margin-large"><p class="text-size-medium text-style-muted">Short supporting line that tells the visitor what happens next.</p></div>
            <div class="button-group"><a href="#" class="button">Primary action</a><a href="#" class="button is-secondary">Secondary action</a></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def blog2():
    cards = ''.join(f'''
          <a href="#" class="blog2_card">
            <p class="blog2_source">Source name · Mon 2026</p>
            <h3 class="heading-style-h5">Evidence headline {WORDS[i]}</h3>
            <p class="text-style-muted">One-sentence summary of the external report and why it matters.</p>
            <span class="blog2_link">Read the source{icon('external', 'icon-1x1-xsmall')}</span>
          </a>''' for i in range(3))
    return f'''
<section class="section_blog2 background-color-gray">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xxlarge">
          <div class="max-width-large">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Why it matters now</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Evidence cards heading</h2></div>
            <p class="text-size-medium text-style-muted">Short introduction to the external evidence.</p>
          </div>
        </div>
        <div class="blog2_list">{cards}
        </div>
      </div>
    </div>
  </div>
</section>'''


def blog3():
    return f'''
<section class="section_blog3 background-color-white">
  <div class="padding-global">
    <div class="container-small">
      <div class="padding-section-large">
        <a href="#" class="button is-link">Back to blog</a>
        <div class="blog3_header">
          <div class="blog3_tags"><span class="blog1_tag">Category</span><span class="blog1_tag">Topic</span></div>
          <h1 class="heading-style-h2">Article title goes here</h1>
          <p class="text-size-large text-style-muted">Article subtitle that summarises the main point in one sentence.</p>
          <p class="blog3_byline text-size-small">Author Name · Jan 1, 2026 · 6 min read</p>
        </div>
        {ph('blog3_image', 'workspace-flatlay')}
        <div class="blog3_body" data-wf-embed>
          <blockquote>Pull quote that highlights a key idea from the article.</blockquote>
          <p>Opening paragraph. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Suspendisse varius enim in eros elementum tristique.</p>
          <h2>Section heading</h2>
          <p>Body paragraph. Duis cursus, mi quis viverra ornare, eros dolor interdum nulla, ut commodo diam libero vitae erat.</p>
          <h3>Subsection heading</h3>
          <ul><li>List item one</li><li>List item two</li><li>List item three</li></ul>
          <h2>About the author</h2>
          <p>Short author bio placeholder.</p>
          <p class="blog3_disclaimer">Disclaimer placeholder text.</p>
        </div>
      </div>
    </div>
  </div>
</section>'''


def signup3():
    form = '''<form action="#" method="post"><div class="form_field-grid">
<div class="form_field"><label class="form_label" for="s3-first">First name</label><input class="form_input" id="s3-first" name="first" type="text" autocomplete="given-name" required></div>
<div class="form_field"><label class="form_label" for="s3-last">Last name</label><input class="form_input" id="s3-last" name="last" type="text" autocomplete="family-name" required></div>
<div class="form_field is-full"><label class="form_label" for="s3-email">Work email</label><input class="form_input" id="s3-email" name="email" type="email" autocomplete="email" required></div>
<div class="form_field is-full"><button class="form_button is-full" type="submit">Get the download</button><p class="form_note">Short consent note goes here.</p></div>
</div></form>'''
    return f'''
<section class="section_signup3 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="signup3_component">
          <div>
            {ph('signup3_image', 'feature-laptop')}
            <div class="margin-top margin-large"><h2 class="heading-style-h4">What this resource covers</h2></div>
            <ul class="check-list margin-top margin-small">{g.check_items(3, 'Key takeaway from the resource')}</ul>
          </div>
          <div class="contact1_card">
            <div class="margin-bottom margin-medium"><h3 class="heading-style-h5">Enter your details to access the resource</h3></div>
            <div class="signup3_form" data-wf-embed>{form}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''


def table1():
    rows = [('Region one', 'Area A', '$1.00'), ('Region one', 'Area B', '$2.50'), ('Region two', 'Area C', '$4.00'), ('Region two', 'Area D', '$0.50'), ('Region three', 'Area E', '$7.25'), ('Region three', 'Area F', '$3.00')]
    body = ''.join(f'<tr data-region="{r}" data-fee="{f[1:]}"><td data-label="Region">{r}</td><td data-label="Area">{a}</td><td data-label="Fee">{f}</td></tr>' for r, a, f in rows)
    opts = ''.join(f'<option>{r}</option>' for r in ('Region one', 'Region two', 'Region three'))
    html = f'''<div class="table_controls"><label class="form_label" for="t1-filter">Filter</label><select class="form_input" id="t1-filter" data-table-filter><option value="">All regions</option>{opts}</select><label class="form_label" for="t1-sort">Sort</label><select class="form_input" id="t1-sort" data-table-sort><option value="name-asc">Name (A–Z)</option><option value="name-desc">Name (Z–A)</option><option value="fee-asc">Fee (low to high)</option><option value="fee-desc">Fee (high to low)</option></select></div>
<p class="table_count" aria-live="polite" data-table-count>Showing 6 results</p>
<div class="table_scroll"><table class="table_data is-stacked"><caption class="hide">Fee table</caption><thead><tr><th scope="col">Region</th><th scope="col">Area</th><th scope="col">Fee</th></tr></thead><tbody data-table-body>{body}</tbody></table></div>
<script>(function(){{var root=document.currentScript.parentNode,f=root.querySelector('[data-table-filter]'),s=root.querySelector('[data-table-sort]'),b=root.querySelector('[data-table-body]'),c=root.querySelector('[data-table-count]'),rows=[].slice.call(b.rows);function run(){{var v=f.value,k=s.value,list=rows.filter(function(r){{return !v||r.dataset.region===v}});list.sort(function(a,z){{if(k.indexOf('fee')===0){{var d=parseFloat(a.dataset.fee)-parseFloat(z.dataset.fee);return k==='fee-asc'?d:-d}}var x=a.cells[1].textContent.localeCompare(z.cells[1].textContent);return k==='name-asc'?x:-x}});rows.forEach(function(r){{r.hidden=list.indexOf(r)<0}});list.forEach(function(r){{b.appendChild(r)}});c.textContent='Showing '+list.length+' result'+(list.length===1?'':'s')}}f.addEventListener('change',run);s.addEventListener('change',run)}})();</script>'''
    return f'''
<section class="section_table1 background-color-white">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="margin-bottom margin-large">
          <h2 class="heading-style-h3">Reference table heading</h2>
          <div class="margin-top margin-xsmall"><p class="text-style-muted">Short explanation of the data and how often it changes.</p></div>
        </div>
        <div class="table1_component" data-wf-embed>{html}</div>
      </div>
    </div>
  </div>
</section>'''


def compare1():
    rows = ''.join(f'''
          <div class="compare1_row">
            <div class="compare1_cell"><h3 class="heading-style-h6">Their approach {WORDS[i]}</h3><p class="text-size-small text-style-muted">How the typical alternative handles this.</p></div>
            <div class="compare1_cell is-ours"><h3 class="heading-style-h6">Our approach {WORDS[i]}</h3><p class="text-size-small text-style-muted">How this offer handles it differently.</p></div>
          </div>''' for i in range(4))
    return f'''
<section class="section_compare1 background-color-gray">
  <div class="padding-global">
    <div class="container-medium">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge text-align-center">
          <div class="margin-bottom margin-small"><p class="text-style-tagline">The buyer test</p></div>
          <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Comparison headline</h2></div>
          <p class="text-size-medium text-style-muted">The one question buyers should ask before choosing.</p>
        </div>
        <div class="compare1_component">
          <div class="compare1_row is-head"><p class="compare1_label">Typical alternative</p><p class="compare1_label is-ours">Our offer</p></div>{rows}
        </div>
      </div>
    </div>
  </div>
</section>'''


def directory1():
    tiles = ''.join(f'<a href="#" class="directory1_tile" aria-label="Location {i}">L{i}</a>' for i in range(1, 25))
    groups = ''.join(f'''
          <div class="directory1_group" data-dir-group>
            <h3 class="directory1_letter">{letter}</h3>
            <ul class="directory1_links">{''.join(f'<li data-dir-item><a href="#" class="directory1_link"><span class="directory1_abbr">{letter}{j}</span>{letter}-location {WORDS[j]}</a></li>' for j in range(3))}</ul>
          </div>''' for letter in 'ABCDE')
    script = '''<label class="form_label" for="d1-search">Search locations</label><input class="form_input" id="d1-search" type="search" placeholder="Type a location name" data-dir-search autocomplete="off"><p class="directory1_count" aria-live="polite" data-dir-count>15 locations</p>
<script>(function(){var root=document.currentScript.closest('.section_directory1');var i=root.querySelector('[data-dir-search]'),c=root.querySelector('[data-dir-count]');i.addEventListener('input',function(){var q=i.value.trim().toLowerCase(),n=0;root.querySelectorAll('[data-dir-item]').forEach(function(li){var m=li.textContent.toLowerCase().indexOf(q)>-1;li.hidden=!m;if(m)n++});root.querySelectorAll('[data-dir-group]').forEach(function(gp){gp.hidden=!gp.querySelector('[data-dir-item]:not([hidden])')});c.textContent=n+' location'+(n===1?'':'s')})})();</script>'''
    return f'''
<section class="section_directory1 background-color-white">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <div class="margin-bottom margin-xlarge">
          <div class="max-width-large">
            <div class="margin-bottom margin-small"><p class="text-style-tagline">Location library</p></div>
            <div class="margin-bottom margin-small"><h2 class="heading-style-h2">Directory headline</h2></div>
            <p class="text-size-medium text-style-muted">Pick a location on the map or search the full list below.</p>
          </div>
        </div>
        <nav class="directory1_map" aria-label="Location map">{tiles}</nav>
        <div class="margin-top margin-xxlarge"><div class="directory1_search" data-wf-embed>{script}</div></div>
        <div class="directory1_groups">{groups}
        </div>
      </div>
    </div>
  </div>
</section>'''


BLOCKS = [header3, header4, process3, feature5, feature6, feature7, feature8, stats2, testimonial2, logo2,
          pricing2, pricing3, pricing4, pricing5, faq1, faq2, faq3, contact2, contact3, cta1, blog2, blog3,
          signup3, table1, compare1, directory1]
