from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    p = browser.new_page(has_touch=True, viewport={"width": 1440, "height": 900})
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
        group = p.locator(".journey")
        buttons = group.get_by_role("button")
        assert buttons.count() == 4
        for i in [1, 3, 2, 0]:
            button = buttons.nth(i)
            if w < 760:
                button.tap()
            else:
                button.click()
            p.wait_for_timeout(480)
            assert button.get_attribute("aria-expanded") == "true"
            assert group.locator("[aria-expanded=true]").count() == 1
            assert group.evaluate(
                """(g,i)=>{
              let rows=[...g.querySelectorAll('.step')], rem=parseFloat(getComputedStyle(document.documentElement).fontSize);
              return g.offsetHeight<=(innerWidth>=760?26:40)*rem && rows.every((r,k)=>{
                let pic=r.querySelector('img'), b=r.querySelector('button').getBoundingClientRect();
                return b.height>=44 && b.right<=innerWidth && pic.naturalWidth &&
                  (Number(getComputedStyle(pic).opacity)===1)===(k===i) &&
                  (r.querySelector('p').parentElement.offsetHeight>0)===(k===i);
              });
            }""",
                i,
            ), (w, i)
        if w == 1440:
            group.evaluate('g=>g.scrollIntoView({block:"center",behavior:"instant"})')
            group.hover()
            for direction, i in [(1, 1), (1, 2), (1, 3), (-1, 2), (-1, 1), (-1, 0)]:
                p.mouse.wheel(0, direction * 800)
                p.wait_for_timeout(500)
                assert buttons.nth(i).get_attribute("aria-expanded") == "true", i
            y = p.evaluate("scrollY")
            p.mouse.wheel(0, -300)
            p.wait_for_timeout(300)
            assert p.evaluate("scrollY") < y
        print(w, "ok")
    p.emulate_media(reduced_motion="reduce")
    buttons.nth(3).press("Enter")
    assert buttons.nth(3).get_attribute("aria-expanded") == "true"
    assert not group.evaluate("g=>g.getAnimations({subtree:true}).length")
    assert not errors, errors
