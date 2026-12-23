import json
#!/usr/bin/env python3
"""مُحكَم v6 (2026-12-05). المدخل: ملفات Version 5 المنشورة (القالب والصفحات الأساسية وCSS وJS ورسوم SVG)
+ محتوى content2-4 وزيادات build.v3 مدمجة هنا. التشغيل: python3 build.py <مجلد_v5> <مجلد_الناتج>"""
import re, sys, os, glob
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
def rd(n):
    h = open(os.path.join(SRC, n), encoding='utf-8').read()
    if h.count('<!DOCTYPE html>') and h.lstrip().startswith('<!doctype html>'):   # غلاف العارض
        h = h[h.index('<!DOCTYPE html>'):]
        h = h[:h.rindex('</script>') + 9] + '</body></html>'
    return h
def opt(v, a, e, extra=''): return f'<option value="{v}" data-ar="{a}" data-en="{e}"{extra}>{a}</option>'
def bi(a, e): return f'<span class="ar">{a}</span><span class="en">{e}</span>'
V5 = {p: rd(p + '.html') for p in 'index products about roadmap security plans faq contact acc hr'.split()}
SHELL = V5['about']
SKY = re.search(r'<svg class="sky".*?</svg>', SHELL, re.S).group(0)
def block(h, start):
    i = h.index(start); d = 0
    for m in re.finditer(r'<div\b|</div>', h[i:]):
        d += 1 if m.group(0) != '</div>' else -1
        if d == 0: return h[i:i + m.end()]
MOCK_ACC = block(V5['index'], '<div class="mock">')
MOCK_HR = block(V5['index'][V5['index'].index(MOCK_ACC, V5['index'].index('<section class="alt">')) + len(MOCK_ACC):], '<div class="mock">')

NAV = [("index","الرئيسية","Home"),("products","المنتجات","Products"),("features","الميزات","Features"),("integrations","الربط والتوسع","Integrations"),("resources","الموارد","Resources"),("roadmap","خارطة الطريق","Roadmap"),("security","الأمان والثقة","Security"),("plans","الباقات","Plans"),("order","اطلب / اشترك","Order"),("contact","تواصل معنا","Contact")]
EXTRA = [("help","مركز المساعدة","Help centre"),("complaint","تقديم شكوى","Submit a complaint"),("workflow","العمل والاعتمادات","Work and approvals"),("solutions","الحلول","Solutions"),("about","من نحن","About"),("faq","الأسئلة الشائعة","FAQ"),("modules","الوحدات","Modules"),("cases","سيناريوهات","Scenarios"),("acc","مُحكَم ACC","Mohkam ACC"),("hr","مُحكَم HR","Mohkam HR")]
def nav_html(slug):
    return ''.join(f'<a href="{s}.html" class="{"cur" if s==slug else ""}"' + (' aria-current="page"' if s==slug else '') + f'>{bi(a,e)}</a>' for s,a,e in NAV)
FOOT = ''.join(f'<a href="{s}.html">{bi(a,e)}</a>' for s,a,e in NAV+EXTRA)
def chrome(h, slug):
    h = re.sub(r'<nav[^>]*>.*?</nav>', lambda m: f'<nav aria-label="Main">{nav_html(slug)}</nav>', h, count=1, flags=re.S)
    h = re.sub(r'(<h4><span class="ar">الموقع</span><span class="en">Site</span></h4>).*?(</div>)', lambda m: m[1]+FOOT+m[2], h, count=1, flags=re.S)
    h = h.replace('<button>➤</button>', '<button aria-label="Send">➤</button>').replace('placeholder="...">', 'placeholder="..." aria-label="Message">')
    return h
def write(slug, h):
    url = BASE + ('' if slug=='index' else slug+'.html')
    h = h.replace('</head>', f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"></head>', 1)
    links = f'<p class="legal" style="margin-top:8px"><a href="terms.html">{bi("الشروط (مسودة)","Terms (draft)")}</a><a href="privacy.html">{bi("الخصوصية (مسودة)","Privacy (draft)")}</a><a href="refund.html">{bi("الاسترداد (مسودة)","Refunds (draft)")}</a><a href="demo-terms.html">{bi("شروط التجربة (مسودة)","Demo terms (draft)")}</a><a href="acceptable-use.html">{bi("الاستخدام المقبول (مسودة)","Acceptable use (draft)")}</a><a href="dpa.html">{bi("معالجة البيانات (مسودة)","Data processing (draft)")}</a></p></div></footer>'
    h = h.replace('</div></footer>', links, 1)
    if slug=='about':
        f = 'https://commons.wikimedia.org/wiki/File:Riyadh_Skyline.jpg'; lic = 'https://creativecommons.org/licenses/by-sa/4.0/'
        cr = f'<a href="{f}" rel="noopener">B.alotaby</a>، <a href="{lic}" rel="license noopener">CC BY-SA 4.0</a>'
        fig = ('<section><div class="w"><figure class="shot"><img loading="lazy" src="riyadh.jpg" width="1600" height="738" alt="أفق الرياض" data-alt-ar="أفق الرياض" data-alt-en="Riyadh skyline">'
               f'<figcaption>{bi("أفق الرياض — تصوير "+cr+"، عبر ويكيميديا كومنز (مقصوصة ومصغّرة)", "Riyadh skyline — photo by "+cr.replace("،",",")+", via Wikimedia Commons (cropped and resized)")}</figcaption></figure></div></section>')
        assert '</main>' in h
        h = h.replace('</main>', fig + '</main>', 1)
    open(f'{OUT}/{slug}.html','w',encoding='utf-8').write(h)
BASE='https://mohkamerp.com/'
def shot(n, a, e, cls=''):
    return f'<figure class="shot {cls}"><img loading="lazy" src="{n}.jpg" alt="{a}" data-alt-ar="{a}" data-alt-en="{e}"><figcaption>{bi(a+" — لقطة من البرنامج ببيانات تجريبية", e+" — product screenshot with sample data")}</figcaption></figure>'
SHOT_D = shot('hr-dashboard','لوحة تحكم مُحكَم HR','Mohkam HR dashboard')
SHOT_P = shot('hr-payroll','مسير الرواتب','Payroll run')
SHOT_AD = shot('acc-dashboard','لوحة تحكم مُحكَم ACC','Mohkam ACC dashboard')
SHOT_AI = shot('acc-invoices','فواتير المبيعات في مُحكَم ACC','Sales invoices in Mohkam ACC')
SHOT_AR = shot('acc-reports','التقارير والقوائم المالية في مُحكَم ACC','Reports and financial statements in Mohkam ACC')
SHOT_AT = shot('acc-tax','تقرير ضريبة القيمة المضافة في مُحكَم ACC','VAT report in Mohkam ACC')
SHOT_AN = shot('acc-integration','الاستيراد من Excel في مُحكَم ACC','Excel import in Mohkam ACC')
SHOT_AM = shot('acc-multi','تبديل الشركات في مُحكَم ACC','Company switcher in Mohkam ACC')

def st(k):
    T={"exp":("تصدير ملفات","File export"),"part":("جزئي","Partial"),"ok":("متاح الآن","Available now"),"wip":("جارٍ العمل","In progress"),"wait":("بانتظار الدور","Queued"),"plan":("مخطط له","Planned")}
    return f'<span class="badge {k}">{bi(*T[k])}</span>'
def sec(ta,te,inner,lead=None,cls=""):
    l=f'<p class="lead">{bi(*lead)}</p>' if lead else ''
    return f'<section class="{cls}"><div class="w"><h2>{bi(ta,te)}</h2>{l}{inner}</div></section>'
def grid(c): return '<div class="grid">'+''.join(c)+'</div>'
def card(ic,ta,te,pa,pe): return f'<div class="card"><div class="ic">{ic}</div><h3>{bi(ta,te)}</h3><p>{bi(pa,pe)}</p></div>'
def tcard(ta,te,pa,pe): return f'<div class="card"><h3>{bi(ta,te)}</h3><p>{bi(pa,pe)}</p></div>'
def steps(items): return '<div class="steps">'+''.join(tcard(*i) for i in items)+'</div>'
def note(a,e): return f'<div class="note">{bi(a,e)}</div>'

def page(slug,ta,te,sa,se,body,nxt,desc):
    h=SHELL
    tar=f'{ta} | مُحكَم - إدارة سهلة.. وقرار محكم'; ten=f'{te} | Mohkam - Easy management. Sound decisions.'
    h=re.sub(r'<title.*?</title>',lambda m:f'<title data-ar-title="{tar}" data-en-title="{ten}">{tar}</title>',h,count=1,flags=re.S)
    h=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+desc+' مُحكَم Mohkam - إدارة سهلة.. وقرار محكم.',h,count=1)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+tar,h,count=1)
    h=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m[1]+desc,h,count=1)
    s,a,e=nxt
    main=(f'\n<div class="crumb"><a href="index.html">{bi("الرئيسية","Home")}</a> › {bi(ta,te)}</div>\n'
      f'<div class="hero sm">{SKY}<div class="w"><h1>{bi(ta,te)}</h1><p>{bi(sa,se)}</p></div></div>\n{body}'
      f'<div class="w" style="padding:0 20px"><div class="next"><div><small>{bi("الخطوة التالية","Next step")}</small><br><b>{bi(a,e)}</b></div><a class="btn" href="{s}.html">{bi("تابع","Continue")} ←</a></div></div>\n')
    i=h.index('<main id="main">')+len('<main id="main">'); j=h.index('</main>')
    write(slug, chrome(h[:i]+main+h[j:], slug))

