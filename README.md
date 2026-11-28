# The Precious Gift Adult Family Home — website

Public website for **preciousgiftadultfamilyhome.com** (710 Bengal Ct, Centralia, WA), hosted on GitHub Pages.

- Pages are generated from `_build/` — edit the Python files there, then run `python3 _build/build.py` from the repo root.
- Styles: `assets/site.css` · Interactions/animations: `assets/site.js` · Logo: `assets/img/logo.png`
- **Gallery photos:** drop .jpg files into `assets/img/home/` (e.g. `01-front.jpg`, `02-living-room.jpg`) and rebuild. They appear in the gallery in file-name order and replace the stock photos on the home page.
- The tour form emails winniehinga2023@gmail.com through FormSubmit. The first submission sends a one-time activation email to that inbox that must be confirmed.
- The CareDesk care management system (staff login) lives in `/staff/` and is linked from the footer.

## Domain (Spaceship DNS)
In GitHub: Settings → Pages → Source `main` / root, custom domain `preciousgiftadultfamilyhome.com`, then Enforce HTTPS.
At Spaceship add: A records `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 and CNAME `www` → `githaiga2861.github.io`.
