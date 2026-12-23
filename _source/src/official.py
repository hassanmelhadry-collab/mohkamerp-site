# صفحات ومعلومات رسمية: تواصل، تذييل، 404، رموز المشاركة، schema، security.txt (يُنفَّذ من build.py)
MAILS=[("support","الدعم الفني","Technical support","مشكلة في الاستخدام، أو سؤال عن ميزة، أو طلب مساعدة بعد التجربة.","A usage problem, a question about a feature, or help after a trial."),
       ("sales","المبيعات والعروض","Sales and quotes","طلب عرض تجريبي أو عرض سعر، أو أسئلة الباقات. الأسعار لم تُعلن بعد.","A demo or quote request, or plan questions. Prices are not announced yet."),
       ("info","الاستفسارات العامة","General enquiries","استفسار عام، أو شراكة، أو أمر قانوني يخص الشروط والخصوصية، أو إبلاغ عن ثغرة أمنية.","General enquiries, partnerships, legal matters about terms and privacy, or a security report.")]
WA="https://wa.me/966550221850"
def mail(k): return f'<a href="mailto:{k}@mohkamerp.com">{k}@mohkamerp.com</a>'
PSTAT=("نسخة تجريبية متاحة للعرض ببيانات وهمية. لا إطلاق تجاري قبل اكتمال الجانب النظامي والتراخيص.","A demo version is available to view with sample data. No commercial launch before the legal and licensing side is complete.")

# ----- صفحة تواصل معنا -----
cards=''.join(f'<div class="card"><h3>{bi(a,e)}</h3><p><b>{mail(k)}</b></p><p>{bi(d,f)}</p></div>' for k,a,e,d,f in MAILS)
cards+=f'<div class="card"><h3>{bi("واتساب","WhatsApp")}</h3><p><b><a href="{WA}">+966 55 022 1850</a></b></p><p>{bi("أسرع طريق لطلب عرض أو سؤال سريع.","The quickest way to ask for a demo or a quick question.")}</p></div>'
form=('<form class="form" onsubmit="return wa(this)"><input name="n" required placeholder="الاسم" aria-label="الاسم" data-ph-ar="الاسم" data-ph-en="Name" data-al-ar="الاسم" data-al-en="Name"><input name="c" required placeholder="الشركة" aria-label="الشركة" data-ph-ar="الشركة" data-ph-en="Company" data-al-ar="الشركة" data-al-en="Company">'
 '<select name="p" aria-label="المنتج" data-al-ar="المنتج" data-al-en="Product">'+''.join(opt(a,a,e) for a,e in (("مُحكَم ACC للمحاسبة","Mohkam ACC accounting"),("مُحكَم HR للموارد البشرية","Mohkam HR"),("الاثنان","Both")))+'</select>'
 '<textarea name="m" rows="3" placeholder="رسالتك" aria-label="رسالتك" data-ph-ar="رسالتك" data-ph-en="Your message" data-al-ar="رسالتك" data-al-en="Your message"></textarea>'
 '<button class="btn t" style="margin:0;border:0;cursor:pointer;font-family:inherit;font-size:17px" type="submit"><span class="ar">أرسل عبر واتساب</span><span class="en">Send via WhatsApp</span></button></form>')
