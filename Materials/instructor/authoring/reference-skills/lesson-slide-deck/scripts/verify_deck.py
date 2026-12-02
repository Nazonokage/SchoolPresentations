#!/usr/bin/env python3
"""Verify an HTML slide deck in headless Chromium and print a plain report.

Usage:
  python verify_deck.py deck.html [--shots DIR] [--json report.json]

Run `python verify_deck.py --help` first. Exit code 1 when any FAIL is found.
Checks (desktop 1280x720 light and dark, mobile 390x800):
  console errors, every text node >= 16px (including SVG text), no horizontal overflow,
  keyboard + Space/PageUp/PageDown + Home/End, synthetic mouse side buttons and context menu,
  zoom shortcuts, aria-hidden/inert on inactive slides, typing ignores shortcuts,
  eyebrow not all caps, themed scrollbar CSS, dark mode differs from light,
  text contrast (warning), unnamed SVG/img (warning), external resources (warning).
Not testable here: real projector, Safari/Firefox, physical mouse buttons, clipboard permission.
"""
import argparse, json, os, re, sys

if not os.environ.get('PLAYWRIGHT_BROWSERS_PATH') and os.path.isdir('/opt/pw-browsers'):
    os.environ['PLAYWRIGHT_BROWSERS_PATH'] = '/opt/pw-browsers'
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit('Playwright for Python is required: pip install playwright && playwright install chromium')

MEASURE = r'''() => {
  const s = document.querySelector('.s.on'); if(!s) return {error:'no active slide'};
  const zoom = parseFloat(s.style.zoom)||1;
  const small=[], contrast=[], wide=[], noname=[];
  const parse=c=>{const m=c.match(/rgba?\(([^)]+)\)/); if(!m) return null; const p=m[1].split(',').map(parseFloat); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}};
  const lum=o=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(o.r)+.7152*f(o.g)+.0722*f(o.b)};
  const bgOf=el=>{while(el){const c=parse(getComputedStyle(el).backgroundColor); if(c&&c.a>.9) return c; el=el.parentElement} return parse(getComputedStyle(document.body).backgroundColor)};
  const ratio=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
  for(const el of s.querySelectorAll('*')){
    if(!el.getClientRects().length) continue;
    const isSvg=!!el.ownerSVGElement||el.tagName.toLowerCase()==='svg';
    if(!isSvg && ['SCRIPT','STYLE','TITLE'].includes(el.tagName)) continue;
    const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
    if(el.tagName.toLowerCase()==='title') continue;
    if(hasText){
      const cs=getComputedStyle(el); let px=parseFloat(cs.fontSize);
      if(isSvg){const m=el.getScreenCTM(); px=px*(m?Math.abs(m.a):1)} else px=px*zoom;
      if(px<15.95) small.push((isSvg?'svg ':'')+el.tagName.toLowerCase()+' '+px.toFixed(1)+'px "'+el.textContent.trim().slice(0,28)+'"');
      if(!isSvg){const fg=parse(cs.color), bg=bgOf(el); if(fg&&bg){const r=ratio(fg,bg), big=px>=24||(px>=18.66&&parseInt(cs.fontWeight)>=700);
        if(r<(big?3:4.5)) contrast.push(r.toFixed(2)+':1 "'+el.textContent.trim().slice(0,24)+'"')}}
    }
    if(!isSvg){const r=el.getBoundingClientRect();
      if(r.right>innerWidth+2||r.left<-2){let p=el.parentElement,ok=false;while(p&&p!==s){const ox=getComputedStyle(p).overflowX;if(ox==='auto'||ox==='scroll'||ox==='hidden'){ok=true;break}p=p.parentElement}
        if(!ok) wide.push(el.tagName.toLowerCase()+'.'+(el.className||'')+' right='+Math.round(r.right))}}
  }
  s.querySelectorAll('svg').forEach(v=>{if(v.getAttribute('aria-hidden')==='true')return;if(!v.querySelector('title')&&!v.getAttribute('aria-label'))noname.push('svg')});
  s.querySelectorAll('img').forEach(v=>{if(!v.hasAttribute('alt'))noname.push('img')});
  return {small:small.slice(0,8),contrast:contrast.slice(0,6),wide:wide.slice(0,5),noname:noname.length,
    ox:s.scrollWidth>s.clientWidth+2, scrolls:s.scrollHeight>s.clientHeight+2,
    hasHeading:!!s.querySelector('h1,h2'), eb:[...s.querySelectorAll('.eb')].map(e=>getComputedStyle(e).textTransform)}
}'''

