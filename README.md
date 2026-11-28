# Precious Gift Adult Family Home LLC — website

Public website for **preciousgiftadultfamilyhomellc.com** (710 Bengal Ct, Centralia, WA), hosted on GitHub Pages.

- Pages are generated from `_build/` — edit the Python files there, then run `python3 _build/build.py` from the repo root.
- Styles: `assets/site.css` · Interactions/animations: `assets/site.js` · Logo: `assets/img/logo.png`
- **Gallery photos:** drop .jpg files into `assets/img/home/` (e.g. `10-garden.jpg`); add a title + comment for each in CAPTIONS in `_build/lib.py` and rebuild. They appear in the gallery in file-name order and replace the stock photos on the home page.
- The tour form emails preciousgiftadultfamilyhome@gmail.com through FormSubmit. The first submission sends a one-time activation email to that inbox that must be confirmed.
- The CareDesk care management system (staff login) lives in `/staff/` and is linked from the footer.

## Domain (Spaceship DNS)
In GitHub: Settings → Pages → Source `main` / root, custom domain `preciousgiftadultfamilyhomellc.com`, then Enforce HTTPS.
At Spaceship add: A records `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 and CNAME `www` → `githaiga2861.github.io`.