# ===== الصفحات الأساسية من Version 5 مع تصحيح العبارات غير المثبتة =====
FIX = {
 'index':[("من تعلّم برنامجًا من مُحكَم عرف الآخر: نفس القوائم والشريط العلوي والإشعارات والمساعدة وشكل الاتفاقيات.","هوية بصرية مشتركة بين برامج مُحكَم، ونعمل على توحيد القوائم والشريط العلوي والاتفاقيات بينها."),
          ("Learn one Mohkam product and you know the others: same menus, top bar, notifications, help and agreement screens.","A shared visual identity across Mohkam products; menus, top bar and agreement screens are still being unified."),
          ("كل شاشة وصلاحية تُراجَع بفحوص آلية ومقارنة بصرية بين المنتجات قبل أي إصدار.","نعمل على مراجعة الشاشات والصلاحيات بفحوص آلية ومقارنة بصرية بين المنتجين."),
          ("Every screen and permission is checked by automated tests and cross-product visual comparison before release.","We are working towards checking screens and permissions with automated tests and cross-product visual comparison.")],
 'products':[("منتجان يعملان بهوية واحدة وقواعد واحدة.","منتجان بهوية بصرية واحدة، وتوحيد التجربة بينهما مستمر."),("Two products, one identity, one set of rules.","Two products, one visual identity; unifying the experience is ongoing."),
             ("ما يتشاركه المنتجان","ما يجمع المنتجين"),("What both products share","What the two products have in common")],
 'about':[("مراجعة اللقطات الحية قبل أي نشر.","هدفنا مراجعة اللقطات الحية قبل كل نشر."),("Live screenshots are reviewed before any release.","Our aim is to review live screenshots before each release."),
          ("بعد اجتياز بوابة الإصدار فقط.","هدفنا ألا يصدر شيء قبل اجتياز بوابة الإصدار."),("Only after the release gate passes.","We aim to release only after the release gate passes."),
          ("فحوص آلية ومقارنة بصرية بين المنتجين.","فحوص آلية، ونعمل على المقارنة البصرية بين المنتجين."),("Automated tests and cross-product visual comparison.","Automated tests; cross-product visual comparison is in progress.")],
 'security':[("ويُختبر ذلك آليًا.","وتشمل ذلك فحوص آلية."),("and this is tested automatically.","and automated tests cover this."),
             ("للاتفاقيات والخصوصية، وصياغتها مسودة.","قبول العميل للاتفاقية في ACC؛ صياغتها مسودة، وفي HR لم يُضف بعد."),("For agreements and privacy; wording is a draft.","Customer acceptance of the agreement in ACC; wording is a draft. Not yet in HR."),
             ("قبول إلكتروني موثّق","قبول إلكتروني للاتفاقية"),("Documented e-acceptance","E-acceptance of the agreement")],
}
def fix(slug,h):
    for old,new in FIX.get(slug,[]):
        if old in h: h=h.replace(old,new)
        else: print('MISSING FIX',slug,old[:40])
    return h
for p in 'products about roadmap security plans faq contact'.split():
    write(p, chrome(fix(p,V5[p]), p))

# ===== المقالات والموارد =====
def article(slug,ta,te,ia,ie,secs,desc):
    body=''.join(sec(a,e,f'<div class="card" style="border-top-color:var(--a)"><p>{bi(pa,pe)}</p></div>',cls="tint" if i%2==0 else "alt") for i,(a,e,pa,pe) in enumerate(secs))
    body+='<section><div class="w">'+note("هذه مادة تعريفية عامة وليست استشارة قانونية أو محاسبية. تحقق دائمًا من الأنظمة من مصادرها الرسمية.","This is general educational material, not legal or accounting advice. Always verify rules with official sources.")+'</div></section>'
    page(slug,ta,te,ia,ie,body,("resources","المزيد من الموارد","More resources"),ia)