prod=''.join(f'<div class="card"><h3><a href="{s}.html">{bi(a,e)}</a></h3><p>{bi(*PSTAT)}</p><p><a class="btn" href="{s}.html" style="margin:0">{bi("تعرّف على المنتج","See the product")} ←</a></p></div>' for s,a,e in (("acc","مُحكَم ACC للمحاسبة","Mohkam ACC – Accounting"),("hr","مُحكَم HR للموارد البشرية","Mohkam HR – Human Resources")))
cbody=(sec("العناوين الرسمية","Official addresses",'<div class="grid">'+cards+'</div>',lead=("اختر العنوان الأنسب لطلبك ليصل لمن يتابعه.","Pick the address that fits your request so it reaches the right person."),cls="tint")
 +f'<section class="alt" id="demo"><div class="w"><h2>{bi("اطلب عرضًا تجريبيًا","Request a demo")}</h2><p class="lead">{bi("النموذج يفتح واتساب برسالة جاهزة لتراجعها وترسلها. وإن فضّلت البريد فراسلنا على sales@mohkamerp.com.","The form opens WhatsApp with a ready message to review and send. If you prefer email, write to sales@mohkamerp.com.")}</p>{form}<p style="margin-top:14px">{bi("بديل بالبريد:","Email instead:")} {mail("sales")}</p></div></section>'
 +sec("حالة المنتجات","Product status",'<div class="grid">'+prod+'</div>',cls="tint")
 +sec("كيف نبدأ","How we start",steps([("تواصل معنا","Contact us","عبر واتساب أو البريد.","Via WhatsApp or email."),("عرض تجريبي","Demo","ببيانات تجريبية.","With sample data."),("تجهيز شركتك","Set-up","شركتك وكياناتك.","Your company and entities."),("تدريب وتشغيل","Training and go-live","نجهّز معك البيئة، ثم تجد الإرشادات في مركز المساعدة.","We set up with you; guidance is in the Help centre.")]),cls="alt"))
page('contact','تواصل معنا','Contact','اطلب عرضًا تجريبيًا أو اسأل عما تريد.','Request a demo or ask anything.',cbody,("index","العودة للرئيسية","Back to Home"),"تواصل مع مُحكَم: support وsales وinfo على mohkamerp.com، أو عبر واتساب.")

# ----- صفحة 404 -----
b404=('<section><div class="w" style="text-align:center;padding:50px 0">'+f'<h2 style="font-size:64px;margin:0">404</h2><p class="lead">{bi("لم نجد هذه الصفحة. ربما نُقلت أو كُتب رابطها خطأ.","We could not find this page. It may have moved or the link may be mistyped.")}</p>'
 f'<p><a class="btn" href="index.html">{bi("الرئيسية","Home")}</a> <a class="btn t" href="modules.html">{bi("الوحدات","Modules")}</a> <a class="btn t" href="contact.html">{bi("تواصل معنا","Contact")}</a></p></div></section>')
page('404','الصفحة غير موجودة','Page not found','تحقق من الرابط أو ابدأ من الرئيسية.','Check the link or start from Home.',b404,("index","العودة للرئيسية","Back to Home"),"الصفحة غير موجودة.")

# ----- معالجة كل الصفحات -----
import json, base64
FOOTC=('<div><h4><span class="ar">تواصل</span><span class="en">Contact</span></h4>'
 +''.join(f'<a href="mailto:{k}@mohkamerp.com">{bi(a,e)}: {k}@mohkamerp.com</a>' for k,a,e,d,f in MAILS)
 +f'<a href="{WA}">WhatsApp +966 55 022 1850</a>'
 +f'<a href="acc.html">{bi("مُحكَم ACC: نسخة تجريبية","Mohkam ACC: demo version")}</a><a href="hr.html">{bi("مُحكَم HR: نسخة تجريبية","Mohkam HR: demo version")}</a></div>')
HEADX=('<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-192.png" sizes="192x192" type="image/png"><link rel="apple-touch-icon" href="favicon-192.png">'
 '<meta property="og:image" content="https://mohkamerp.com/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="مُحكَم Mohkam: إدارة سهلة.. وقرار محكم — Easy management. Sound decisions."><meta property="og:site_name" content="مُحكَم Mohkam"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://mohkamerp.com/og-image.png">')
