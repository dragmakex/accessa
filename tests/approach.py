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

    go("approach/")
    p.wait_for_timeout(800)
    for w, h in [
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
        p.set_viewport_size(dict(width=w, height=h))
        p.wait_for_timeout(100)
        top, step = p.evaluate(
            """()=>{const j=document.querySelector('.journey'),stage=j.firstElementChild;return [scrollY+j.getBoundingClientRect().top-parseFloat(getComputedStyle(stage).top),(j.offsetHeight-stage.offsetHeight)/4]}"""
        )
        assert top is not None and step > 0, (w, top, step)
        for i in [0, 1, 2, 3, 2, 1, 0]:
            p.evaluate(
                'y=>window.scrollTo({top:y,behavior:"instant"})',
                top + (i + 0.25) * step,
            )
            p.wait_for_timeout(90)
            assert (
                p.locator(".step[aria-current] h2").inner_text()
                == ["Understand", "Design", "Deliver", "Sustain"][i]
            ), (w, i)
            box = p.locator(".step[aria-current]").bounding_box()
            assert box["y"] >= -1 and box["y"] + box["height"] <= h + 1, (w, box)
            if i == 3 and w in [360, 1440]:
                p.wait_for_timeout(680)
                assert p.locator(".step").evaluate_all(
                    "els=>els.filter(e=>getComputedStyle(e).opacity>0).length===1"
                )
                if "SHOTS" in os.environ:
                    p.screenshot(path=os.environ["SHOTS"] + str(w) + ".jpg")
        print(w, "ok")
    p.emulate_media(reduced_motion="reduce")
    p.locator(".listing .cta").click()
    p.wait_for_url("**/#services")
    assert not errors, errors
