# ACCESSA

Static site for accessa.ch. [Vercel](vercel.json) copies [`public/`](public/) to `dist/`.

## Preview locally

**Do not submit the contact form during manual checks.** The [form](public/contact/index.html) opens a draft to `info@accessa.ch` in your mail client.

Local preview needs only Python 3. Run this from the repository root:

```bash
python3 -m http.server 4182 --bind 127.0.0.1 --directory public
```

Open [http://127.0.0.1:4182/](http://127.0.0.1:4182/).

## Edit the site

| Content | Location |
| --- | --- |
| Home page | [`public/index.html`](public/index.html) |
| Other pages | `public/<route>/index.html`, including [About](public/about-us/index.html), [Team](public/team/index.html), and [Expertise](public/expertise/index.html) |
| Service pages | [`public/services/`](public/services/). `/services/` redirects to `/#services`. |
| Styles and behavior | [`site.css`](public/site.css) and [`site.js`](public/site.js) |
| Assets | [Images](public/img/), [fonts](public/fonts/), and [Framer Motion](public/vendor/) |

Update headers, navigation, and footers on every page. There is no shared template.

### Mirror the legacy routes

After editing the canonical pages, keep their legacy copies byte-identical:

```bash
cp public/about-us/index.html public/about/index.html
cp public/about-us/index.html public/about-accessa/index.html
cp public/team/index.html public/our-team/index.html
cp public/expertise/index.html public/core/index.html
```

## Check changes

Keep the server running. In another terminal, install Playwright Chromium with `uv`. To reuse Chromium, export `CHROME` with its executable path and skip the first command.

```bash
uv run --with playwright python -m playwright install chromium
uv run --with playwright python tests/smoke.py
```

The [smoke test](tests/smoke.py) intercepts `mailto:` without sending email. See [other browser checks](tests/).