ARTS=[
("art-choose-accounting","كيف تختار برنامج محاسبة لمنشأتك؟","How to choose accounting software for your business","ست أسئلة تختصر عليك أسابيع من التجريب.","Six questions that save you weeks of trials.",[
("1) ما حجم العمليات اليومية؟","1) How many transactions a day?","ابدأ بعدد القيود والفواتير والمستخدمين المتوقعين خلال سنتين، لا اليوم فقط. برنامج يناسب منشأة صغيرة قد يضيق بمجموعة شركات، والعكس يعني تعقيدًا لا تحتاجه.","Start with the journals, invoices and users you expect over two years, not just today. A tool that fits a small business may choke a group of companies; the reverse means complexity you do not need."),
("2) هل يدعم أكثر من شركة وكيان؟","2) Does it support several companies and entities?","إن كان لديك أكثر من شركة أو فرع، فاسأل عن العزل بين الشركات وعن إمكانية رؤية مجمّعة دون خلط البيانات.","If you have more than one company or branch, ask about separation between companies and whether you can see a consolidated view without mixing data."),
("3) كيف تُدار الصلاحيات؟","3) How are permissions managed?","اطلب أدوارًا جاهزة وصلاحيات دقيقة لكل شاشة، وسجل تدقيق يبيّن من فعل ماذا ومتى. هذا أساس الرقابة الداخلية.","Look for ready-made roles, fine permissions per screen, and an audit log showing who did what and when. This is the basis of internal control."),
("4) هل التقارير مرنة؟","4) Are reports flexible?","التقارير الجاهزة لا تكفي دائمًا. تحقق من وجود منشئ تقارير وتصدير، ومن إمكانية متابعة مؤشرات الإدارة في لوحة واحدة.","Standard reports are not always enough. Check for a report builder, export, and a single dashboard for management indicators."),
("5) ماذا عن الأمان والنسخ الاحتياطي؟","5) What about security and backup?","اسأل أين تُخزَّن البيانات، وكيف تُعزل، وهل هناك نسخ احتياطي واسترجاع مجرَّب، لا مجرد وعد.","Ask where data is stored, how it is isolated, and whether backup and restore are actually tested, not just promised."),
("6) هل المورّد صريح بشأن ما لم يكتمل؟","6) Is the vendor candid about what is not finished?","مورّد يعرض لك حالة كل ميزة بوضوح أفضل من مورّد يعدك بكل شيء. اسأل عن خارطة الطريق وعن الفوترة الإلكترونية وحالتها.","A vendor that shows each feature's status clearly beats one that promises everything. Ask for the roadmap and the status of e-invoicing.")],"how to choose accounting software"),
("art-month-close","قائمة مراجعة الإقفال الشهري","A month-end close checklist","خطوات مختصرة تضبط الشهر قبل أن يفلت.","Short steps that tidy the month before it slips away.",[
("1) أغلق الفترة بالترتيب","1) Close in order","ابدأ بتأكيد أن كل الفواتير والمصروفات مسجلة في الشهر الصحيح، ثم الذمم، ثم المخزون، ثم قيود التسوية.","Confirm all invoices and expenses sit in the right month, then receivables/payables, then inventory, then adjusting entries."),
("2) طابق الأرصدة","2) Reconcile balances","طابق رصيد البنك والصندوق وأرصدة العملاء والموردين مع كشوفها، وسجّل الفروق وأسبابها.","Reconcile bank, cash, customer and supplier balances with their statements and record differences and causes."),
("3) راجع الاستحقاقات والمقدّمات","3) Review accruals and prepayments","قيود التسوية تمنع تضخّم أو انكماش الربح، فاحرص على أن يكون لكل مبلغ مبرر ومستند.","Adjusting entries stop profit being overstated or understated; keep a rationale and document for every amount."),
("4) راجع الضريبة","4) Review tax","جهّز إقرارات الفترة من الدفاتر نفسها، وتحقق من متطلبات هيئة الزكاة والضريبة والجمارك من موقعها الرسمي.","Prepare period returns from the books themselves and verify requirements on the official ZATCA site."),
("5) أقفل وراجع التقارير","5) Lock and review reports","بعد المراجعة أغلق الفترة ليمنع تعديلها دون سجل، ثم اعرض القوائم المالية ولوحة المؤشرات على الإدارة.","After review, lock the period so it cannot be changed without a trace, then present statements and the dashboard to management.")],"month end close checklist"),
("art-multi-company","إدارة أكثر من شركة بحساب واحد","Running several companies from one account","متى يلزمك ذلك وما الذي تنتبه له.","When you need it and what to watch for.",[
("متى تحتاجه؟","When do you need it?","عندما تملك عدة شركات أو فروعًا ويكلّفك التنقل بين برامج منفصلة وقتًا وأخطاء، وتريد رؤية موحدة دون خلط البيانات.","When you own several companies or branches and switching between separate tools costs time and errors, and you want one view without mixing data."),
("العزل أولًا","Isolation first","لكل شركة بياناتها وصلاحياتها. المستخدم يرى الشركات المرخّصة له فقط، ويُفرض ذلك على الخادم.","Each company has its own data and permissions. A user sees only authorised companies, and this is enforced on the server."),
("التبديل السريع","Quick switching","مبدّل شركات واضح في الشريط العلوي يوفر الوقت ويمنع تسجيل قيد في الشركة الخطأ.","A clear company switcher in the top bar saves time and prevents posting to the wrong company."),
("التقارير المجمّعة","Consolidated reporting","إن احتجت قوائم مجمّعة فاتفق مسبقًا على الدليل المحاسبي والعملة وسياسة التسويات بين الشركات.","If you need consolidated statements, agree beforehand on the chart of accounts, currency and inter-company policy.")],"multi company accounting"),
("art-roles-permissions","الصلاحيات والأدوار: أساس الرقابة الداخلية","Roles and permissions: the basis of internal control","من يرى ماذا؟ ومن يعتمد ماذا؟","Who sees what, and who approves what?",[
("مبدأ الحد الأدنى","Least privilege","أعطِ كل مستخدم ما يحتاجه لعمله فقط. زيادة الصلاحيات تفتح بابًا للخطأ والاحتيال.","Give each user only what the job needs. Excess permission opens the door to error and fraud."),
("فصل المهام","Segregation of duties","من يُنشئ الفاتورة لا ينبغي أن يعتمدها، ومن يسجّل المدفوعات لا يطابق البنك وحده.","Whoever creates an invoice should not approve it; whoever records payments should not be the only one reconciling the bank."),
("الأدوار الجاهزة","Ready-made roles","في مُحكَم ACC أحد عشر دورًا افتراضيًا، وفي مُحكَم HR أدوار جاهزة، ويمكن ضبط الصلاحيات فوقها.","Mohkam ACC ships 11 default roles and Mohkam HR ships ready-made roles, with permissions adjustable on top."),
("سجل التدقيق","Audit log","العمليات الحساسة تُسجَّل: من فعلها ومتى. السجل ليس عقابًا بل أداة ثقة.","Sensitive actions are recorded: who did them and when. The log is a trust tool, not a punishment.")],"roles permissions internal control"),
("art-hr-checklist","قائمة جاهزية الموارد البشرية للمنشأة","An HR readiness checklist","نقاط تحقق عملية قبل أن تفاجئك الجهات الرسمية.","Practical checks before the authorities surprise you.",[
("ملفات الموظفين مكتملة","Complete employee files","لكل موظف عقد موثّق وبيانات هوية وإقامة سارية وتاريخ مباشرة. النقص هنا يتحول لاحقًا إلى مخالفة.","Every employee needs a documented contract, ID data, valid residency and a start date. Gaps here become violations later."),
("تواريخ الانتهاء","Expiry dates","الإقامات والتراخيص والعقود لها تواريخ. نظام جيد ينبّهك قبل الانتهاء لا بعده.","Residencies, licences and contracts have dates. A good system warns you before expiry, not after."),
("الأجور وسجلاتها","Payroll and its records","احتفظ بسجلات مرتبة لكل كشف أجور، وتحقق من متطلبات حماية الأجور من مصادرها الرسمية.","Keep orderly records of every payroll run and verify wage-protection requirements from official sources."),
("الطلبات والموافقات","Requests and approvals","الإجازات والسلف والتعميمات تحتاج مسار موافقات موثّقًا، يحميك ويحمي الموظف.","Leave, advances and circulars need a documented approval path that protects you and the employee."),
("مفتش الامتثال","Compliance inspector","في مُحكَم HR أداة تقيس جاهزية المنشأة وترصد المخاطر. لا نذكر هنا نسبًا نظامية قبل التحقق منها رسميًا.","Mohkam HR includes a tool that measures readiness and flags risks. We state no statutory rates here before they are officially verified.")],"hr readiness checklist Saudi")]
for a in ARTS: article(*a)
rs=sec("مقالات","Articles",grid([f'<a class="card" href="{a[0]}.html"><h3>{bi(a[1],a[2])}</h3><p>{bi(a[3],a[4])}</p><p style="margin-top:10px;color:var(--t2);font-weight:700">{bi("اقرأ","Read")} ←</p></a>' for a in ARTS]),("مواد عملية بلا ادعاءات، يمكنك الاستفادة منها حتى قبل أن تتعامل معنا.","Practical material without hype, useful even before you deal with us."),"tint")
GL=[("القيد المحاسبي","Journal entry","تسجيل عملية مالية بطرفين مدين ودائن متساويين.","Recording a financial event with equal debit and credit sides."),("الذمم المدينة","Accounts receivable","المبالغ المستحقة لك على العملاء.","Amounts customers owe you."),("الذمم الدائنة","Accounts payable","المبالغ المستحقة عليك للموردين.","Amounts you owe suppliers."),("الإقفال","Period close","إغلاق الفترة بعد مراجعتها لمنع التعديل غير الموثّق.","Locking a reviewed period to prevent untraced changes."),("سجل التدقيق","Audit log","سجل زمني لمن فعل ماذا ومتى.","A chronological record of who did what and when."),("الكيان","Entity","شركة أو فرع له بياناته المنفصلة داخل الحساب.","A company or branch with separate data inside an account."),("الدور","Role","مجموعة صلاحيات تُمنح لمستخدم بحسب مهمته.","A set of permissions granted according to a user's job."),("الامتثال","Compliance","الالتزام بالأنظمة واللوائح المنطبقة.","Adherence to applicable laws and regulations."),("حماية الأجور","Wage protection","التزام نظامي بسداد الأجور بطرق موثقة؛ تحقق من التفاصيل رسميًا.","A statutory duty to pay wages through documented channels; verify details officially."),("الفوترة الإلكترونية","E-invoicing","إصدار الفواتير بصيغة رقمية ملزمة؛ قيد الإعداد عندنا.","Issuing invoices in a mandated digital format; in preparation with us.")]
rs+=sec("مسرد المصطلحات","Glossary",''.join(f'<details><summary>{bi(a,b)}</summary><p>{bi(c,d)}</p></details>' for a,b,c,d in GL),cls="alt")
page('resources','الموارد','Resources','مقالات ومسرد مصطلحات لمن يريد أن يفهم قبل أن يقرر.','Articles and a glossary for those who want to understand before deciding.',rs,("solutions","شاهد الحلول","See solutions"),"مقالات ومسرد مصطلحات في المحاسبة والموارد البشرية.")