ORG={"@context":"https://schema.org","@type":"Organization","name":"مُحكَم","alternateName":"Mohkam","url":BASE,"logo":BASE+"favicon-192.png","description":"Mohkam builds cloud accounting (ACC) and HR software. Demo versions are available; no commercial launch yet.","email":"info@mohkamerp.com","contactPoint":[{"@type":"ContactPoint","contactType":ct,"email":f"{k}@mohkamerp.com","telephone":"+966550221850","availableLanguage":["ar","en"]} for k,ct in (("support","customer support"),("sales","sales"),("info","general enquiries"))]}
SUP=("للدعم الفني راسلنا على support@mohkamerp.com أو عبر واتساب +966 55 022 1850.","For technical support write to support@mohkamerp.com or WhatsApp +966 55 022 1850.")
SAL=("للعروض والباقات راسلنا على sales@mohkamerp.com أو اطلب عرضًا من صفحة التواصل.","For quotes and plans write to sales@mohkamerp.com or request a demo on the Contact page.")
SEC=("للإبلاغ عن ثغرة أمنية راسل info@mohkamerp.com (انظر /.well-known/security.txt).","To report a security vulnerability write to info@mohkamerp.com (see /.well-known/security.txt).")
NX='<div class="w" style="padding:0 20px"><div class="next">'
for f in glob.glob(f'{OUT}/*.html'):
    slug=os.path.basename(f)[:-5]; h=open(f,encoding='utf-8').read()
    h=re.sub(r'<div><h4><span class="ar">تواصل</span><span class="en">Contact</span></h4>.*?</p></div>',lambda m:FOOTC,h,count=1,flags=re.S)
    if 'favicon.svg' not in h: h=h.replace('</head>',HEADX+'</head>',1)
    if slug!='order' and slug!='404': h=h.replace('<a class="btn" href="contact.html"><span class="ar">اطلب عرض','<a class="btn" href="order.html"><span class="ar">اطلب عرض').replace('href="contact.html#demo"','href="order.html"')
    if slug=='plans': h=re.sub(r'(<h3><span class="ar">(أساسي|متقدم|بريميوم|ألترا)</span><span class="en">(Basic|Advanced|Premium|Ultra)</span></h3>.*?</p>)',lambda m:m[1]+f'<p><a class="btn t" style="margin:0" href="order.html?kind=subscribe&plan={m[3].lower()}">'+bi('اطلب هذه الباقة','Request this plan')+'</a></p>',h,flags=re.S)
    if slug in ('faq','resources'): h=h.replace(NX,'<section><div class="w"><p><a class="btn t" href="help.html">'+bi('مركز المساعدة','Help centre')+'</a></p></div></section>'+NX,1)
    if slug=='404': h=h.replace('</head>','<meta name="robots" content="noindex"></head>',1)
    if slug=='index' and 'application/ld+json' not in h: h=h.replace('</head>','<script type="application/ld+json">'+json.dumps(ORG,ensure_ascii=False)+'</script></head>',1)
    # بيانات منظمة (JSON-LD): FAQPage من أسئلة الصفحة نفسها، وSoftwareApplication بلا سعر ولا تقييم
    ld=[]
    if slug=='faq':
        qa=[]
        for m in re.finditer(r'<details><summary><span class="ar">(.*?)</span>.*?</summary><p><span class="ar">(.*?)</span>',h,flags=re.S):
            q=re.sub(r'<[^>]+>','',m[1]).strip(); a=re.sub(r'<[^>]+>','',m[2]).strip()
            if q and a: qa.append({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}})
        if qa: ld.append({"@context":"https://schema.org","@type":"FAQPage","inLanguage":"ar","mainEntity":qa})
    APPS={"acc":("مُحكَم ACC","Mohkam ACC","نظام سحابي للمحاسبة."),"hr":("مُحكَم HR","Mohkam HR","نظام سحابي للموارد البشرية والرواتب.")}
    keys={"acc":["acc"],"hr":["hr"],"products":["acc","hr"]}.get(slug,[])
    for k in keys:
        a,e,d=APPS[k]
        ld.append({"@context":"https://schema.org","@type":"SoftwareApplication","name":a,"alternateName":e,"applicationCategory":"BusinessApplication","operatingSystem":"Web","description":d,"url":BASE+k+".html","inLanguage":["ar","en"],"publisher":{"@type":"Organization","name":"مُحكَم","url":BASE}})
    if ld: h=h.replace('</head>',''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)+'</head>',1)
    # أبعاد الصور (يمنع قفز التخطيط)
    if '<img ' in h:
        try:
            from PIL import Image
            def _dim(m):
                tag=m[0]
                if 'width=' in tag: return tag
                src=re.search(r'src="([^"]+\.jpg)"',tag)
                if not src: return tag
                w,hh=Image.open(f'{OUT}/'+src[1]).size
                return tag[:-1].rstrip('/')+f' width="{w}" height="{hh}">'
            h=re.sub(r'<img [^>]*>',_dim,h)
        except Exception as ex: print('img dims skipped',ex)
    if 'name="referrer"' not in h: h=h.replace('</head>','<meta name="referrer" content="strict-origin-when-cross-origin"></head>',1)
    add=[]
    if slug in ('faq','security','resources','contact_') : add.append(SUP)
    if slug=='security': add.append(SEC)
    if slug in ('plans','products'): add.append(SAL)
    if add and NX in h:
        h=h.replace(NX,'<section><div class="w">'+''.join(note(*a) for a in add)+'</div></section>'+NX,1)
    open(f,'w',encoding='utf-8').write(h)

