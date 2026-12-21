# tajudeenUGC — The AI UGC Kit by Tajudeen

A free "unlock" page: visitors paste the link to your X post, follow @Tajudeen, and the full AI UGC Kit opens (8 chapters, 33 steps, 13 copy-ready prompts, plus a PDF playbook).

Live at **https://taj-ugc-kit.pages.dev** (Cloudflare Pages, auto-deploys from `main`).

## Backup: GitHub Pages
1. Open this repo on GitHub → **Settings** → **Pages**.
2. Under **Build and deployment**, set Source to **Deploy from a branch**, Branch **main**, folder **/ (root)**, then **Save**.
3. After a minute or two the site is at **https://k58v2hbzkk-del.github.io/tajudeenugc/**

## Change things
- **Kit text and prompts:** edit `build/kit.py`, then run `python3 build/build.py` to rebuild `index.html` and the PDF.
- **Your profile picture:** replace `assets/pfp.svg` (a placeholder gold crescent) with your own image and keep the same name, or change the `pfp.svg` references in `build/template.html`.
- **Which post counts:** step 1 accepts any link that starts with `x.com/Tajudeen/status/` (or twitter.com).

Note: the follow step can't actually check X — it unlocks once the visitor opens the follow page and comes back, same as most pages like this.

## Free-files hub (`hub/`)
A second site — **tajudeen.pages.dev** — where people paste the link to any @Tajudeen post and get the file for that post.
- Cloudflare Pages project with **Root directory = `hub`**.
- Add a file: edit `hub/resources.js` (post number → title, description, link).