# ===== الحلول =====
def scen(ta,te,ca,ce,ha,he,ma,me):
    return f'<div class="card"><h3>{bi(ta,te)}</h3><p><b>{bi("التحدي","The challenge")}:</b> {bi(ca,ce)}</p><p style="margin-top:8px"><b>{bi("كيف يساعد مُحكَم","How Mohkam helps")}:</b> {bi(ha,he)}</p><p style="margin-top:8px;color:var(--t2)"><b>{bi("الوحدات","Modules")}:</b> {bi(ma,me)}</p></div>'
so=sec("حلول بحسب حالتك","Solutions by your situation",grid([
 scen("صاحب منشأة صغيرة أو متوسطة","Small-business owner","الأرقام في ملفات متفرقة والقرار يتأخر.","Numbers sit in scattered files and decisions lag.","قيود وفواتير وتقارير ولوحة مؤشرات في مكان واحد، وصلاحيات بسيطة.","Journals, invoices, reports and an indicator dashboard in one place, with simple permissions.","مُحكَم ACC: القيود، الفواتير، لوحات المتابعة","Mohkam ACC: journals, invoices, dashboards"),
 scen("مجموعة شركات","Group of companies","التنقل بين برامج منفصلة وصعوبة الرؤية المجمعة.","Switching between separate tools and no joined-up view.","شركات وكيانات متعددة في حساب واحد مع عزل بيانات كل شركة، وفي ACC منتقي ومبدّل للشركات.","Multiple companies and entities in one account, each isolated; ACC has a company picker and switcher.","الكيانات، الصلاحيات، سجل التدقيق","Entities, permissions, audit log"),
 scen("إدارة مالية","Finance department","إقفال يتأخر ومراجعات تتكرر.","Late closes and repeated reviews.","إقفال منضبط للفترات، رقابة داخلية، منشئ تقارير.","Disciplined period close, internal control and a report builder.","الإقفال، الرقابة الداخلية، التقارير","Close, internal control, reports"),
 scen("إدارة الموارد البشرية","HR department","تواريخ تنتهي دون أن ينتبه أحد وأوراق مبعثرة.","Dates expire unnoticed and papers are scattered.","ملفات موظفين وعقود وإقامات بتنبيهات، وطلبات وموافقات، ومركز خطابات، ومفتش امتثال.","Employee files with alerts, requests and approvals, a letters centre and a compliance inspector.","مُحكَم HR","Mohkam HR"),
 scen("منشأة متنامية","A growing business","تضيف شركات وموظفين وتخشى أن يتعقد النظام.","You add companies and staff and fear the system will sprawl.","نهدف إلى نواة مشتركة وهوية واحدة تسهّل إضافة وحدات لاحقة (مخازن ومشاريع).","We aim for a shared core and single identity that make later modules (warehouses, projects) easier.","النواة المشتركة (جارٍ العمل) والوحدات القادمة","Shared core (in progress) and coming modules")]),("سيناريوهات توضيحية وليست قصص عملاء؛ لا نذكر عملاء قبل أن يكون لنا عملاء فعليون ويأذنوا.","Illustrative scenarios, not customer stories; we name no customers until we have real ones who consent."),"tint")
rows=[("الصلاحيات","Permissions","لا تمييز بين من يعدّل ومن يشاهد","No difference between editing and viewing","أدوار وصلاحيات دقيقة","Roles and fine permissions"),("التتبع","Traceability","يصعب معرفة من غيّر ماذا","Hard to know who changed what","سجل تدقيق","Audit log"),("عدة شركات","Several companies","ملف لكل شركة وخلط محتمل","A file per company, risk of mixing","عزل بين الشركات","Company isolation"),("المواعيد","Deadlines","تعتمد على الذاكرة","Depend on memory","تنبيهات وإشعارات","Alerts and notifications")]
so+=sec("من الجداول إلى منظومة","From spreadsheets to a system",f'<table><tr><th>{bi("الموضوع","Topic")}</th><th>{bi("ملفات متفرقة","Scattered files")}</th><th>{bi("منظومة مُحكَم","The Mohkam system")}</th></tr>'+''.join(f'<tr><td>{bi(a,b)}</td><td>{bi(c,d)}</td><td>{bi(e,f)}</td></tr>' for a,b,c,d,e,f in rows)+'</table>',cls="alt")
page('solutions','الحلول','Solutions','اختر حالتك وانظر كيف يخدمك مُحكَم.','Pick your situation and see how Mohkam serves it.',so,("resources","اقرأ الموارد","Read the resources"),"حلول مُحكَم بحسب حالة منشأتك.")

# ===== صفحتا ACC وHR =====
def grp(a,e,items): return f'<div class="card"><h3>{bi(a,e)}</h3><ul>'+''.join(f'<li>{bi(x,y)}</li>' for x,y in items)+'</ul></div>'
def status_card(na,ne,cls):
    return sec("حالته","Status",f'<div class="card"><p>{st("ok")} {bi("متاح ويُحسَّن باستمرار.","Available and continuously improved.")}</p>{note(na,ne)}</div>',cls=cls)
EX=("سيناريو توضيحي لتصوّر الاستخدام.","An illustrative scenario to picture usage.")
acc=sec("أقسام البرنامج","Program sections",grid([
 grp("الدفاتر والقيود","Ledger and journals",[("قيود يومية وتسويات","Daily and adjusting journals"),("دليل حسابات","Chart of accounts"),("تقارير الأستاذ وميزان المراجعة","Ledger and trial balance reports")]),
 grp("المبيعات والذمم المدينة","Sales and receivables",[("فواتير العملاء","Customer invoices"),("متابعة المستحقات","Following up dues"),("كشف حساب العميل","Customer statements")]),
 grp("المشتريات والذمم الدائنة","Purchases and payables",[("فواتير الموردين","Supplier invoices"),("جدولة المدفوعات","Payment scheduling"),("كشف حساب المورد","Supplier statements")]),
 grp("المخزون الأساسي","Basic inventory",[("حركة الأصناف","Item movements"),("ارتباط المخزون بالقيود","Inventory linked to the ledger")]),
 grp("الضرائب والإقفال","Tax and close",[("تجهيز بيانات الضريبة","Tax data preparation"),("إقفال الفترات","Period close"),("الفوترة الإلكترونية: قيد الإعداد","E-invoicing: in preparation")]),
 grp("التحليل والتقارير","Analysis and reporting",[("لوحات متابعة تنفيذية","Executive dashboards"),("منشئ التقارير","Report builder"),("تصدير","Export")]),
 grp("الرقابة والإدارة","Control and admin",[("الرقابة الداخلية والموافقات","Internal control and approvals"),("11 دورًا افتراضيًا","11 default roles"),("منتقي الشركات ومبدّل في الشريط العلوي","Company picker and top-bar switcher"),("إمكانية تثبيته كتطبيق","Installable as an app"),("النسخ الاحتياطي","Backup")])]),("أكثر من ستين صفحة مرتبة في أقسام واضحة.","60+ pages organised into clear sections."),"tint")