def run(path, shots, out):
    R = {'fails': [], 'warns': [], 'notes': []}
    def fail(m): R['fails'].append(m)
    def warn(m): R['warns'].append(m)
    html = open(path, encoding='utf-8').read()
    if 'scrollbar-color' not in html or '::-webkit-scrollbar' not in html:
        fail('Themed scrollbar CSS missing (needs scrollbar-color and a ::-webkit-scrollbar fallback).')
    ext = re.findall(r'<script[^>]+src=["\']https?://|<link[^>]+href=["\']https?://[^"\']+\.css|url\(["\']?https?://', html)
    if ext: warn('External scripts/styles found; the deck should be self-contained.')
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        passes = [(1280, 720, 'light', True), (1280, 720, 'dark', False), (390, 800, 'light', False)]
        bgs = {}
        for vw, vh, scheme, full in passes:
            tag = f'{vw}x{vh} {scheme}'
            ctx = b.new_context(viewport={'width': vw, 'height': vh}, color_scheme=scheme)
            pg = ctx.new_page(); errs = []
            pg.on('console', lambda m, e=errs: e.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e_, e=errs: e.append(str(e_)))
            pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(350)
            n = pg.evaluate('document.querySelectorAll(".s").length')
            if n == 0: fail('No slides found (.s).'); ctx.close(); continue
            bgs[scheme] = pg.evaluate('getComputedStyle(document.body).backgroundColor')
            R['notes'].append(f'{tag}: {n} slides')
            for k in range(n):
                if k: pg.keyboard.press('ArrowRight')
                pg.wait_for_timeout(430 if (shots and full) else 70)
                m = pg.evaluate(MEASURE)
                if m.get('error'): fail(f'{tag} slide {k+1}: {m["error"]}'); continue
                if m['small']: fail(f'{tag} slide {k+1}: text under 16px: ' + '; '.join(m['small']))
                if m['ox']: fail(f'{tag} slide {k+1}: horizontal overflow')
                if m['wide']: warn(f'{tag} slide {k+1}: content outside the viewport: ' + '; '.join(m['wide']))
                if m['contrast']: warn(f'{tag} slide {k+1}: low contrast: ' + '; '.join(m['contrast']))
                if m['noname'] and full: warn(f'slide {k+1}: {m["noname"]} svg/img without a title, aria-label or alt')
                if not m['hasHeading'] and full: warn(f'slide {k+1}: no h1/h2 heading')
                if any(t == 'uppercase' for t in m['eb']) and full: fail(f'slide {k+1}: eyebrow is all caps (use sentence case)')
                if m['scrolls'] and full: R['notes'].append(f'slide {k+1} scrolls vertically at {vw}x{vh} (allowed only if content truly overflows)')
                if shots and full:
                    os.makedirs(shots, exist_ok=True); pg.screenshot(path=os.path.join(shots, f'slide_{k+1:02d}.png'))
            if errs: fail(f'{tag}: console errors: ' + ' | '.join(errs[:3]))
            if full:
                ctr = lambda: pg.inner_text('#ctr').split('·')[0].strip()
                pg.keyboard.press('Home'); pg.wait_for_timeout(80)
                if ctr() != f'1 / {n}': fail('Home did not go to the first slide.')
                pg.keyboard.press('End'); pg.wait_for_timeout(80)
                if ctr() != f'{n} / {n}': fail('End did not go to the last slide.')
                pg.keyboard.press('Home')
                for key, exp in [('Space', 2), ('PageDown', 3), ('PageUp', 2), ('ArrowLeft', 1)]:
                    if n < 3: break
                    pg.keyboard.press(key if key != 'Space' else ' '); pg.wait_for_timeout(80)
                    if ctr() != f'{exp} / {n}': fail(f'{key} gave {ctr()}, expected {exp} / {n}.')
                def fire(kind, button):
                    return pg.evaluate('([k,b])=>{const e=new MouseEvent(k,{button:b,bubbles:true,cancelable:true});document.body.dispatchEvent(e);return e.defaultPrevented}', [kind, button])
                if n >= 3:
                    pg.keyboard.press('Home'); pg.wait_for_timeout(60)
                    fire('mousedown', 4); pg.wait_for_timeout(80)
                    if ctr() != f'2 / {n}': fail('Mouse5 (button 4) should go next.')
                    fire('mousedown', 3); pg.wait_for_timeout(80)
                    if ctr() != f'1 / {n}': fail('Mouse4 (button 3) should go previous.')
                for kind in ('mouseup', 'auxclick'):
                    for btn in (3, 4):
                        if not fire(kind, btn): fail(f'{kind} button {btn} is not blocked (history navigation could leak).')
                if not pg.evaluate('(()=>{const e=new MouseEvent("contextmenu",{bubbles:true,cancelable:true});document.body.dispatchEvent(e);return e.defaultPrevented})()'):
                    fail('Context menu is not blocked.')
                pg.keyboard.press('Home'); pg.keyboard.press('Control+='); pg.wait_for_timeout(80)
                z = pg.evaluate('document.querySelector(".s").style.zoom')
                if '%' not in pg.inner_text('#ctr') or not z or abs(float(z) - 1.1) > .02: fail('Ctrl + did not zoom to about 110% (counter and slide zoom).')
                pg.keyboard.press('Control+0'); pg.wait_for_timeout(60)
                if '%' in pg.inner_text('#ctr'): fail('Ctrl 0 did not reset zoom.')
                hid = pg.evaluate('[...document.querySelectorAll(".s")].filter(s=>s.getAttribute("aria-hidden")==="false").length')
                if hid != 1: fail(f'{hid} slides are aria-hidden="false"; expected exactly 1.')
                pg.evaluate('(()=>{const i=document.createElement("input");i.id="__t";document.body.appendChild(i);i.focus()})()')
                before = ctr(); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(80)
                if ctr() != before: fail('Shortcuts are not ignored while typing in an input.')
                pg.evaluate('document.getElementById("__t").remove()')
                cards = pg.evaluate('[...document.querySelectorAll(".code")].filter(c=>!c.querySelector("button")).length')
                if cards: fail(f'{cards} code card(s) have no Copy button.')
            ctx.close()
        b.close()
    if 'light' in bgs and 'dark' in bgs and bgs['light'] == bgs['dark']:
        warn('Dark and light backgrounds are identical; check prefers-color-scheme tokens.')
    R['passed'] = not R['fails']
    print('\nDECK CHECK:', 'PASS' if R['passed'] else 'FAIL')
    for k in ('fails', 'warns', 'notes'):
        for line in R[k]: print({'fails': 'FAIL', 'warns': 'warn', 'notes': 'note'}[k] + ': ' + line)
    print('\nNot tested here: a real projector, Safari/Firefox, physical mouse side buttons, clipboard permission.')
    if out: open(out, 'w', encoding='utf-8').write(json.dumps(R, indent=2))
    return 0 if R['passed'] else 1

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('deck'); ap.add_argument('--shots'); ap.add_argument('--json')
    a = ap.parse_args(); sys.exit(run(a.deck, a.shots, a.json))
