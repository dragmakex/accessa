from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    p = browser.new_page(has_touch=True, viewport={"width": 1440, "height": 900})
    p.set_default_timeout(12000)
    errors: list[object] = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)

    def go(path):
        assert p.goto(os.getenv("BASE", "http://127.0.0.1:4182/") + path).ok
        p.evaluate("document.fonts.ready")
        assert not p.locator(".kicker").count()
        assert not set("↖↗↘↙←→↓").intersection(p.locator("body").inner_text()), path
        assert (
            p.locator("header").evaluate("e=>getComputedStyle(e).borderRadius") == "0px"
        )

    def shot(name):
        if "SHOTS" in os.environ:
            p.screenshot(path=os.environ["SHOTS"] + name + ".jpg", quality=92)

    p.emulate_media(reduced_motion="reduce", color_scheme=os.getenv("SCHEME", "light"))
    sizes = [
        (320, 568),
        (360, 780),
        (375, 667),
        (390, 844),
        (414, 896),
        (568, 320),
        (760, 800),
        (768, 1024),
        (899, 420),
        (900, 600),
        (591, 1199),
        (980, 1990),
        (981, 1990),
        (981, 768),
        (1024, 768),
        (1440, 900),
        (1920, 1080),
        (2560, 1440),
        (3840, 2160),
    ]
    from pathlib import Path

    pages = [
        str(f.relative_to("public")).replace("index.html", "")
        for f in Path("public").rglob("*.html")
        if str(f) != "public/services/index.html"
    ]
    for path in pages:
        go(path)
        # Measure short pages before opening disclosures can mask empty space.
        for w, h in sizes:
            p.set_viewport_size(dict(width=w, height=h))
            gaps = p.evaluate("""() => {
                const end = document.querySelector('main > :last-child').getBoundingClientRect();
                const footer = document.querySelector('footer').getBoundingClientRect();
                const gaps = [footer.top - end.bottom, innerHeight - footer.bottom,
                    document.documentElement.scrollHeight - scrollY - footer.bottom];
                const link = document.querySelector('#services .textlink');
                if (link) {
                    const rail = document.querySelector('.rail');
                    const photos = [...rail.querySelectorAll('img')].map(e=>e.getBoundingClientRect());
                    for (const key of ['top','bottom','width','height']) {
                        const values = photos.map(p=>p[key]);
                        gaps.push(Math.max(...values)-Math.min(...values));
                    }
                    const gap = parseFloat(getComputedStyle(rail).columnGap);
                    const count = (rail.clientWidth + gap)/(photos[0].width + gap);
                    gaps.push(Math.abs(count-Math.round(count))*photos[0].width);
                    const first = document.querySelector('footer summary');
                    gaps.push(first.getBoundingClientRect().top - link.getBoundingClientRect().bottom
                        - Math.max(72, innerWidth * .05));
                }
                return gaps;
            }""")
            if max(gaps) > 1:
                errors.append((path, w, 'empty space before/after footer', gaps))
        p.evaluate(
            'document.querySelectorAll("main details,footer details").forEach(d=>d.open=true)'
        )
        for w, h in sizes:
            p.set_viewport_size(dict(width=w, height=h))
            bad = p.evaluate("""()=>{
            const issues=[], box=e=>e.getBoundingClientRect();
            if(document.documentElement.scrollWidth>innerWidth+1) issues.push('overflow');
            for(const e of document.querySelectorAll('main :is(h1,h2,h3,p,li,button,.cta,img:not(.moving)),footer :is(a,summary),header .brand,summary')){
              const b=box(e);if(!b.width||e.closest('.rail,.scene,dialog'))continue;
              if(b.left< -1||b.right>innerWidth+1||!e.matches("summary")&&e.clientWidth&&e.scrollWidth>e.clientWidth+2||e.matches('button,summary')&&b.height<43)issues.push(e.tagName+':'+e.innerText.slice(0,20));
            }
            for(const ul of document.querySelectorAll('.highlights')){
              const items=[...ul.children].map(box);
              const cols=ul.closest('.listing') ? (innerWidth<600?1:innerWidth<1200?2:4) :
                ul.closest('.benefits') || innerWidth<900 ? 1 : items.length;
              if(getComputedStyle(ul).backgroundColor!=='rgb(245, 247, 250)') issues.push('missing grouping');
              items.forEach((b,i)=>{
                const marker=getComputedStyle(ul.children[i],'::before');
                if(!(parseFloat(marker.width)>0) || marker.height!==marker.width) issues.push('missing square');
                if(Math.abs(b.left-items[i%cols].left)>1 || Math.abs(b.top-items[i-i%cols].top)>1 || (i>=cols && b.top<items[i-cols].bottom)) issues.push('misaligned values');
              });
            }
            if(document.querySelector('.benefits') && document.querySelectorAll('.benefits .highlights').length!==2) issues.push('missing benefits');
            return issues}""")
            if bad:
                errors.append((path, w, bad))
    print(len(pages), len(sizes), len(errors), errors[:10])
    assert not errors