acc+=sec("من داخل البرنامج","Inside the product",SHOT_AD+SHOT_AI+SHOT_AR,cls="alt")
acc+=sec("يوم عمل نموذجي","A typical working day",steps([("صباحًا","Morning","لوحة المتابعة تعرض المستحقات والمدفوعات القريبة.","The dashboard shows dues and upcoming payments."),("أثناء العمل","During the day","فواتير وقيود بصلاحيات كل موظف.","Invoices and journals under each employee's permissions."),("قبل الإغلاق","Before closing","مراجعة الموافقات المعلقة.","Reviewing pending approvals."),("نهاية الشهر","Month end","إقفال الفترة وعرض التقارير.","Closing the period and presenting reports.")]),EX,"alt")
acc+=status_card("الفوترة الإلكترونية (زاتكا) قيد الإعداد، ولن نعلنها متاحة قبل اختبارها واعتمادها.","E-invoicing (ZATCA) is in preparation and will not be announced until tested and approved.","tint")
page('acc','مُحكَم ACC للمحاسبة','Mohkam ACC – Accounting','نظام محاسبة سحابي للمنشآت والمجموعات.','Cloud accounting for companies and groups.',acc,("hr","شاهد مُحكَم HR","See Mohkam HR"),"مُحكَم ACC برنامج محاسبي سحابي: قيود وفواتير وتقارير وضرائب.")
hr=sec("أقسام البرنامج","Program sections",grid([
 grp("ملف الموظف","Employee file",[("بيانات وعقود","Data and contracts"),("الإقامات والمستندات","Residencies and documents")]),
 grp("الأجور","Payroll",[("متابعة الاستحقاقات","Tracking entitlements"),("سجلات الأجور","Payroll records")]),
 grp("الامتثال","Compliance",[("مفتش الامتثال","Compliance inspector"),("تنبيهات الانتهاء","Expiry alerts")]),
 grp("الخدمة الذاتية","Self-service",[("بوابة الموظف","Employee portal"),("طلبات وموافقات","Requests and approvals")]),
 grp("العمليات","Operations",[("مركز العمليات","Operations centre"),("التعاميم","Circulars"),("مركز المستندات","Document centre"),("مركز الخطابات","Letters centre")]),
 grp("الشركة والرقابة","Company and control",[("أوراق وتراخيص الشركة","Company papers and licences"),("الرقابة الداخلية","Internal control"),("أدوار جاهزة للصلاحيات","Ready-made permission roles")])]),("نظام موارد بشرية سحابي مصمم للمنشآت السعودية.","A cloud HR system designed for Saudi establishments."),"tint")
hr+=sec("من داخل البرنامج","Inside the product",SHOT_D+SHOT_P+shot('hr-payroll-m','الرواتب على الجوال','Payroll on mobile','m'),cls="alt")
hr+=sec("يوم عمل نموذجي","A typical working day",steps([("صباحًا","Morning","تنبيهات المستندات التي تقترب من الانتهاء.","Alerts for documents nearing expiry."),("خلال اليوم","During the day","طلبات الموظفين تصل إلى مسار الموافقة.","Employee requests flow into the approval path."),("أسبوعيًا","Weekly","مراجعة جاهزية الامتثال.","Reviewing compliance readiness."),("عند اللزوم","As needed","تعميم على الموظفين من مركز العمليات.","A circular to staff from the operations centre.")]),EX,"alt")
hr+=status_card("لا نذكر نسب التأمينات أو الأحكام النظامية قبل التحقق منها رسميًا.","We state no insurance rates or legal rules before they are officially verified.","tint")
page('hr','مُحكَم HR للموارد البشرية','Mohkam HR – Human Resources','نظام موارد بشرية سحابي للمنشآت السعودية.','Cloud HR for Saudi establishments.',hr,("security","كيف نحمي بياناتك","How we protect your data"),"مُحكَم HR برنامج موارد بشرية سحابي للمنشآت السعودية.")

