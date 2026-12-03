# Block library: Client-First sections for Webflow

**✓ Client-First supported.** Every block follows [Finsweet Client-First](https://finsweet.com/client-first) naming and structure (`section_[name]` > `padding-global` > `container` > `padding-section` > `[name]_component`, utility classes, combo classes for variants), so pasted sections fit straight into a Client-First project.

A copy-paste section library for Webflow: browse blocks by category or template, preview them at desktop, tablet and mobile widths, and paste them into the Webflow Designer.

**Templates in this version**

| Template | Blocks | Source |
|---|---|---|
| Clearance (`clearance`), SaaS / B2B services | Global + 47 | Section patterns from 3rddegreescreening.com (homepage and Small Business page), rebuilt as a neutral wireframe with placeholder copy and library images. See `templates/clearance/ANALYSIS.md`. |
| Altitude (`altitude`), medical & emergency services | Global + 24 | Section patterns from angelmedflight.com, rebuilt with original colours, placeholder copy and library images. See `templates/altitude/ANALYSIS.md`. |
| Linehaul (`linehaul`), logistics & freight | Global + 11 | Section patterns from three chartertransport.com pages (home, coast-to-coast, service areas), rebuilt with original colours and placeholder copy. See `templates/linehaul/ANALYSIS.md`. |
| Keystone (`keystone`), mortgage & lending | Global + 12 | Section patterns from two ascendlending.net pages (home, loan-officer directory), rebuilt with original colours and placeholder copy. Uses Linehaul's consent1. See `templates/keystone/ANALYSIS.md`. |
| Tradewind (`tradewind`), freight forwarding | Global + 7 | New patterns only from two seaairglobal.com pages: video hero, text intro, value marquee, service cards, quote slider, offering cards, terms tabs. Pair with library navbar/footer/stats/blog/FAQ blocks. See `templates/tradewind/ANALYSIS.md`. |
| Meridian (`meridian`), chambers, associations & events | Global + 7 | New patterns only from three sacaa.cc pages: utility-bar navbar, hero with numbered pills, regions, engage bento, events hero, event cards, footer with link cards. Pair with library feature, CTA, form and FAQ blocks. See `templates/meridian/ANALYSIS.md`. |
| Vessel (`vessel`), product landing page | Global + 5 | Scroll-driven Three.js product hero (tumbler travels from hero to detail section, colour swatches), stat cards, buy band, shop navbar and footer. See `templates/vessel/NOTES.md`. |
| Cantina (`cantina`), food, catering & events | Global + 7 | New patterns only from six vatostacosforever.com pages: phone and social navbar with locations dropdown, hero between two tilted photos, intro with round photo strip, photo slider, catering menu price list, photo mosaic with lightbox, dated blog index. Pair with library logo, review, service and footer blocks. See `templates/cantina/ANALYSIS.md`. |
| Dusk (`dusk`), editorial nonprofit / community | Global + 11 | Cinematic hero, sticky-header path list, link pills, topic cards, statement, spotlight, interlude, blog and CTA. Placeholder copy and library images. |
| Lantern (`lantern`), warm community homepage | Global + 11 | Split hero, photo path cards, link pills, spotlight, square topic cards, interlude, statement, blog and CTA. Placeholder copy and library images. |

Categories: Navbar, Hero Header, How It Works, Feature, Stats, Layout, Signup Form, Logo List, Testimonial, Pricing, FAQ, Blog, Contact, Events, CTA, Utility, Footer.

## Client-First check

Run `python tools/client_first_audit.py templates/<slug>/index.html templates/<slug>/style.css` to check a template's section structure, class naming, utility stacking and utility CSS.

## Full pages and blocks

The sidebar's **Library** group has two ways in:

- **Full pages**: one card per template. **Copy full page** puts every section of that template on the clipboard in page order as one paste. Paste the template's Global styles first (**Copy Global styles** on the same card). The Interactive / Static switch applies to the whole page. **Edit in Page view** loads the sections into the Page view so you can reorder, remove or mix them before copying. Templates labelled "Section set" contain only new section patterns and have no navbar or footer of their own.
- **All blocks**: every section on its own, filtered by category or template, as before.

A full page is made of the same blocks, so there is nothing extra to maintain: add a block to a template's `meta.json` and it appears in both places.

## Images

Every image slot uses one of the shared placeholders in `images/`, assigned by `engine/images.py` when a template loads:

| Slot | Image |
|---|---|
| Blog blocks | `blog-1.png` to `blog-6.png`, in turn |
| Full-bleed background under an overlay | `dark-background.png` |
| Other full-bleed backgrounds | `light-background.png` |
| Avatars | `featured-image-3.png` |
| Every other photo | `featured-image-1.png` to `featured-image-3.png`, in turn |
| Logos, 3D fallback | unchanged (`logo-dark`, `logo-light`, `tumbler-placeholder`) |

To change the rules, edit `engine/images.py`. To swap a picture, replace the file in `images/` and keep its name. Upload the files to Webflow Assets and paste each URL in the **Images** view so copied blocks point at your hosted copies.

## Interactions: Interactive or Static

Every block card has an **Interactions** switch next to the preview width buttons.

| | Interactive (default) | Static |
|---|---|---|
| Webflow interactions (hover, click, scroll) | Included | Removed |
| Scripts (navbar, tabs, sliders, lightbox, filters, accordion and marquee helpers) | Included | Removed |
| CSS animation, transitions, hover motion | As designed | Off |
| Interactive-only controls (arrows, tab lists, menu button, pause button, +/− icons) | Shown | Removed |
| Link and button hover colours, focus rings, forms | Kept | Kept |

- The switch changes the preview and everything you copy or download from that card. It is remembered per block in this browser.
- Both versions use the same classes, so you can change your mind in Webflow by pasting the other version.
- A static block carries one small style embed scoped to `[data-interactions="off"]`. Delete the embed and the attribute to hand control back to your own styles.
- Static navbars show top-level links only (no dropdown panels, no mobile drawer). Static tabs and sliders show all panels in a column or a scrollable row. Static FAQs show every answer.
- To tune a block's static version, add `"static": {"remove": ["class"], "css": ["& .class { ... }"]}` to its entry in `meta.json` (`&` is the block root).
- To add behaviour to a block, add `"behaviors": [{"type": "marquee", "host": ".x_marquee", "track": ".x_track"}]`. Accordion behaviour is added automatically to any block with a `click` interaction.

## Page view: copy, paste and combine blocks

1. In the library, click a block to select it, then press Ctrl/Cmd + C (or use **Copy to Webflow** or **Add to page**).
2. Open **Page** in the sidebar and press Ctrl/Cmd + V (or **Paste block**). The block is inserted after the selected instance, or at the end.
3. Reorder with **Move up / Move down**, or **Duplicate**, **Copy** and **Remove** instances. Each instance shows what was pasted and anything that was skipped.
4. **Copy page to Webflow** puts all instances on the clipboard as one paste. **Download page** and **Import JSON** move a page between browsers.

Each instance has its own **Interactive / Static** switch, kept through duplicate, copy/paste, reload and download/import. Every paste gets new element ids and new interaction ids, so the same block can be used several times on one page. Classes keep their names, breakpoint styles and combo links. When two blocks define the same class name differently (blocks from different templates), the first definition is kept and the clash is listed. Pasting a block copied from the Webflow Designer is accepted but has no preview, and its behaviour in Webflow has not been verified.

## Version control

To host it, see **[VERCEL_GUIDE.md](VERCEL_GUIDE.md)**. See **[GIT_GUIDE.md](GIT_GUIDE.md)** for the first commit, pushing to GitHub, the daily workflow, branches, releases, and optional hosting on GitHub Pages. Changes are listed in **[CHANGELOG.md](CHANGELOG.md)**.

## Run

```bash
unzip block-library.zip && cd block-library
npx serve dist
```

Open http://localhost:3000 in **Chrome or Edge**, or double-click `dist/index.html`. Copying is blocked inside preview panes, and in Safari and Firefox.

## Images

The library has one shared image system, `images.json` plus the `images/` folder:

- **`placeholder`** is a neutral image (PNG, WebP and SVG) that works at any aspect ratio. Every image slot falls back to it.
- **Eight photo slots:** `hero-team`, `feature-laptop`, `meeting-conversation`, `portrait-support`, `mobile-hand`, `landscape-dusk`, `architecture`, `workspace-flatlay`. Each has an intended use, an aspect ratio, alt text and a photorealistic generation prompt. The clearance blocks already point at these keys: the header uses `hero-team`, blog cards use `workspace-flatlay` / `architecture` / `landscape-dusk`, and so on. Until a photo exists, its slot shows the placeholder.

**The eight photos are generated** in the Figma file [Block library images](https://www.figma.com/design/pwSvLlltqsaba96s3F3T8v/Block-library-images). Each frame is named after its slot and already has a JPG export setting.

**To add them to the library:**
1. In Figma, select all eight frames (Cmd/Ctrl + A on the page). In the right panel, click **Export 8 layers**. The files come out as `hero-team.jpg`, `feature-laptop.jpg` and so on.
2. Put the exported files in `images/` and run `python3 build.py`. The library swaps the placeholder for each photo automatically.

**To add more photos later:** save them into `images/` using the file names in `images.json`, then run `python3 build.py`.

**To use them in Webflow:**
1. Upload the files from `dist/images` to your Webflow Assets.
2. Open **Images** in the library sidebar and paste each asset's URL into its slot. The URLs are saved in your browser.
3. Every block you copy afterwards uses your hosted images. If a slot has no URL, it uses the placeholder's URL. If that's empty too, the block points at the local file, and the library warns you when you copy it.

Dusk and Lantern use library images too, plus the `logo-dark` / `logo-light` placeholder wordmarks.

## Pasting

1. **Add the fonts.** In Site Settings → Fonts, add the template's fonts: Inter for clearance; Manrope for altitude; Archivo for linehaul; Plus Jakarta Sans for keystone; Outfit for tradewind; Figtree for meridian; Bricolage Grotesque for vessel; Rubik for cantina; Fraunces and Work Sans for csw-redesign.
2. **Paste Global styles first.** Select Body and paste the template's **Global styles** block, once per project.
3. **Paste the navbar.** Select `global-styles`, then paste.
4. **Paste sections.** Select `main-wrapper` and paste the first section, then select each section and paste the next one after it.
5. **Paste the footer.** Select `main-wrapper`, then paste.

## The paste format is still unverified

The earliest blocks didn't paste for you, and I haven't seen the result of the Paste checks yet. These blocks use the same format, with the fixes from last round. Before using the library for real work:

1. Click **Copy to Webflow** on any block, then paste into the **Paste checks** box (in the sidebar under Help). It should report "OK, Webflow data found".
2. If it does, paste T1–T9 into an empty Webflow page and tell me which ones appear. Each test isolates one element type. The answer tells me exactly which part of the format to fix, and the fix lands in `engine/webflow.py` for every block at once.

## Template conventions

- **One Client-First system per template.** Utility classes (`button`, `heading-style-h2`, `padding-section-large` …) differ between templates. Don't mix two templates in one Webflow project: whichever pastes first owns the shared class names, and Webflow may create `button 2` copies. The next step toward a full library is one shared core with per-project themes (see "Roadmap").
- **Numbered component names** (`header1_`, `pricing1_`, …) keep blocks independent, so a future `pricing2` won't collide with `pricing1`.
- **Images in clearance** are real Image elements bound to the shared registry, so you can swap the file in Webflow and keep the component class. For a Background Video in `header1`, replace `header1_background-media` and keep the overlay.
- **Forms in clearance** (`signup1`, `contact1`) are HTML embeds, which preview and publish exactly as designed but don't send submissions to Webflow. To capture submissions, add a native Form Block, give its elements the same classes (`form_input`, `form_label`, `form_field-grid`, `form_button`), and delete the embed. The form styles live in the global embed, so they keep working on native form elements.
- **Navbars** use Div/Link blocks plus a small script embed for the dropdowns (keyboard, `aria-expanded`, Escape). It runs in preview and on the published site, not on the Designer canvas.
- **Classic interactions** follow the structure Webflow publishes (ids `e-N`/`a-N`, full class chains in targets, every trigger and target inside the copied block). See "Interactions" below.
- **Logo marquee** (`logo1`) is pure CSS in the global embed. It pauses on hover and stops under reduced motion.

## Combo classes

Every class after the first is pasted as a combo (`comb: "&"`) nested under the class before it, matching Webflow's model of one base class plus combos. Each combo carries:
- the compound rules it has with any earlier class (`.a.c` and `.b.c` both apply to `class="a b c"`)
- its standalone rules, but only where they won the original CSS cascade, so the element looks the same as the source

Paste check **T12** covers two- and three-class chains and a stacked utility.

## Interactions

| Trigger | Status |
|---|---|
| Hover (mouse over / out) | Generated; verified on Webflow's IX2 runtime |
| Click (first / second click) | Generated; verified on Webflow's IX2 runtime |
| Scroll into view (with initial state) | Generated; verified on Webflow's IX2 runtime |
| Page load, page scroll | Not supported: Webflow doesn't add page triggers on paste (Webflow help, "Copy and paste between sites"). Use a CSS animation in the global embed instead. |
| While scrolling, mouse move | Not generated until a calibrated Designer sample confirms the format |

Declare interactions per block in `meta.json` under `ix`:

```json
{"type": "hover", "trigger": "card", "in": [{"type": "scale", "target": "card_image", "value": 1.04, "duration": 400, "easing": "ease"}], "out": [...]}
{"type": "click", "trigger": "faq_question", "initial": [...], "first": [...], "second": [...]}
{"type": "scroll-into-view", "trigger": "section_x", "initial": [...], "animate": [...], "offset": 10}
```

- **Step types:** `opacity`, `move` (`x`/`y`, `unit`), `scale`, `rotate`, `size` (`value` 0 or `"auto"`).
- **Step options:** `duration`, `delay` and `easing`.
- **Validation:** the build fails if any trigger or target doesn't resolve inside the block.

Never rely on CSS to hide content that only an interaction reveals. Start states are set by the interaction, so if it's missing the content stays visible. CSS hover effects on interaction targets are kept behind `html:not(.w-mod-ix)` as a fallback.

**In Webflow:**
- Switch the Interactions panel to **Classic** to see pasted interactions.
- Run **Paste checks → step 3 (calibrate)** once by copying a real element with a Classic hover interaction. The library adapts how it references elements to match, and you can download the sample to send back.

## Dashboard UI

The library page is built from `ui/template.html`, `ui/dashboard.css` and `ui/dashboard.js`, which `build.py` inlines into `dist/index.html`. Block rows, image rows and sidebar items are generated by small functions in `build.py` (`block_markup`, `image_row`, `side_item`). Change the look in the CSS and the behaviour in the JS, then rebuild.

## Adding a template

1. Create `templates/<slug>/` with `index.html`, `style.css`, `meta.json` and an optional `nav.js`.
2. In `meta.json`, list each block's `key`, CSS `selector`, `name`, `category`, `desc`, and optionally `"nav": true` or `"ix": [{"type": "hover-zoom", "trigger": "...", "image": "..."}]`.
3. Mark any element that should paste as raw HTML (forms, complex widgets) with a `data-wf-embed` attribute.
4. Add the slug to `TEMPLATE_ORDER` in `build.py`, then:

```bash
pip install -r requirements.txt
python3 build.py
```

The engine handles the CSS conversion automatically:
- Single-class and combo rules, `:hover`, and the 991/767/479 breakpoints become native Webflow styles.
- Shorthands are expanded and CSS variables are resolved.
- Everything else goes into the template's global embed: tag selectors, descendant selectors, pseudo-elements, `!important`, keyframes, JavaScript state classes, classes used only inside embeds, and reduced-motion / hover media queries.

## Roadmap

1. **Confirm the paste format** with the T1–T9 results.
2. **Shared core:** one Client-First utility set plus theme tokens, so blocks from any template can mix in one project.
3. **More variants per category** (header1–header10, …) generated from the same core.
4. **Page builder:** a sitemap and wireframe planner that assembles chosen blocks into a page and copies the whole page at once.
