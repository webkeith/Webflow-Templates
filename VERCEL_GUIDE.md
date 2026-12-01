# Publish the block library on Vercel

The library is a static site: `python build.py` writes everything to `dist/`. Vercel can either **build it for you on every git push** (Option A, recommended) or **host a folder you built locally** (Option B, fastest one-off).

## Before you start
- A Vercel account (vercel.com → sign up with GitHub).
- The repository pushed to GitHub (see `GIT_GUIDE.md`).
- Your photos in `images/` (they're committed, so they deploy with the site).

## Option A — Git integration (auto-deploy on push)

1. In Vercel: **Add New… → Project → Import** your `block-library` repository.
2. **Framework preset:** "Other". Leave the root directory as `./`.
3. Build settings come from `vercel.json` in the repo, so leave the overrides off:
   - Install: `python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt`
   - Build: `.venv/bin/python templates/clearance/generate.py && .venv/bin/python templates/altitude/generate.py && .venv/bin/python build.py`

   Vercel's Python is managed by `uv`, so pip may not install into it (PEP 668 "externally-managed-environment"). The build therefore uses its own virtual environment in `.venv/`, which is git-ignored.
   - Output directory: `dist`
4. Click **Deploy**. You get a `*.vercel.app` URL in about a minute.
5. From now on:
   - every push to `main` → production deploy
   - every other branch or PR → its own preview URL (handy for reviewing a new template before merging)

When you add a template with its own `generate.py`, add it to `buildCommand` in `vercel.json`. Templates whose `index.html` is hand-written need nothing.

**If the install step fails**, check the build log first:
- **`externally-managed-environment`:** your `vercel.json` predates the virtual-environment setup above. Use the install and build commands from step 3.
- **`No module named venv`:** set the install command to `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt` (`uv` ships in the build image).
- **Anything else:** deploy with Option B meanwhile.

## Option B — Deploy a locally built folder (CLI)

```bash
npm i -g vercel            # once
vercel login               # once
python build.py            # builds dist/
vercel deploy dist         # preview URL
vercel deploy dist --prod  # production URL
```

The first run asks you to link or create a project; accept the defaults. Nothing needs to be committed for this route, and `vercel.json` is ignored because you're uploading the finished folder.

## Custom domain
Project → **Settings → Domains** → add `blocks.yourdomain.com`, then create the DNS record Vercel shows (usually a CNAME to `cname.vercel-dns.com`). HTTPS is automatic.

## Keep it private (recommended for client templates)
A Vercel deployment is public to anyone with the URL.

- **Preview deployments:** protected by Vercel Authentication on the default settings (Project → Settings → Deployment Protection).
- **Production:** to restrict it as well, turn on protection for production. Plan requirements apply; check the current options on that settings page.
- **Indexing:** the dashboard has no reason to be indexed, so add a `noindex` if you keep it public. Ask and I'll add a header to `vercel.json`.

## Using hosted images in the library
Once deployed, every photo has a stable public URL, for example
`https://<project>.vercel.app/images/medical-crew.jpg`.

- **Quick option:** paste these into the dashboard's **Images** panel, so copied blocks reference them directly.
- **Production sites:** upload the photos to the Webflow project's Assets instead and paste those URLs. The site then doesn't depend on your library deployment.

## Update workflow
```bash
# edit templates, then
python build.py && open dist/index.html     # check locally
git add -A && git commit -m "…" && git push # Option A deploys automatically
# or: vercel deploy dist --prod             # Option B
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| 404 on the root URL | Output directory must be `dist` (set in `vercel.json`). |
| Old version still showing | Check you're on the production URL, not an older preview; hard-refresh. |
| Copy button says "nothing copied" on the live site | Clipboard access needs HTTPS (Vercel provides it). Also check the browser allows clipboard writes for the site. |
| `externally-managed-environment` during install | Use the `.venv` install/build commands in `vercel.json` (see step 3). |
| Photos missing | The `.jpg` files must be committed in `images/`, or Option B must be run from a folder that has them. |