# ===== الميزات =====
def tbl(rows): return f'<div class="ftab"><div class="frow fh"><div>{bi("الميزة","Feature")}</div><div>{bi("الحالة","Status")}</div><div>{bi("التفصيل","Details")}</div></div>'+''.join(f'<div class="frow"><div class="fa"><b>{bi(a,e)}</b></div><div class="fs">{st(k)}</div><div class="fd">{bi(d,f)}</div></div>' for a,e,k,d,f in rows)+'</div>'
HRF=[("الحضور والانصراف","Attendance","ok","سجلات حضور، ويُحسب التأخير والإضافي ويُعاد حسابهما تلقائيًا عند تغيّر السجلات.","Attendance records; lateness and overtime are computed and recomputed automatically when records change."),
("ربط جهاز البصمة","Biometric device link","part","عبر وسيط (موصّل)، ويحتاج إعدادًا حسب الجهاز.","Through a broker connector; setup depends on the device."),
("الرواتب والبدلات والخصومات","Payroll, allowances, deductions","ok","أساسي وسكن ونقل وبدلات وإضافي، وخصومات التأخير والسلف والجزاءات وحصة الموظف من التأمينات، مع قسيمة راتب.","Basic, housing, transport, allowances and overtime; deductions for lateness, advances, penalties and the employee insurance share; payslips."),
("خصم الغياب من الحضور","Absence deduction from attendance","part","يظهر كاقتراح لتراجعه، ولا يُطبَّق آليًا.","Shown as a suggestion for you to review; not applied automatically."),
("الإجازات","Leave","part","استحقاق سنوي بحسب سنوات الخدمة، مع المستخدم والمعلّق والمتبقي. الاستحقاق الشهري المتراكم غير متاح بعد.","Annual entitlement by years of service, with used, pending and remaining. Monthly accrual is not available yet."),
("بدل الإجازة غير المستخدمة","Unused-leave pay","part","يُحسب ضمن التسوية النهائية.","Calculated within the final settlement."),
("مكافأة نهاية الخدمة","End-of-service award","part","تُحسب آليًا بمعاملات قابلة للضبط وتدخل صافي التسوية النهائية. المعاملات تُراجَع قانونيًا قبل الاعتماد.","Calculated with adjustable parameters and included in the net final settlement. Parameters are subject to legal review."),
("مركز الخطابات","Letters centre","ok","13 نوع خطاب، منها التعريف بالراتب وإخلاء الطرف ونهاية الخدمة، بتنسيق A4.","13 letter types, including salary certificate, clearance and end of service, in A4 layout."),
("مدد / حماية الأجور","Mudad / Wage Protection","exp","ملف CSV أو Excel جاهز للرفع، مع فحص الآيبان والهوية قبل التصدير.","A CSV or Excel file ready for upload, with IBAN and ID validation before export."),
("التأمينات الاجتماعية","Social insurance","exp","ملف CSV أو Excel بوعاء الاشتراك وحصتي الموظف والمنشأة.","A CSV or Excel file with the contribution base and employee and employer shares."),
("قوى","Qiwa","part","مطابقة داخلية للبيانات فقط، دون اتصال بالمنصة.","Internal data matching only, with no connection to the platform."),
("نطاقات","Nitaqat","part","حساب نسبة السعودة وفئتها المتوقعة من حدود يضبطها المالك.","Expected Saudization ratio and band from thresholds the owner sets."),
("الربط المباشر بالمنصات الحكومية","Direct government-platform link","plan","يحتاج اعتمادًا رسميًا. نخطط له بعد الاعتماد.","Requires official approval. Planned after approval."),
("مفتش جاهزية مكتب العمل","Labour-office readiness inspector","ok","يقرأ بياناتك فقط ويرصد الثغرات.","Reads your data only and flags gaps."),
("استيراد وتصدير","Import and export","ok","قوالب Excel وتصدير CSV وExcel، وأرشيف ZIP للشركة مع استعادة.","Excel templates, CSV and Excel export, and a company ZIP archive with restore.")]
ACCF=[("الفواتير","Invoices","ok","إصدار الفاتورة وعرضها وإلغاؤها.","Issue, view and void invoices."),
("الذمم المدينة والدائنة","Receivables and payables","ok","أعمار الديون وكشف حساب الطرف والفواتير المفتوحة.","Aging, party statements and open invoices."),
("المخزون","Inventory","part","أصناف ومتوسط مرجّح ومستودعات وتحويلات وجرد ودفعات وFIFO. غير متاح بعد: استلام البضاعة والمطابقة الثلاثية والباركود ووحدات القياس.","Items, weighted average, warehouses, transfers, counts, batches and FIFO. Not yet: goods receipt, three-way match, barcodes, units of measure."),
("حسابات آلية","Automatic postings","ok","تكلفة المباع، والإهلاك، وإعادة تقييم العملة، وضريبة الاستقطاع، والتكلفة المضافة للمخزون.","Cost of goods sold, depreciation, FX revaluation, withholding tax and landed cost."),
("ضريبة القيمة المضافة","VAT","ok","أسعار وسجل وتقرير.","Rates, register and report."),
("ضريبة الاستقطاع","Withholding tax","ok","تسجيل وسداد وتقرير.","Record, remit and report."),
("الفوترة الإلكترونية (زاتكا)","E-invoicing (ZATCA)","part","تجهيز الفاتورة والتحقق منها ودعم الشهادة على ثلاث بيئات. الإرسال الفعلي معطّل ولم نعلنه متاحًا.","Invoice preparation, validation and certificate support across three environments. Live submission is switched off and not announced."),
("التقارير","Reports","ok","تقارير مالية وتدفق نقدي وقوائم موحّدة.","Financial, cash-flow and consolidated reports."),
("منشئ التقارير والمؤشرات","Report builder and dashboard","ok","منشئ تقارير ولوحة تحكم وموازنة مقابل الفعلي وتصدير Excel.","Report builder, dashboard, budget versus actual and Excel export."),
("استيراد البيانات","Data import","ok","دليل الحسابات والأطراف وكشف البنك، مع مطابقة بنكية آلية.","Chart of accounts, parties and bank statements, with automatic bank matching."),
("تعدد الشركات والكيانات","Multiple companies and entities","ok","منتقي ومبدّل للشركات، وعزل بينها تشمله فحوص آلية، ومطابقة بين الشركات الشقيقة، وقوائم موحدة.","Company picker and switcher, isolation covered by automated tests, inter-company reconciliation and consolidated statements."),
("الأدوار وفصل الواجبات","Roles and segregation of duties","ok","أدوار وصلاحيات وتقرير لفصل الواجبات.","Roles, permissions and a segregation-of-duties report."),
("معايير IFRS","IFRS items","ok","بنود IFRS 16 وIAS 36 وIFRS 18 وحزمة إيضاحات آلية.","IFRS 16, IAS 36 and IFRS 18 items and an automatic notes pack.")]
ft=sec("مفتاح الحالات","Status key",'<div class="legend">'+st("ok")+st("part")+st("exp")+st("plan")+'</div>'+f'<p class="lead" style="margin:0">{bi("نكتب الحالة الحقيقية لكل ميزة. ما هو ملف تصدير نسميه ملف تصدير، وما هو جزئي نسميه جزئيًا.","We write the true status of each feature. A file export is called a file export; partial is called partial.")}</p>',cls="tint")
ft+=sec("مُحكَم HR للموارد البشرية","Mohkam HR – Human Resources",tbl(HRF),cls="alt")+sec("مُحكَم ACC للمحاسبة","Mohkam ACC – Accounting",tbl(ACCF),cls="tint")
ft+='<section class="alt"><div class="w">'+note("هذه الحالات مستخلصة من مراجعة الكود والاختبارات الآلية وتجربة محدودة للنسخة التجريبية، وتُراجَع قبل أي إطلاق تجاري. المخرجات النظامية والمحاسبية (رواتب، تأمينات، ضرائب، نهاية خدمة) مساعدة للمستخدم، وهو مسؤول عن مراجعتها.","These statuses come from code review, automated tests and limited use of the demo, and are re-checked before any commercial launch. Statutory and accounting outputs assist the user, who remains responsible for reviewing them.")+'</div></section>'
BAND=(f'<section class="tint" id="modlink"><div class="w"><h2>{bi("اعرف كل وحدة على حدة","Explore every module")}</h2><p class="lead">{bi("لكل وحدة في ACC وHR صفحة: ما تفعله وحالتها الفعلية وما لم يكتمل.","A page for each ACC and HR module: what it does, its actual status and what is not finished.")}</p>'
      f'<p><a class="btn d" href="modules.html" style="margin:0">{bi("تصفّح الوحدات","Browse modules")} ←</a> <a class="btn t" href="cases.html">{bi("سيناريوهات توضيحية","Illustrative scenarios")}</a></p></div></section>')
ft+=sec("العمل والاعتمادات","Work and approvals",'<p><a class="btn t" style="margin:0" href="workflow.html">'+bi("كيف يسير الطلب حتى الاعتماد","How a request reaches approval")+'</a></p>',cls="alt")
page('features','الميزات','Features','الميزات الحقيقية لكل برنامج بحالتها الفعلية.','The real features of each product, with their actual status.',ft+BAND,("integrations","الربط والتوسع","Integrations"),"ميزات مُحكَم ACC وHR بحالة كل ميزة: متاح أو جزئي أو تصدير ملفات أو مخطط.")

