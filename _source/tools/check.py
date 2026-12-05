import sys, glob, os, re, functools, threading, http.server
from playwright.sync_api import sync_playwright
out, shots = sys.argv[1], sys.argv[2]; os.makedirs(shots, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8765), functools.partial(Q, directory=out))
threading.Thread(target=srv.serve_forever, daemon=True).start()
pages = sorted(os.path.basename(f) for f in glob.glob(out+'/*.html'))
bad = []
for f in pages:
    for l in re.findall(r'href="([^"#:]+\.html)"', open(f'{out}/{f}', encoding='utf-8').read()):
        if l not in pages: bad.append((f,'broken link',l))
with sync_playwright() as p:
    b = p.chromium.launch()
    for w,h in ((360,800),(390,844),(1024,768),(1280,800)):
        for lang in ('ar','en'):
            c = b.new_context(viewport={'width':w,'height':h})
            c.route(re.compile(r'^https?://(?!127\.0\.0\.1)'), lambda r: r.abort())
            c.add_init_script(f"localStorage.setItem('mk_lang','{lang}')")
            pg = c.new_page(); errs=[]
            pg.on('pageerror', lambda e: errs.append(str(e)))
            for f in pages:
                errs.clear(); pg.goto('http://127.0.0.1:8765/'+f)
                over = pg.evaluate('document.documentElement.scrollWidth - innerWidth')
                hdr = pg.evaluate("document.querySelector('header').offsetHeight")
                if over>1: bad.append((w,lang,f,'overflow',over))
                if errs: bad.append((w,lang,f,'js',errs[0]))
                if hdr>(150 if w<900 else 140): bad.append((w,lang,f,'header',hdr))
                if w in (390,1280) and f in ('index.html','features.html','acc-multi.html','hr-letters.html','cases.html'):
                    pg.add_style_tag(content='.tl .it{animation:none!important}')
                    pg.screenshot(path=f'{shots}/{w}-{lang}-{f[:-5]}.png', full_page=True)
            c.close()
    b.close()
print(len(pages),'pages; issues:',len(bad))
for x in bad[:25]: print(x)
