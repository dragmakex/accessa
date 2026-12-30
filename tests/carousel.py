from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
import os
import io

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    p = browser.new_page(viewport={"width": 1440, "height": 900})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    assert p.goto(os.getenv("BASE", "http://127.0.0.1:4182/"), timeout=30000).ok
    if "pinggy" in os.getenv("BASE", ""):
        gate = p.get_by_text("Enter site", exact=True)
        if gate.count():
            gate.click()
            p.wait_for_function("!!document.querySelector('#services')")
    p.wait_for_timeout(800)
    p.evaluate("document.querySelector('#services').scrollIntoView()")
    p.mouse.move(40, 860)
    p.wait_for_timeout(300)
    rail = p.locator(".rail")
    wrap = rail.evaluate("r=>r.children[4].offsetLeft-r.children[0].offsetLeft")
    assert wrap > 0, "one extra card set must sustain the loop"
    # Watch the real autoplay through a full cycle including the wrap.
    # A rewind shows many samples with decreasing scroll positions; a
    # forward wrap has one atomic correction at the cloned first card.
    samples = rail.evaluate(
        """async rail=>{
          const out=[];
          for(let i=0;i<360;i++){
            const idx=[...rail.children].findIndex(c=>Math.abs(c.offsetLeft-rail.scrollLeft)<40);
            out.push([rail.scrollLeft,idx<0?"":((rail.children[idx].querySelector('h3')?.textContent||'')+(rail.children[idx].dataset.clone!==undefined?"'":""))]);
            await new Promise(r=>setTimeout(r,50));
          }return out;
        }"""
    )
    rest = []
    for i, (x, card) in enumerate(samples):
        if not card or samples[max(0, i - 3)][1] != card:
            continue
        if not rest or rest[-1] != card:
            rest.append(card)
    assert rest[:6] == [
        "Business Consulting",
        "Project Management",
        "Interim Management",
        "Coaching",
        "Business Consulting",
        "Project Management",
    ], rest
    drops = [
        i for i in range(1, len(samples)) if samples[i][0] < samples[i - 1][0] - 40
    ]
    assert len(drops) == 1, drops
    peak = max(x for x, _ in samples[: drops[0]])
    assert peak >= wrap * 0.97, (peak, wrap)
    p.emulate_media(reduced_motion="reduce")  # stop autoplay for still captures
    box = rail.bounding_box()
    clip = dict(x=0, y=box["y"], width=1278, height=box["height"])
    rail.evaluate(f"r=>r.scrollLeft={wrap}")
    p.wait_for_timeout(300)
    clone = Image.open(io.BytesIO(p.screenshot(clip=clip))).convert("RGB")
    rail.evaluate("r=>r.scrollLeft=0")
    p.wait_for_timeout(300)
    real = Image.open(io.BytesIO(p.screenshot(clip=clip))).convert("RGB")
    assert ImageChops.difference(clone, real).getbbox() is None, "wrap jump visible"
    assert not errors, errors
    print("autoplay cycle:", " -> ".join(rest[:6]))
    print("forward peak before wrap:", peak, "set width:", wrap)
    print("clone and original pixels identical: wrap is seamless")
