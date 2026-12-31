from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    p = browser.new_page(viewport={"width": 1440, "height": 900})
    p.set_default_timeout(15000)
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

    for width, height in [
        (320, 568),
        (360, 780),
        (375, 667),
        (390, 844),
        (414, 896),
        (568, 320),
        (768, 1024),
        (1024, 768),
        (1440, 900),
        (3840, 2160),
    ]:
        p.set_viewport_size(dict(width=width, height=height))
        go("approach/")
        assert p.locator(".step h3").all_text_contents() == [
            "Understand",
            "Design",
            "Deliver",
            "Sustain",
        ]
        assert p.locator(".step small").all_text_contents() == ["01", "02", "03", "04"]
        assert not p.locator(".step img, .step button, .step[aria-hidden=true]").count()
        boxes = p.locator(".step, .highlights").evaluate_all(
            "els => els.map(e => e.getBoundingClientRect().toJSON())"
        )
        values = boxes.pop()
        assert len(set(b["x"] for b in boxes)) == (1 if width <= 980 else 2), width
        assert max(b["bottom"] for b in boxes) + 16 <= values["top"]
        items = p.locator(".highlights li").evaluate_all(
            "els => els.map(e => e.getBoundingClientRect().toJSON())"
        )
        assert len(items) == 4
        columns = 1 if width < 600 else 2 if width < 1200 else 4
        assert len({b["left"] for b in items}) == columns, width
        assert max(b["width"] for b in items) - min(b["width"] for b in items) < 1
        assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
        print(width, "OK")
    p.locator("main .cta").click()
    p.wait_for_url("**/#services")
    assert not errors, errors
