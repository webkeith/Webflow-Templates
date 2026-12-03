"""Assigns the library's shared placeholder images to every image slot in a template.

Rules, in order:
1. Brand marks and the 3D fallback keep their own image (KEEP).
2. Full-bleed background images use dark-background when an overlay sits on top, light-background otherwise.
3. Blog blocks cycle through blog-1 to blog-6, continuing across a template's blog blocks.
4. Avatars use the image with people in it.
5. Everything else cycles through featured-image-1 to featured-image-3.
Alt text that described the old photo is replaced with the new image's alt; empty (decorative) alts stay empty.
"""
import re

KEEP = {'logo-dark', 'logo-light', 'tumbler-placeholder'}
BLOG = [f'blog-{i}' for i in range(1, 7)]
FEATURED = [f'featured-image-{i}' for i in range(1, 4)]
AVATAR = 'featured-image-3'
BACKGROUND = re.compile(r'(_bg|background)')
PORTRAIT = re.compile(r'(avatar|portrait|headshot)')


def assign_images(soup, meta, registry):
    b = 0
    for n, block in enumerate(meta.get('blocks', [])):
        el = soup.select_one(block['selector'])
        if el is None:
            continue
        i = 0
        for img in el.find_all('img'):
            src = img.get('src', '')
            if not src.startswith('lib-image:'):
                continue
            key = src[len('lib-image:'):]
            cls = ' '.join(img.get('class', []))
            if key in KEEP or 'lightbox' in cls:
                continue
            if BACKGROUND.search(cls):
                overlay = any('overlay' in ' '.join(s.get('class', [])) for s in img.parent.find_all(True, recursive=False))
                new = 'dark-background' if overlay else 'light-background'
            elif block.get('category') == 'Blog':
                new = BLOG[b % len(BLOG)]
                b += 1
            elif PORTRAIT.search(cls):
                new = AVATAR
            else:
                new = FEATURED[(n + i) % len(FEATURED)]
                i += 1
            img['src'] = 'lib-image:' + new
            if img.get('alt'):
                img['alt'] = registry.get(new, {}).get('alt', img['alt'])