# ===== العمل والاعتمادات: ما ثبت فعلًا، وكل بند بحالته =====
WF_ACC=[("الطلبات والموافقات","Requests and approvals","ok","تعرّف أنواع الطلبات بنفسك، ثم مراجعة واعتماد يُنشأ معه القيد تلقائيًا، ثم تسجيل الصرف، مع تصدير القائمة.","You define the request types; review and approval create the journal entry automatically, then payment is recorded. The list can be exported."),
("بوابة المستخدم «بوابتي»","My portal","ok","مدخل الخدمة الذاتية للمستخدم داخل البرنامج.","The user's self-service entry inside the software."),
("التبديل بين الشركات دون خروج","Switch company without signing out","ok","من الشريط العلوي، حسب الشركات المصرّح بها.","From the top bar, within the companies you are allowed to see."),
("نموذج طلب للطباعة","Printable request form","ok","لمن يحتاج ورقة موقعة.","For cases that still need a signed paper."),
("قبول الاتفاقية إلكترونيًا","Electronic acceptance of the agreement","ok","يقبلها ممثل المنشأة المخوّل داخل البرنامج. الصياغة مسودة.","Accepted inside the software by the authorised representative. The wording is a draft.")]
WF_HR=[("طلبات وموافقات الموظفين","Employee requests and approvals","part","طلبات مثل الإجازة برفض تلقائي عند التداخل أو تجاوز الرصيد. مسار الإجازات ما زال يُستكمل.","Requests such as leave, rejected automatically on overlap or insufficient balance. The leave flow is still being completed."),
("اعتماد مسير الرواتب","Payroll approval","ok","بعد الاعتماد يُقفل السجل.","The record is locked after approval."),
("مركز الخطابات","Letters centre","ok","13 نوع خطاب بتنسيق A4 للطباعة.","13 letter types in A4 for printing.")]
WF_BOTH=[("نقل قيد الرواتب من HR إلى ACC","Payroll entry from HR to ACC","exp","ملف CSV يُصدَّر من HR ويُستورد في ACC، وليس ربطًا مباشرًا.","A CSV file exported from HR and imported into ACC; not a direct link."),
("دخول واحد للبرنامجين","One sign-in for both products","plan","حاليًا لكل برنامج دخوله المستقل.","Today each product has its own sign-in."),
("صندوق اعتمادات واحد للبرنامجين","One approvals inbox for both","plan","حاليًا يعتمد كل برنامج طلباته داخله.","Today each product approves its own requests.")]
wf=sec("الفكرة","The idea",f'<p class="lead" style="margin:0">{bi("هدفنا أن ينجز كل مستخدم عمله حسب صلاحيته بأقل ورق واعتمادات واضحة. هذه الصفحة تبيّن ما يعمل اليوم وما لم يكتمل.","Our aim is that each user does their work within their permissions, with less paper and clear approvals. This page shows what works today and what is not finished.")}</p><div class="legend">'+st("ok")+st("part")+st("exp")+st("plan")+'</div>',cls="tint")
wf+=sec("مُحكَم ACC","Mohkam ACC",tbl(WF_ACC),cls="alt")+sec("مُحكَم HR","Mohkam HR",tbl(WF_HR),cls="tint")+sec("بين البرنامجين","Between the two products",tbl(WF_BOTH),cls="alt")
page('workflow','العمل والاعتمادات','Work and approvals','من الطلب إلى الاعتماد، بحالة كل خطوة.','From request to approval, with the status of each step.',wf,("order","اطلب / اشترك","Order"),"الطلبات والاعتمادات في مُحكَم ACC وHR: المتاح والجزئي والمخطط.")

# ===== الربط =====
def pcard(a,e,k): return f'<div class="card"><p>{bi(a,e)} {st(k)}</p></div>'
it=sec("اليوم: ما يعمل فعلًا","Today: what works now",grid([card("⇩","استيراد","Import","قوالب Excel، وكشوف البنك، ودليل الحسابات، والأطراف.","Excel templates, bank statements, chart of accounts and parties."),card("⇧","تصدير","Export","CSV وExcel، وملفات جاهزة لمدد والتأمينات، وأرشيف ZIP للشركة.","CSV and Excel, files ready for Mudad and insurance, and a company ZIP archive."),card("⇄","قيد الرواتب","Payroll journal","HR يصدّر قيدًا متوازنًا بصيغة CSV يربطه المحاسب بدليل حساباته.","HR exports a balanced CSV journal that the accountant maps to the chart of accounts."),card("⚷","استقبال قيود خارجية","External journals","ACC يستقبل قيودًا من نظام خارجي عبر مفتاح.","ACC accepts journals from an external system through a key.")]),("نكتب هنا ما هو قائم فعلًا، دون وعود.","Here we write only what exists today, without promises."),"tint")
it+=sec("الربط بين برامجنا","Linking our own products",pcard("ربط مُحكَم HR بمُحكَم ACC لقيد الرواتب مباشرة، ثم المخازن والمشاريع لاحقًا، هو الاتجاه القادم. اليوم يتم عبر ملف، والربط المباشر ليس متاحًا بعد.","Linking Mohkam HR to Mohkam ACC for direct payroll posting, and later Warehouses and Projects, is the direction. Today it works through a file; direct linking is not available yet.","plan"),cls="alt")
it+=sec("الربط بالمنصات الحكومية","Government platforms",pcard("اليوم نصدّر ملفات جاهزة (مدد/حماية الأجور والتأمينات)، وتُرفع على المنصة. الربط المباشر يحتاج اعتمادًا رسميًا من الجهات، ونخطط له بعد الاعتماد.","Today we export ready-made files (Mudad/Wage Protection and insurance) that you upload. Direct integration needs official approval and is planned after approval.","exp"),cls="tint")
it+=sec("واجهة برمجية وربط مخصص","APIs and custom integration",pcard("في ACC واجهة بمفتاح محدودة العمليات حاليًا. الواجهة العامة الموثّقة وwebhooks وSSO مخططة. الربط المخصص مع نظام آخر نبحثه معك عند التعاقد.","ACC has a key-based API with limited operations today. A documented public API, webhooks and SSO are planned. Custom links are scoped with you at contracting.","part"),cls="alt")
page('integrations','الربط والتوسع','Integrations & Expansion','ما نربطه اليوم، وما نبنيه غدًا.','What we connect today and what we build next.',it,("features","شاهد الميزات","See the features"),"الربط والتوسع في مُحكَم: استيراد وتصدير وملف قيد الرواتب وواجهات برمجية.")

# ===== صفحات الوحدات =====
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'modules.py'),encoding='utf-8').read())

# ===== الرئيسية =====
FIX['index']+=[("نبني بمعايير عالمية:","نطمح إلى معايير عالمية:"),("We build to global standards:","We aim for global standards:")]
h=fix('index',V5['index'])
h=h.replace(MOCK_HR, '<div>'+SHOT_D+'</div>')
h=h.replace(MOCK_ACC, '<div>'+SHOT_AD+'</div>')
FIX2=[("الرسوم أعلاه تصوّر توضيحي وليست لقطات من البرنامجين.","الصورتان لقطتان من البرنامجين ببيانات تجريبية."),("The visuals above are illustrations, not screenshots of the products.","Both images are product screenshots with sample data.")]
for o,n in FIX2:
    assert o in h, o; h=h.replace(o,n)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'legal.py'),encoding='utf-8').read())
HL=sec("ما يميّزنا فعلًا","What genuinely sets us apart",grid([card("⛨","عزل تشمله الفحوص","Tested isolation","عزل بين الشركات يشمله فحص هجومي آلي (ACC).","Company isolation covered by an automated attack-style sweep (ACC)."),card("∑","حسابات آلية","Automatic postings","تكلفة المباع والإهلاك وإعادة تقييم العملة وضريبة الاستقطاع (ACC).","COGS, depreciation, FX revaluation and withholding tax (ACC)."),card("⏱","رواتب لحظية","Instant payroll","الرواتب والبدلات والخصومات تُحسب لحظيًا (HR).","Payroll, allowances and deductions computed instantly (HR)."),card("⇧","ملفات جاهزة للمنصات","Platform-ready files","ملفات تصدير لمدد والتأمينات مع فحص الآيبان والهوية (HR).","Export files for Mudad and insurance with IBAN and ID checks (HR)."),card("∞","IFRS وإيضاحات","IFRS and notes","بنود IFRS 16 وIAS 36 وIFRS 18 وحزمة إيضاحات آلية (ACC).","IFRS 16, IAS 36 and IFRS 18 items and an automatic notes pack (ACC)."),card("✉","مركز الخطابات","Letters centre","13 نوع خطاب للموظفين بتنسيق A4 (HR).","13 employee letter types in A4 layout (HR).")]),("انظر صفحة الميزات للحالة الفعلية لكل ميزة.","See the Features page for the actual status of each feature."),"alt")
i=h.rfind('<section',0,h.index('لماذا مُحكَم؟')); h=h[:i]+HL+h[i:]
PROM=sec("وعودنا… وحدودها","Our promises – and their limits",grid([card("✔","نقول لك الحقيقة","We tell you the truth","لكل ميزة حالة معلنة: متاح، جزئي، تصدير ملفات، أو مخطط له. لا نبيع وعودًا.","Every feature carries a declared status: available, partial, file export or planned. We do not sell promises."),card("🔒","بياناتك لك وحدك","Your data stays yours","عزل بين الشركات تشمله فحوص آلية، وصلاحيات بأدوار جاهزة.","Isolation between companies is covered by automated tests, with ready roles."),card("⚖","نلتزم قبل أن ننتشر","Compliance before scale","لن نبدأ الانتشار قبل اكتمال الجانب النظامي والتراخيص.","We will not scale before the legal and licensing side is complete.")]),("هذا ما نلتزم به اليوم، ويُراجَع مع كل إصدار.","This is what we commit to today, reviewed with every release."),"alt")
THREE=sec("ابدأ في ثلاث خطوات","Start in three steps",grid([card("1","اطلب عرضًا","Request a demo","أرسل طلبك من «اطلب / اشترك» أو عبر واتساب، واذكر حجم منشأتك واحتياجك.","Use the Order page or WhatsApp and tell us your company size and needs."),card("2","نجهّز بيئتك","We prepare your setup","شركاتك ومستخدموك وصلاحياتهم، ثم استيراد بياناتك الحالية.","Your companies, users and permissions, then import of your existing data."),card("3","ابدأ العمل","Go live","تبدأ العمل، ونواصل تحسين البرنامج.","Start working while we keep improving the software.")]),("تفاصيل الأسعار تُعلن عند الإطلاق الرسمي.","Pricing is announced at official launch."))
i=h.index('<section class="ny">'); h=h[:i]+PROM+THREE+BAND+h[i:]
write('index', chrome(h,'index'))

