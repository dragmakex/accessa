# ACCESSA

Next.js App Router, TypeScript, static HTML export. Use Node 22 and Bun.

- `bun install --frozen-lockfile` and `bun run dev` for local work.
- `bun run build` generates `out/`; run `bun run check` for type checks.
- Serve `out/` with `python3 -m http.server 4182 --bind 127.0.0.1 --directory out`. Run `uv run --with playwright python tests/smoke.py` against this preview. Install Chromium via `uv run --with playwright playwright install chromium` or set `CHROME` to an existing executable.

Edit services, areas of expertise and team profiles in `content/`. The carousel is in `app/hero.tsx`. Keep the image stems in service data aligned with `public/img/*.webp`. Contact uses the existing Formspree endpoint; browser tests do not send real messages.

Before publishing, change any Hugo build settings to `bun run build` and output directory `out`. Do not publish the source folder or `public/` alone.
