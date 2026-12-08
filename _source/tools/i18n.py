# فحص النص غير المترجم: في الواجهة الإنجليزية لا يظهر عربي، وفي العربية لا تظهر جملة إنجليزية. الاستخدام: python3 tools/i18n.py <out>
import sys, glob, os, re, functools, threading, http.server
from playwright.sync_api import sync_playwright
out = sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8766), functools.partial(Q, directory=out))
threading.Thread(target=srv.serve_forever, daemon=True).start()
# كل نص ظاهر، مع خيارات القوائم والتلميحات وأسماء الوصول (محتوى details والمخفي بالخطوات يُفتح قبل الفحص)
JS = """()=>{document.querySelectorAll('details').forEach(d=>d.open=true);
document.querySelectorAll('.ckstep,.note[hidden],#payNote,#demoNote,#intlNote,.ckintl').forEach(e=>e.hidden=false);
document.getElementById('bot')&&document.getElementById('bot').classList.add('open');
const out=[],shown=e=>{for(;e;e=e.parentElement){const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||e.classList.contains('hp'))return false}return true};
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const p=n.parentElement;if(/^(SCRIPT|STYLE|OPTION)$/.test(p.tagName))continue;const t=n.textContent.trim();if(t&&shown(p))out.push(['text',t])}
document.querySelectorAll('option').forEach(o=>{if(shown(o.parentElement))out.push(['option',o.textContent.trim()])});
document.querySelectorAll('[placeholder],[aria-label],[alt],[title]').forEach(e=>{if(shown(e))['placeholder','aria-label','alt','title'].forEach(a=>{const v=e.getAttribute(a);if(v)out.push([a,v])})});
out.push(['pagetitle',document.title]);return out}"""
AR = re.compile(r'[ء-ي]')
LATIN_RUN = re.compile(r'(?:\b[A-Za-z]{2,}\b[ ,]+){2,}\b[A-Za-z]{2,}\b')
ALLOW = ('العربية', 'مُحكَم Mohkam', 'ع')                          # زر اللغة، اسم العلامة، أيقونة الحرف
OK_LATIN = ('Mohkam', 'Easy Management', 'Google Fonts', 'GitHub Pages', 'Add to Home Screen')
bad = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for lang in ('ar','en'):
        c = b.new_context(); c.route(re.compile(r'^https?://(?!127\.0\.0\.1)'), lambda r: r.abort())
        c.add_init_script(f"localStorage.setItem('mk_lang','{lang}')"); pg = c.new_page()
        for f in sorted(glob.glob(out+'/*.html')):
            f = os.path.basename(f)
            if f.startswith('google'): continue
            pg.goto('http://127.0.0.1:8766/'+f)
            for kind,t in pg.evaluate(JS):
                if lang=='en':
                    s = t
                    for a in ALLOW: s = s.replace(a,'') if len(a)>1 else ('' if s==a else s)
                    if AR.search(s): bad.append((lang,f,kind,t[:70]))
                else:
                    s = t
                    for a in OK_LATIN: s = s.replace(a,'')
                    if LATIN_RUN.search(s): bad.append((lang,f,kind,t[:70]))
        c.close()
    b.close()
print('untranslated:', len(bad))
seen = {}
for l,f,k,t in bad: seen.setdefault((l,k,t),[]).append(f)
for (l,k,t),fs in seen.items(): print(l,k,repr(t),len(fs),fs[0])
sys.exit(1 if bad else 0)
