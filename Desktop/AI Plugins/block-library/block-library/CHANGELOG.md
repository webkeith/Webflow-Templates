# Changelog

## v1.9.0 (2026-12-02)
- New template **Vessel** (`vessel`): product landing page with a scroll-driven Three.js hero (product1) where a placeholder tumbler rotates in 3D and travels from the hero into the detail section. Plus navbar6, feature19, cta5 and footer6. Placeholder image `tumbler-placeholder` for the Designer and fallbacks. Client-First structure audited (0 issues).
- `tools/client_first_audit.py`: checks a template's section structure, naming, utility stacking and utility CSS.

## v1.8.0 (2026-12-02)
- New template **Meridian** (`meridian`): 7 new blocks from three sacaa.cc pages (navbar5, header12, header13, layout18, feature18, event1, footer5). Scroll reveals, hover zoom and arrow nudges verified on the Webflow runtime. New **Events** category.
- Image registry: `business-networking`, `conference-stage` slots with prompts.

## v1.7.0 (2026-11-30)
- New template **Tradewind** (`tradewind`): 7 new blocks from seaairglobal.com home and ocean-services pages (header11, layout16, feature14, feature15, testimonial5, feature17, layout17). Footer and patterns already in the library were not rebuilt. Hover nudge, hover zoom and scroll reveal verified on the Webflow runtime; slider and terms-tabs scripts.
- Image registry: `container-ship`, `port-containers`, `air-cargo` slots with prompts.

## v1.6.0 (2026-11-30)
- The two client templates are now generic: `csw-redesign` → **Dusk** (`dusk`), `csw-client-first` → **Lantern** (`lantern`). All copy replaced with placeholders, all client images replaced with library images, client links pointed to `#`, and topic-specific classes and keys renamed (hope → topics, truth → cards, jesus → statement, lumen → spotlight, testimonies → interlude).
- Image registry: `logo-dark` and `logo-light` placeholder wordmarks (SVG, ready).

## v1.5.0 (2026-11-30)
- New template **Keystone** (`keystone`): 12 blocks from ascendlending.net home and loan-officer directory (navbar4, header9–10, layout14–15, feature12–13, testimonial4, cta4, blog6, team1, footer4). Hover zoom, scroll reveal, arrow nudge and text-roll button verified on the Webflow runtime; directory filter and carousel scripts.
- Image registry: `home-exterior`, `family-home` slots with prompts.
- `vercel.json` and the Pages workflow build the Keystone generator.
- Template names shortened to one word: Clearance, Altitude, Linehaul. Slug `saas-b2b` renamed to `clearance`, so copied JSON files are now `clearance-*.json`.

## v1.4.0 (2026-11-30)
- New template **Linehaul, Logistics & freight** (`linehaul`): 11 blocks from three chartertransport.com pages (navbar3, header7–8, feature11, layout10–13, faq5, consent1, footer3). +/− expand interactions, hover zoom and scroll reveal verified on the Webflow runtime. Accessible pager script and cookie-consent UI. New **Utility** category.
- Image registry: `truck-highway`, `warehouse-dock`, `freight-loading` slots with prompts.
- `vercel.json` builds the Linehaul generator.

## v1.3.0 (2026-11-30)
- New template **Altitude, Medical & emergency services** (`altitude`): 24 blocks from an angelmedflight.com structure audit (navbar2, header5–6, cta2–3, feature9–10, process4, layout4–9, stats3, testimonial3, faq4, logo3, contact4–6, blog4–5, footer2). Accordion, scroll reveals, hover nudge and hover zoom verified on the Webflow runtime. Accessible tabs and callback popup scripts.
- Image registry: four new slots (`medical-crew`, `aircraft-exterior`, `patient-care`, `city-skyline`) with generation prompts.
- Added `vercel.json` and `VERCEL_GUIDE.md`.

## v1.2.0 (2026-11-27)
- `saas-b2b` renamed **Clearance** (slug unchanged). Added 26 blocks from a full-site audit: header3–4, process3, feature5–8, stats2, testimonial2, logo2, pricing2–5, faq1–3, contact2–3, cta1, blog2–3, signup3, table1, compare1, directory1. New **FAQ** category. Accordion, scroll-reveal and hover-zoom interactions verified on the Webflow runtime.
- Engine: an icon span whose only text is inside its SVG now pastes as an icon embed.

## v1.1.0 (2026-11-27)
- Added six SaaS / B2B blocks from the Small Business page: `header2`, `feature4`, `stats1`, `process2` (with scroll reveal), `layout3`, `signup2`. Added a new **Stats** category.
- The default placeholder is now `placeholder.svg`; PNG and WebP copies are kept.
- Combo classes now paste as proper chains (base class, then each combo nested under the previous one), so every class shows in the Style Selector.
- Classic interactions use Webflow's id format (`e-N`, `a-N`) and full class chains, and are validated at build time.
- Paste checks: added T10 (click), T11 (scroll into view) and T12 (multi-class combos), plus an interaction calibration step.
- Redesigned the dashboard: calm botanical UI, separate views, true-width scaled previews.
- Added `GIT_GUIDE.md`, `.gitignore`, `requirements.txt` and a GitHub Pages workflow.

## v1.0.0
- Block library engine, three templates (saas-b2b, csw-redesign, csw-client-first), image registry with Figma-generated photos, Images panel.