# ===== الأصول =====
import shutil
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','shots','*.jpg')): shutil.copy(f, OUT)
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','media','*')): shutil.copy(f, OUT)
CSS=open(f'{SRC}/style.css',encoding='utf-8').read()+'\n'+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.css'),encoding='utf-8').read()
open(f'{OUT}/style.css','w',encoding='utf-8').write(CSS)
js=open(f'{SRC}/app.js',encoding='utf-8').read()
for old,new in (("ونسجل كل عملية في سجل تدقيق","ونسجل العمليات الحساسة"),("log every action in an audit log","log sensitive actions")):
    if old in js: js=js.replace(old,new)
    else: print('MISSING FIX app.js',old)
js+=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'i18n.js'),encoding='utf-8').read()
for old,new in (("var t='مرحبًا مُحكَم، أنا '+g('n')+' من '+g('c')+'. أرغب في: '+g('p')+'. '+g('m');","var t=document.documentElement.lang==='en'?'Hello Mohkam, I am '+g('n')+' from '+g('c')+'. I am interested in: '+f.elements.p.options[f.elements.p.selectedIndex].textContent+'. '+g('m'):'مرحبًا مُحكَم، أنا '+g('n')+' من '+g('c')+'. أرغب في: '+g('p')+'. '+g('m');"),):
    assert old in js, old[:30]; js=js.replace(old,new)
open(f'{OUT}/app.js','w',encoding='utf-8').write(js)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'selfserve.py'),encoding='utf-8').read())
_priv = os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','private','checkout.py')  # خارج المستودع العام
if os.path.exists(_priv): exec(open(_priv,encoding='utf-8').read())
page('checkout-test','البيع الإلكتروني','Online sales','لم يُفتح بعد.','Not open yet.', '<section class="tint"><div class="w">' + note("البيع الإلكتروني لم يُفتح بعد. لتسجيل رغبتك استخدم صفحة «اطلب / اشترك».","Online sales are not open yet. To register your interest use the Order page.") + '</div></section>', ("order","اطلب / اشترك","Order"), "البيع الإلكتروني لم يُفتح بعد.")
_h = open(f'{OUT}/checkout-test.html', encoding='utf-8').read()
open(f'{OUT}/checkout-test.html', 'w', encoding='utf-8').write(_h.replace('</head>', '<meta name="robots" content="noindex,nofollow"></head>', 1))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'official.py'),encoding='utf-8').read())
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{os.path.basename(f)}</loc></url>' for f in sorted(glob.glob(f'{OUT}/*.html')) if os.path.basename(f) not in ('404.html','pay-test.html','checkout-test.html'))+'</urlset>')
print(len(glob.glob(f'{OUT}/*.html')),'pages')

# ترتيب العناوين لقارئات الشاشة: aria-level فقط، بلا تغيير في الوسوم أو الشكل
def _levels(h):
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', h, flags=re.S)
    prev = [0]
    def one(m):
        raw = int(m.group(1))
        lv = min(raw, prev[0] + 1) if prev[0] else raw
        prev[0] = lv
        return m.group(0) if lv == raw else f'<h{raw} aria-level="{lv}"{m.group(2)}>'
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'<h([1-6])(?![\w-])([^>]*)>', one, parts[i])
    return ''.join(parts)
for _f in glob.glob(f'{OUT}/*.html'):
    _h = open(_f, encoding='utf-8').read()
    open(_f, 'w', encoding='utf-8').write(_levels(_h))

# الجوال: تحميل صور أغلفة الفيديو عند ظهورها فقط (يشمل نسخة اللغة المخفية)، وتوسيع مساحة لمس زر اللغة دون تغيير شكله
for _f in glob.glob(f'{OUT}/*.html'):
    _h = open(_f, encoding='utf-8').read()
    if ' poster="' in _h:
        open(_f, 'w', encoding='utf-8').write(re.sub(r'(<video\b[^>]*?) poster="', r'\1 data-poster="', _h))
open(f'{OUT}/app.js', 'a', encoding='utf-8').write('''
;(function(){var v=document.querySelectorAll('video[data-poster]');
function set(e){e.setAttribute('poster',e.getAttribute('data-poster'))}
if(!('IntersectionObserver' in window)){v.forEach(set);return}
var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){set(x.target);o.unobserve(x.target)}})},{rootMargin:'300px'});
v.forEach(function(e){o.observe(e)})})();
''')
open(f'{OUT}/style.css', 'a', encoding='utf-8').write('\n.lang{position:relative;z-index:2}.lang::before{content:"";position:absolute;inset:-8px -4px}\n')

# محركات البحث: اسم المنتج في عناوين صفحات الوحدات (يمنع التكرار)، ولاحقة قصيرة للعناوين الأطول من 60 حرفًا
for _f in glob.glob(f'{OUT}/*.html'):
    _m = re.match(r'(acc|hr)-', os.path.basename(_f))
    _h = open(_f, encoding='utf-8').read()
    _t = re.search(r'<title data-ar-title="([^"]*)" data-en-title="([^"]*)">[^<]*</title>', _h)
    if not _t: continue
    new = []
    for v, brand in ((_t[1], 'مُحكَم'), (_t[2], 'Mohkam')):
        name, sep, tail = v.partition(' | ')
        if _m: name += ' — ' + _m[1].upper()
        full = name + sep + tail
        new.append(name + ' | ' + brand if sep and len(full) > 60 else full)
    _h = _h.replace(_t[0], f'<title data-ar-title="{new[0]}" data-en-title="{new[1]}">{new[0]}</title>')
    _h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + new[0], _h, count=1)
    open(_f, 'w', encoding='utf-8').write(_h)

# خريطة الموقع: lastmod = تاريخ آخر commit للصفحة إن لم تتغير، وإلا تاريخ البناء
import subprocess, datetime
_root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
def _git(*a): return subprocess.run(['git', '-C', _root, *a], capture_output=True).stdout
def _lastmod(m):
    name = m[1] or 'index.html'
    new = open(f'{OUT}/{name}', 'rb').read()
    day = _git('log', '-1', '--format=%cs', '--', name).decode().strip() if _git('show', f'HEAD:{name}') == new else ''
    return f'{m[0][:-len("</loc>")]}</loc><lastmod>{day or datetime.date.today().isoformat()}</lastmod>'
_sm = open(f'{OUT}/sitemap.xml', encoding='utf-8').read()
_sm = re.sub(r'<loc>' + re.escape(BASE) + r'([^<]*)</loc>', _lastmod, _sm)
open(f'{OUT}/sitemap.xml', 'w', encoding='utf-8').write(_sm)