# ----- أصول: favicon وصورة المشاركة وsecurity.txt -----
LOGO='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14B8A6"/><stop offset="1" stop-color="#0B3B4A"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#g)"/><path d="M14 44V26M14 32c0-6 4-8 8-8s8 2 8 8v12M30 32c0-6 4-8 8-8s8 2 8 8v12" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="50" cy="16" r="4.5" fill="#F5B83D"/></svg>'
open(f'{OUT}/favicon.svg','w').write(LOGO)
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport={'width':192,'height':192}); pg.set_content(f'<body style="margin:0;background:transparent">{LOGO.replace("<svg ","<svg width=192 height=192 ")}</body>'); pg.screenshot(path=f'{OUT}/favicon-192.png',omit_background=True)
        pg=b.new_page(viewport={'width':1200,'height':630})
        faces=''.join(f"@font-face{{font-family:Tj;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'fonts/tajawal-{c}-{w}-normal.woff2','rb').read()).decode()}) format('woff2');unicode-range:{r}}}" for w in (500,800) for c,r in (('arabic','U+0600-06FF'),('latin','U+0000-00FF')))
        pg.set_content('<style>'+faces+'</style><body dir="rtl" style="margin:0;width:1200px;height:630px;background:linear-gradient(225deg,#0C2530,#0B3B4A);display:flex;align-items:center;justify-content:center;gap:64px;font-family:Tj;color:#fff">'+LOGO.replace("<svg ","<svg width=300 height=300 ")+'<div><div style="font-size:150px;font-weight:800;line-height:1.15">مُحكَم</div><div style="font-size:52px;font-weight:800;color:#14B8A6;margin-top:10px">إدارة سهلة.. وقرار محكم</div><div dir="ltr" style="font-size:34px;font-weight:500;color:#cfe3e8;margin-top:12px;text-align:right">Easy management. Sound decisions.</div><div style="font-size:34px;font-weight:500;color:#cfe3e8;margin-top:26px">برنامج المحاسبة والموارد البشرية</div></div></body>')
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500); pg.screenshot(path=f'{OUT}/og-image.png'); b.close()
except Exception as ex: print('IMG FAIL',ex)
os.makedirs(f'{OUT}/.well-known',exist_ok=True)
open(f'{OUT}/.well-known/security.txt','w').write('Contact: mailto:info@mohkamerp.com\nExpires: 2027-12-07T00:00:00.000Z\nPreferred-Languages: ar, en\nCanonical: https://mohkamerp.com/.well-known/security.txt\n')
open(f'{OUT}/_config.yml','w').write('include:\n  - ".well-known"\n')
