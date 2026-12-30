from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    p = browser.new_page(has_touch=True, viewport={"width": 1440, "height": 900})
    p.set_default_timeout(12000)
    errors = []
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

    def cycle(s):
        panel = s.locator("../div[@class]")
        for opening in [True, False]:
            s.tap()
            samples = panel.evaluate(
                """async e=>{let a=[],t=performance.now(); do {await new Promise(requestAnimationFrame);a.push(Math.round(e.parentNode.open ? e.getBoundingClientRect().height : 0))}while(performance.now()-t<550);return a}"""
            )
            assert len(set(samples)) >= 3 and (samples[-1] > 3) == opening, (
                s.inner_text(),
                samples,
                errors,
            )
            assert s.evaluate("e=>e.parentNode.open") == opening
        print(w, s.inner_text(), "OK")

    for w, h in [(360, 780), (1440, 900)]:
        p.set_viewport_size(dict(width=w, height=h))
        go("services/interim-management/#deliverables")
        p.wait_for_timeout(1200)
        for s in p.locator(".scope summary").all():
            cycle(s)
        cycle(p.locator("footer summary").first)
        go("")
        p.locator(".menu").tap()
        p.wait_for_timeout(950)
        cycle(p.locator("nav summary").first)
        s = p.locator("nav summary").first
        s.press("Enter")
        p.wait_for_timeout(100)
        s.press("Enter")
        p.wait_for_timeout(600)
        assert not s.evaluate("e=>e.parentNode.open")
    assert not errors, errors
