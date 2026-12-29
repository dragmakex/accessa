from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'))
    p=browser.new_page(viewport={'width':1440,'height':900})
    p.set_default_timeout(4500)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('response',lambda r: errors.append(r.url) if r.status>=400 else None)
    def go(path):
        assert p.goto('http://127.0.0.1:4182/'+path).ok
        p.evaluate('document.fonts.ready')
        assert not p.locator('.kicker').count()
        assert not set('↖↗↘↙').intersection(p.locator('body').inner_text()), path
        assert p.locator('header').evaluate('e=>getComputedStyle(e).borderRadius')=='0px'
    def shot(name):
        if 'SHOTS' in os.environ: p.screenshot(path=os.environ['SHOTS']+name+'.jpg',quality=92)
    go('')
    p.get_by_label('Pause slideshow').wait_for()
    p.wait_for_timeout(900)
    shot('accessa')
    for line in ['Beyond Advice.', 'Your Partner in','Side by Side.']:
        p.get_by_label('Next slide').click()
        assert line in p.locator('h1').inner_text()
    p.emulate_media(reduced_motion='reduce')
    p.get_by_text('Explore our services').click()
    assert p.url.endswith('#services')
    go('services/')
    shot('portfolio')
    links=p.locator('main a[href^="/services/"]')
    assert links.count()==4
    paths=[link.get_attribute('href')[1:] for link in links.all()]
    for path in paths:
        go(path)
        p.locator('a[href="#scope"]').click()
        assert p.url.endswith('#scope')
        p.get_by_text('Back to overview').click()
        p.get_by_text('Back to services').click()
        p.wait_for_url('**/services/')
    go('expertise/')
    assert p.get_by_role('region').count()==2
    for el in p.get_by_role('region').all():
        assert el.evaluate('(e)=>{e.scrollTop=100;return e.scrollTop>0}')
    go('team/')
    assert p.locator('h3').all_text_contents()[-2:]==['Alexander Staikov','Prakash Muniyal']
    p.locator('main summary').nth(2).click()
    assert p.get_by_text('Visit LinkedIn').last.is_visible()
    go('contact/')
    assert not p.locator('form').evaluate('f=>f.checkValidity()')
    assert not p.locator('main img, main address').count()
    go('about-us/')
    assert p.locator('address').is_visible() and p.locator('.map img').evaluate('e=>e.naturalWidth>0')
    for path in ['', 'services/', 'expertise/', 'about-us/', 'approach/', 'team/', 'contact/', 'references/', 'privacy-policy/', 'imprint/',*paths]:
        go(path)
        for w in [320,360,390,414,768,1024,1440]:
            p.set_viewport_size({'width':w,'height':844})
            if w==390 and not path:
                shot('accessa-mobile')
                p.get_by_role('button',name='Open menu').click()
                p.locator('dialog nav').wait_for()
                p.locator('dialog summary').first.click()
                assert p.locator('dialog details a').first.is_visible()
                p.keyboard.press('Escape')
                assert not p.locator('dialog').is_visible()
                p.locator('footer summary').first.click()
                assert p.locator('footer details a').first.is_visible()
            diff=p.evaluate('document.documentElement.scrollWidth-innerWidth')
            if diff>0: errors.append((path,w,diff))
    print('Browser errors or overflow:',errors[:20]);assert not errors
    print('Browser checks passed')