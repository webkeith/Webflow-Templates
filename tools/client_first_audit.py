"""Client-First audit for a template.

Usage: python tools/client_first_audit.py templates/<slug>/index.html templates/<slug>/style.css
Checks section structure, class naming, custom + utility stacking and that utilities exist in the CSS.
"""
import sys, re
from bs4 import BeautifulSoup
html = open(sys.argv[1]).read()
soup = BeautifulSoup(html, 'lxml')
main = soup.select_one('.page-wrapper')
issues = []
NAME = re.compile(r'^(is-[a-z0-9-]+|[a-z0-9]+(-[a-z0-9]+)*(_[a-z0-9]+(-[a-z0-9]+)*)?)$')
for el in main.find_all(class_=True):
    if el.find_parent(['svg']) or el.name == 'svg': continue
    cls = el.get('class', [])
    for c in cls:
        if not NAME.match(c): issues.append(('naming', c))
    custom = [c for c in cls if '_' in c]
    util = [c for c in cls if '_' not in c and not c.startswith('is-')]
    if custom and util: issues.append(('custom+utility stacked', ' '.join(cls)))
    if len(cls) > 1 and cls[0].startswith('is-'): issues.append(('combo before base', ' '.join(cls)))
for sec in main.find_all('section'):
    name = next((c for c in sec.get('class', []) if c.startswith('section_')), None)
    if not name: issues.append(('section without section_ class', str(sec.get('class')))); continue
    chain = []
    el = sec
    for want in ('padding-global', 'container-', 'padding-section-'):
        kids = [k for k in el.find_all(recursive=False) if k.get('class')]
        nxt = next((k for k in kids if any(c.startswith(want) for c in k['class'])), None)
        if not nxt: issues.append(('structure', f'{name}: missing {want}* (found {[k["class"] for k in kids][:3]})')); break
        el = nxt
    else:
        kids = [k for k in el.find_all(recursive=False) if k.get('class')]
        if not any(c.endswith('_component') or '_' in c for k in kids for c in k['class']): issues.append(('structure', f'{name}: no component inside padding-section'))
for tag in ('header', 'footer'):
    for el in main.find_all(tag, recursive=True):
        c = el.get('class', [])
        if not any(x.endswith('_component') for x in c): issues.append((tag, f'{c} is not a *_component'))
css = open(sys.argv[2]).read()
used = {c for el in main.find_all(class_=True) for c in el['class'] if '_' not in c}
missing = sorted(c for c in used if not re.search(r'\.' + re.escape(c) + r'(?![\w-])', css))
CF = re.compile(r'^(page-wrapper|main-wrapper|global-styles|padding-(global|section-(small|medium|large)|[a-z0-9-]+)|margin-[a-z0-9-]+|container-(small|medium|large)|heading-style-h[1-6]|text-(size|weight|style|align|color)-[a-z0-9-]+|button|button-group|max-width-[a-z0-9-]+|align-(center|left|right)|background-color-[a-z0-9-]+|hide(-[a-z-]+)?|icon-(embed|1x1)-[a-z]+|spacer-[a-z0-9-]+|layer|overflow-[a-z]+|pointer-events-[a-z]+|z-index-[0-9]+|form_[a-z-]+)$')
for c in sorted(used):
    if not CF.match(c) and not c.startswith('is-'): issues.append(('not a Client-First utility (needs folder_ prefix)', c))
for m in missing:
    if m not in ('main-wrapper', 'page-wrapper'): issues.append(('utility without CSS', m))
from collections import Counter
for k, n in Counter(i[0] for i in issues).items(): print(f'{k}: {n}')
seen = set()
for k, v in issues:
    if (k, v) in seen: continue
    seen.add((k, v)); print(' -', k, '|', v)
print('TOTAL', len(issues))
