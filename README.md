# ACCESSA

Serve `public/` at the domain root. No package install or build step. Each folder contains its HTML; shared interactions and styling live in `site.js` and `site.css`. Maintain the legacy copies at `/about/`, `/about-accessa/`, `/our-team/`, `/core/` alongside their canonical pages. The contact form posts to the existing Formspree endpoint.

Preview: `python3 -m http.server 4182 --bind 127.0.0.1 --directory public`

Browser checks: `uv run --with playwright python tests/smoke.py` with Playwright Chromium installed or `CHROME` set to its executable. Tests do not submit the form.
