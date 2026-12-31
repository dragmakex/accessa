from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    p = browser.new_page(viewport={"width": 1440, "height": 900})
    p.set_default_timeout(4500)
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)

    def go(path):
        assert p.goto("http://127.0.0.1:4182/" + path).ok
        p.evaluate("document.fonts.ready")
        assert not p.locator(".kicker").count()
        assert not set("↖↗↘↙←→↓").intersection(p.locator("body").inner_text()), path
        assert (
            p.locator("header").evaluate("e=>getComputedStyle(e).borderRadius") == "0px"
        )

    def shot(name):
        if "SHOTS" in os.environ:
            p.screenshot(path=os.environ["SHOTS"] + name + ".jpg", quality=92)

    go("")
    assert not p.locator(".controls,.track").count()
    p.wait_for_timeout(900)
    shot("accessa")
    assert p.get_by_text("Accelerator of success", exact=True).is_visible()
    assert not p.locator("footer details[open]").count()
    assert "our customers" in p.locator("main").inner_text()
    assert p.get_by_text("Hands-on expertise for industrial companies.").is_visible()
    assert "We support our customers implement change" in p.locator("main").inner_text()
    for selector in ["footer", ".stack"]:
        assert (
            p.locator(selector).evaluate("e=>getComputedStyle(e).backgroundColor")
            == "rgb(55, 65, 81)"
        )
    for line in ["Beyond Advice.", "Your Partner in", "Side by Side."]:
        p.keyboard.press("ArrowRight")
        p.wait_for_timeout(120)
        assert line in p.locator("h1").inner_text()
    p.emulate_media(reduced_motion="reduce")
    p.get_by_text("Explore our services").click()
    assert p.url.endswith("#services")
    p.wait_for_function(
        'Math.abs(document.querySelector("#services").getBoundingClientRect().top)<2'
    )
    assert not p.locator('a[href="/services/"],footer a[href^="/services/"]').count()
    assert p.locator('dialog a[href^="/services/"]').count() == 4
    contact = p.get_by_role(
        "link", name="Let’s turn business challenges into tangible results.", exact=True
    )
    contact.click()
    p.wait_for_url("**/contact/")
    go("#services")
    shot("portfolio")
    links = p.locator(".rail a:not([data-clone])")
    assert links.count() == 4
    assert p.locator(".rail a[data-clone]").count() == 4
    paths = [link.get_attribute("href")[1:] for link in links.all()]
    rail = p.locator(".rail")
    first = rail.evaluate("r=>r.children[0].offsetLeft")
    # A wrapped position settles back onto the real first card.
    rail.evaluate(
        'r=>{r.scrollLeft=r.children[4].offsetLeft+8;r.dispatchEvent(new Event("scroll"))}'
    )
    p.wait_for_timeout(400)
    assert abs(rail.evaluate("r=>r.scrollLeft") - first) < 40
    rail.evaluate("r=>{r.scrollLeft=r.children[3].offsetLeft}")
    p.mouse.move(720, 450)
    p.mouse.wheel(0, 140)
    p.wait_for_timeout(500)
    assert abs(rail.evaluate("r=>r.scrollLeft") - first) < 40
    for path in paths:
        p.locator(f'.rail a:not([data-clone])[href="/{path}"]').click()
        p.wait_for_url("**/" + path)
        assert p.locator(".detail .portrait").is_visible()
        assert p.locator(".pictures .moving").evaluate(
            'e=>getComputedStyle(e).filter.includes("blur(")'
        )
        assert p.locator(".portrait").evaluate('e=>getComputedStyle(e).filter==="none"')
        if "project-management" in path:
            assert (
                p.locator(".portrait").evaluate("e=>getComputedStyle(e).objectPosition")
                == "15% 50%"
            )
        p.locator('a[href="#scope"]').click()
        assert p.url.endswith("#scope")
        assert not p.locator('a[href="#overview"]').count()
        assert p.locator("#scope ul li").first.evaluate(
            "e=>getComputedStyle(e).listStyleType==='square' && getComputedStyle(e,'::marker').color===getComputedStyle(document.querySelector('#scope h2')).color"
        )
        if "interim-management" in path:
            groups = p.locator("#scope details")
            assert groups.count() == 2
            for group in groups.all():
                assert not group.evaluate("e=>e.open")
                group.locator("summary").click()
                assert group.locator("p").first.is_visible()
            assert p.locator("#scope ol li h3").all_text_contents() == [
                "Assess & Align",
                "Lead & Stabilise",
                "Improve & Deliver",
                "Handover & Sustain",
            ]
        top = p.get_by_role("link", name="Back to top")
        assert top.inner_text() == "↑"
        top.click()
        p.wait_for_function("scrollY===0")
        assert not p.get_by_role("link", name="Back to services").count()
        go("#services")
    go("expertise/")
    assert not p.locator("main > :first-child img").count()
    assert p.locator(".title-band h1").is_visible()
    assert not p.get_by_text("Explore our expertise", exact=True).count()
    for route in ("expertise/", "core/"):
        go(route)
        rows = p.locator("#areas summary")
        assert [x.strip() for x in rows.all_text_contents()] == [
            "Financial Management",
            "Supply Chain Management",
        ]
        assert not p.locator("#areas details[open]").count()
        for row in rows.all():
            assert row.evaluate("e=>e.getBoundingClientRect().bottom<=innerHeight")
            row.click()
            panel = p.locator("#areas details[open] .area-copy")
            panel.wait_for()
            assert panel.locator("li").count() == 7
            row.press("Enter")
            p.locator("#areas details[open]").wait_for(state="detached")
    go("team/")
    assert not p.locator("main > :first-child img").count()
    assert p.locator(".title-band h1").is_visible()
    assert not p.get_by_text("Meet the team", exact=True).count()
    assert p.locator("h3").all_text_contents()[-2:] == [
        "Alexander Staikov",
        "Prakash Muniyal",
    ]
    for name in p.locator("main h3").all_text_contents():
        trigger = p.get_by_role("button", name=f"View profile: {name}")
        trigger.locator("img").click()
        profile = p.get_by_role("dialog", name=name)
        profile.wait_for()
        social = profile.get_by_role("link", name=f"{name} on LinkedIn")
        assert social.is_visible() and social.get_attribute("href").startswith(
            "https://www.linkedin.com/in/"
        )
        assert not social.inner_text().strip() and social.locator("img").evaluate(
            "e=>e.naturalWidth>0"
        )
        assert p.url.endswith("/team/") and profile.locator("p").count() > 1
        p.keyboard.press("Escape")
        profile.wait_for(state="hidden")
        assert trigger.evaluate("e=>e===document.activeElement")
    go("approach/")
    assert (
        p.locator(".title-band h1").is_visible()
        and not p.locator(".title-band img").count()
    )
    assert p.locator(".step").count() == 4
    assert p.locator(".step h3").all_text_contents() == [
        "Understand",
        "Design",
        "Deliver",
        "Sustain",
    ]
    assert p.request.get("http://127.0.0.1:4182/references/").status == 404
    go("contact/")
    assert (
        p.locator("form button").evaluate("e=>getComputedStyle(e).backgroundColor")
        == "rgb(50, 100, 171)"
    )
    assert not p.locator("form").evaluate("f=>f.checkValidity()")
    assert p.locator("form [required]").evaluate_all("els=>els.map(e=>e.name)") == [
        "name",
        "mail",
    ]
    assert p.locator("form input,form textarea").evaluate_all(
        'els=>els.every(e=>getComputedStyle(e).borderTopWidth==="0px" && getComputedStyle(e).borderBottomColor==="rgb(156, 163, 175)")'
    )
    assert not p.locator("main img, main address").count()
    from urllib.parse import urlsplit, parse_qs

    p.evaluate(
        "document.addEventListener('click',e=>{if(e.target.protocol==='mailto:'){e.preventDefault();window.draft=e.target.href}})"
    )
    for key, value in dict(
        title="Q&A + Zürich?",
        message="Hello #1\nA&B",
        name="Test",
        mail="test@example.org",
    ).items():
        p.locator(f'[name="{key}"]').fill(value)
    p.get_by_role("button", name="Send", exact=True).click()
    assert not p.locator("form button ~ *").count()
    draft = urlsplit(p.evaluate("window.draft"))
    assert draft.scheme == "mailto" and draft.path == "info@accessa.ch"
    assert parse_qs(draft.query) == dict(
        subject=["Q&A + Zürich?"],
        body=["Hello #1\r\nA&B\r\n\r\nTest\r\ntest@example.org"],
    )
    go("about-us/")
    assert not p.locator("a.map, .map a").count()
    assert p.locator("address").is_visible() and p.locator(".map img").evaluate(
        "e=>e.naturalWidth>0"
    )
    for path in [
        "",
        "expertise/",
        "about-us/",
        "approach/",
        "team/",
        "contact/",
        "privacy-policy/",
        "imprint/",
        *paths,
    ]:
        go(path)
        for w in [320, 360, 390, 414, 768, 1024, 1440]:
            p.set_viewport_size({"width": w, "height": 844})
            if w == 390:
                p.get_by_role("button", name="Open menu").click()
                p.locator("dialog nav").wait_for()
                if path not in ["privacy-policy/", "imprint/"]:
                    assert p.locator('dialog nav a[aria-current="page"]').count() == 1
                assert p.locator("nav a,nav summary").evaluate_all(
                    "els=>els.every(e=>{const s=getComputedStyle(e);return s.borderBottomWidth==='0px'&&s.boxShadow==='none'&&s.textDecorationLine==='none'})"
                )
                if path in paths:
                    assert p.locator(
                        'dialog details[open] a[aria-current="page"]'
                    ).is_visible()
                else:
                    p.locator("dialog summary").first.click()
                p.locator("dialog details a").first.wait_for(state="visible")
                p.keyboard.press("Escape")
                assert not p.locator("dialog").is_visible()
                if path in ["", "about-us/", "approach/"]:
                    p.locator("footer summary").first.click()
                    assert p.locator("footer details a").first.is_visible()
            diff = p.evaluate("document.documentElement.scrollWidth-innerWidth")
            if diff > 0:
                errors.append((path, w, diff))
    print("Browser errors or overflow:", errors[:20])
    assert not errors
    print("Browser checks passed")
