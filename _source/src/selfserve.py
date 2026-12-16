# الخدمة الذاتية: «اطلب / اشترك»، مركز المساعدة، وصفحة تجربة الدفع (وضع تجريبي فقط). يُنفَّذ من build.py قبل official.py
# الطلبات تُرسل إلى دالة واحدة في قاعدة ACC (site_request_submit) وتظهر للمالك في لوحة البائع. المفتاح publishable عام ومخصص للمتصفح.
API_URL = 'https://mltyzkaxfdkbqcfxbrkv.supabase.co/rest/v1/rpc/site_request_submit'
API_KEY = 'sb_publishable_7VlBCqOaVLHgmyD4qh2TVw_K0YyZGoJ'

def radio(name, val, a, e, checked=False):
    return f'<label class="opt"><input type="radio" name="{name}" value="{val}"{" checked" if checked else ""}> {bi(a,e)}</label>'
def field(idn, a, e, ctrl):
    return f'<div class="fld"><label for="{idn}">{bi(a,e)}</label>{ctrl}</div>'

PLAN_OPTS = ''.join(opt(v,a,e) for v,a,e in (("undecided","لم أحدد بعد","Not sure yet"),("basic","أساسي","Basic"),("advanced","متقدم","Advanced"),("premium","بريميوم","Premium"),("ultra","ألترا","Ultra")))
COUNTRIES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'countries.json'),encoding='utf-8'))
_FIRST = ['SA','AE','KW','QA','BH','OM','EG','JO']
def country_select(idn):
    rows = sorted(COUNTRIES, key=lambda r: (0,_FIRST.index(r[0])) if r[0] in _FIRST else (1,r[2]))
    return f'<select id="{idn}" name="country" autocomplete="country">' + ''.join(opt(c,a,e,f' data-dial="{d}"'+(' selected' if c=='SA' else '')) for c,a,e,d in rows) + '</select>'
INTL_NOTE = bi("البرنامجان مصممان للسعودية. خارجها لا ندّعي توافقًا مع الضرائب أو الرواتب أو الأنظمة في بلدك، وتبقى الإعدادات ومراجعتها مسؤوليتك مع مختصك.","Both products are designed for Saudi Arabia. Elsewhere we do not claim compliance with your country's tax, payroll or legal rules; settings and their review remain with you and your adviser.")
form = ('<form class="form order" id="orderForm" novalidate>'
 f'<fieldset><legend>{bi("المنتج","Product")}</legend>{radio("product","acc","مُحكَم ACC للمحاسبة","Mohkam ACC",True)}{radio("product","hr","مُحكَم HR للموارد البشرية","Mohkam HR")}{radio("product","both","الاثنان","Both")}</fieldset>'
 f'<fieldset><legend>{bi("نوع الطلب","Request type")}</legend>{radio("kind","demo","عرض تجريبي (ديمو)","Demo",True)}{radio("kind","subscribe","اشتراك","Subscription")}</fieldset>'
 '<div class="note" id="payNote" hidden>' + bi("لا دفع الآن ولا نطلب بيانات بطاقة. الأسعار لم تُعلن بعد، ولا يُحصَّل أي مبلغ قبل اكتمال الوضع النظامي للكيان. نسجل رغبتك ونتواصل معك.","No payment now and we do not ask for card details. Prices are not announced yet, and nothing is charged before the legal entity is complete. We record your interest and contact you.") + '</div>'
 + '<div class="note" id="demoNote">' + bi("للديمو: اختر الباقة واكتب بريدك. نسخة ديمو واحدة لكل بريد ولكل جوال.","For a demo: choose a plan and enter your email. One demo per email address and per mobile number.") + '</div>'
 + field("f-plan","الباقة","Plan",f'<select id="f-plan" name="plan">{PLAN_OPTS}</select>')
 + field("f-users","عدد المستخدمين","Number of users",'<input id="f-users" name="users" type="number" min="1" max="5000" value="3" required inputmode="numeric">')
 + field("f-name","اسمك","Your name",'<input id="f-name" name="name" required minlength="2" maxlength="80" autocomplete="name">')
 + field("f-company","اسم المنشأة","Company name",'<input id="f-company" name="company" required minlength="2" maxlength="120" autocomplete="organization">')
 + field("f-country","الدولة","Country",country_select("f-country"))
 + '<div class="note" id="intlNote" hidden>' + INTL_NOTE + '</div>'
 + field("f-phone","رقم الجوال (مع مفتاح الدولة)","Mobile (with country code)",'<input id="f-phone" name="phone" type="tel" required maxlength="20" autocomplete="tel" dir="ltr" placeholder="+9665XXXXXXXX">')
 + field("f-email","البريد الإلكتروني (مطلوب للديمو)","Email (required for a demo)",'<input id="f-email" name="email" type="email" maxlength="120" autocomplete="email" dir="ltr">')
 + field("f-lang","لغة التواصل","Preferred language",'<select id="f-lang" name="lang"><option value="ar">العربية</option><option value="en">English</option></select>')
 + field("f-note","ملاحظات (اختياري)","Notes (optional)",'<textarea id="f-note" name="note" rows="3" maxlength="1000"></textarea>')
 + '<div class="hp" aria-hidden="true"><label>Website<input name="hp" tabindex="-1" autocomplete="off"></label></div>'
 + f'<label class="opt consent"><input type="checkbox" name="consent" required> <span>{bi("أوافق على حفظ هذه البيانات للتواصل معي بشأن طلبي، وفق","I agree that these details are stored so I can be contacted about my request, as described in the")} <a href="privacy.html">{bi("سياسة الخصوصية (مسودة)","Privacy policy (draft)")}</a>.</span></label>'
 + f'<button class="btn t" type="submit">{bi("أرسل الطلب","Send request")}</button>'
 + '<div id="orderMsg" class="msg" role="status" aria-live="polite"></div></form>')

INTL_JS = '<script>'+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'intl.js'),encoding='utf-8').read()+'</script>'
ORDER_JS = """<script>
(function(){
var URL_=%r,KEY=%r,f=document.getElementById('orderForm'),m=document.getElementById('orderMsg'),pn=document.getElementById('payNote');
function en(){return document.documentElement.lang==='en'}
function t(a,e){return en()?e:a}
var q=new URLSearchParams(location.search);
['product','kind'].forEach(function(n){var v=q.get(n);if(v){var r=f.querySelector('input[name="'+n+'"][value="'+v.replace(/[^a-z]/g,'')+'"]');if(r)r.checked=true}});
var p=q.get('plan');if(p&&f.elements.plan.querySelector('option[value="'+p.replace(/[^a-z]/g,'')+'"]'))f.elements.plan.value=p;
function pay(){var demo=f.elements.kind.value==='demo';pn.hidden=demo;document.getElementById('demoNote').hidden=!demo;f.elements.email.required=demo}
f.addEventListener('change',pay);pay();
function lg(){f.elements.lang.value=en()?'en':'ar'}
new MutationObserver(lg).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});lg();
var intl=mkIntl(f.elements.country,f.elements.phone,document.getElementById('intlNote'));
function say(text,cls){m.className='msg '+cls;m.textContent=text}
function fallback(d,why){
 var sj=t('طلب من الموقع','Website request');
 var s=[sj,t('المنتج','Product')+': '+d.product,t('النوع','Type')+': '+d.kind,t('الباقة','Plan')+': '+d.plan,t('المستخدمون','Users')+': '+d.users,t('الاسم','Name')+': '+d.name,t('المنشأة','Company')+': '+d.company,t('الدولة','Country')+': '+d.country,t('الجوال','Mobile')+': '+d.phone].concat(d.email?[t('البريد','Email')+': '+d.email]:[],d.typed?[t('ملاحظات','Notes')+': '+d.typed]:[]).join('\\n');
 say((why?why+' ':'')+t('لم يُسجَّل الطلب آليًا. أرسله لنا بضغطة واحدة:','The request was not recorded automatically. Send it to us in one tap:'),'err');
 var w=document.createElement('a');w.className='btn t';w.target='_blank';w.rel='noopener';w.href='https://wa.me/966550221850?text='+encodeURIComponent(s);w.textContent=t('أرسل عبر واتساب','Send via WhatsApp');
 var e=document.createElement('a');e.className='btn';e.href='mailto:sales@mohkamerp.com?subject='+encodeURIComponent(sj)+'&body='+encodeURIComponent(s);e.textContent=t('أرسل بالبريد','Send by email');
 m.appendChild(document.createElement('br'));m.appendChild(w);m.appendChild(e);
}
f.addEventListener('submit',function(ev){
 ev.preventDefault();
 var g=function(n){return (f.elements[n].value||'').trim()};
 var d={product:g('product'),kind:g('kind'),plan:g('plan'),users:parseInt(g('users'),10),name:g('name'),company:g('company'),country:g('country'),phone:mkPhone(g('phone')),email:g('email'),typed:g('note'),lang:g('lang'),consent:f.elements.consent.checked,hp:g('hp')};
 d.note=d.typed;
 var bad=null;
 if(!(d.users>=1&&d.users<=5000))bad=['users',t('أدخل عدد مستخدمين بين 1 و5000.','Enter a number of users between 1 and 5000.')];
 else if(d.kind==='demo'&&d.plan==='undecided')bad=['plan',t('اختر الباقة التي تريد تجربتها.','Choose the plan you want to try.')];
 else if(d.kind==='demo'&&!d.email)bad=['email',t('اكتب بريدك، فهو مطلوب للديمو.','Enter your email; it is required for a demo.')];
 else if(d.name.length<2)bad=['name',t('اكتب اسمك.','Enter your name.')];
 else if(d.company.length<2)bad=['company',t('اكتب اسم المنشأة.','Enter the company name.')];
 else if(!intl.ok(d.phone))bad=['phone',t('اكتب رقم الجوال مع مفتاح الدولة، مثل +','Enter the mobile number with its country code, e.g. +')+intl.dial()+'…'];
 else if(d.email&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email))bad=['email',t('البريد غير صحيح.','The email is not valid.')];
 else if(!d.consent)bad=['consent',t('يلزم الموافقة على حفظ البيانات.','Please agree to storing the details.')];
 if(bad){say(bad[1],'err');f.elements[bad[0]].focus();return}
 var b=f.querySelector('button[type=submit]');b.disabled=true;say(t('جارٍ الإرسال…','Sending…'),'');
 var c=new AbortController(),to=setTimeout(function(){c.abort()},12000);
 var send=Object.assign({},d);delete send.typed;
 fetch(URL_,{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json'},body:JSON.stringify({p:send}),signal:c.signal})
 .then(function(r){return r.json().then(function(j){return {s:r.status,j:j}})})
 .then(function(x){clearTimeout(to);b.disabled=false;
  if(x.s===200&&x.j&&x.j.ok){say(t('وصل طلبك. رقم الطلب: ','Request received. Reference: ')+(x.j.ref||'-')+t('. سنتواصل معك بعد مراجعته.','. We will contact you after reviewing it.'),'ok');f.reset();pay();intl.sync();lg();return}
  fallback(d,x.j&&x.j.code==='P0001'&&!en()?x.j.message:'');})
 .catch(function(){clearTimeout(to);b.disabled=false;fallback(d,'')});
});
})();
</script>""" % (API_URL, API_KEY)

obody = ('<section class="tint"><div class="w">' + form + '</div></section>'
 + sec("ماذا يحدث بعد الإرسال","What happens next", steps([("نستلم الطلب","We receive it","يظهر لدينا للمراجعة.","It appears for our review."),("نراجعه","We review it","قد نتصل بك لتوضيح الاحتياج.","We may contact you to clarify your needs."),("ديمو أو متابعة","Demo or follow-up","للديمو نرسل لك رابطًا ببيانات تجريبية. وللاشتراك نتفق معك على التفاصيل.","For a demo we send you a link with sample data. For a subscription we agree the details with you.")]), cls="alt")
 + INTL_JS + ORDER_JS)
page('order','اطلب / اشترك','Order','اختر المنتج والباقة وأرسل طلبك. لا دفع الآن.','Choose a product and plan and send your request. No payment now.', obody, ("help","مركز المساعدة","Help centre"), "اطلب عرضًا تجريبيًا أو سجّل رغبتك في الاشتراك في مُحكَم ACC أو HR.")

# ----- مركز المساعدة (الإجابات من دليل البرنامجين وأسئلتهما الداخلية) -----
HELP = [
("البداية والدخول","Getting started and sign-in",[
 ("كيف أجرّب البرنامج؟","How do I try the software?","أرسل طلب ديمو من صفحة «اطلب / اشترك». الديمو ببيانات تجريبية، فلا تُدخل فيه بيانات حقيقية.","Send a demo request from the Order page. The demo uses sample data, so do not enter real data."),
 ("كيف أدخل إلى شركتي؟","How do I sign in to my company?","اكتب رمز الشركة ثم اسم المستخدم وكلمة المرور. إن لم تعرف الرمز فاسأل مدير النظام في شركتك.","Enter the company code, then your username and password. If you do not know the code, ask your system administrator."),
 ("لا أستطيع الدخول","I cannot sign in","تأكد من رمز الشركة واسم الدخول ولغة لوحة المفاتيح وزر Caps Lock، ثم حدّث الصفحة. إن بقيت المشكلة فاطلب من مدير النظام إعادة تعيين كلمة المرور.","Check the company code, username, keyboard language and Caps Lock, then refresh the page. If it persists, ask your system administrator to reset the password."),
 ("نسيت كلمة المرور","I forgot my password","اطلب من مالك الحساب أو مدير النظام في شركتك إعادة تعيينها.","Ask your account owner or system administrator to reset it."),
 ("ما شروط كلمة المرور؟","What are the password rules?","ثمانية أحرف فأكثر، وتجمع بين حروف وأرقام.","At least eight characters, with both letters and numbers."),
 ("كيف أثبّته على جوالي؟","How do I install it on my phone?","افتح البرنامج في متصفح الجوال ثم اختر «إضافة إلى الشاشة الرئيسية» أو زر «تثبيت التطبيق».","Open it in your phone browser, then choose Add to Home Screen or the Install app button."),
 ("كيف أغيّر اللغة؟","How do I change the language?","من زر English / العربية أعلى الشاشة.","Use the English / العربية button at the top of the screen.")]),
("مُحكَم ACC: خطواتك الأولى","Mohkam ACC: first steps",[
 ("من أين أبدأ؟","Where do I start?","بالترتيب: أضف الكيانات (الشركات)، ثم ابنِ دليل الحسابات من قالب أو من Excel، ثم اربط الحسابات الأساسية، ثم حدّد سياسة الاعتماد والمرفقات، ثم أنشئ المستخدمين، ثم أدخل الأرصدة الافتتاحية.","In order: add your entities, build the chart of accounts from a template or Excel, map the core accounts, set the approval and attachment policy, create users, then enter opening balances."),
 ("لماذا لا تصدر الفاتورة؟","Why can I not issue an invoice?","تأكد من ربط الحسابات الأساسية (العملاء والنقدية وضريبة القيمة المضافة وغيرها). بدونها لا تُصدر الفواتير.","Check that the core accounts (receivables, cash, VAT and others) are mapped. Invoices cannot be issued without them."),
 ("كيف أصحح قيدًا مرحّلًا؟","How do I correct a posted entry?","المرحَّل لا يُعدَّل: اعكسه بقيد عكسي أو أصدر إشعارًا دائنًا، ثم سجّل الصحيح.","A posted entry is not edited: reverse it or issue a credit note, then record the correct one."),
 ("ما خطوات الإقفال الشهري؟","What are the month-end steps?","استكمل المرفقات الناقصة، ثم المطابقة البنكية، ثم الإهلاك، ثم عالج استثناءات الضوابط، ثم تأكد من توازن ميزان المراجعة، ثم أغلق الفترة.","Complete missing attachments, reconcile the bank, run depreciation, handle control exceptions, confirm the trial balance balances, then close the period.")]),
("مُحكَم HR: أكثر الأسئلة","Mohkam HR: common questions",[
 ("كيف أضيف موظفين دفعة واحدة؟","How do I add many employees at once?","من «الاستيراد والتصدير» نزّل القالب واملأه ثم ارفعه. تظهر الأخطاء قبل الحفظ لتصححها.","From Import and export, download the template, fill it and upload it. Errors are shown before saving."),
 ("كيف أصدر مسير الرواتب؟","How do I run payroll?","من «مسير الرواتب» أنشئ قيود الشهر من الحضور والسلف، وراجع التنبيهات، ثم «اعتماد الصرف». بعد الاعتماد يُقفل السجل.","In Payroll run, create the month's entries from attendance and loans, review the alerts, then approve. The record is locked after approval."),
 ("لماذا رُفض طلب الإجازة تلقائيًا؟","Why was a leave request rejected automatically?","لأنه تداخل مع إجازة أخرى أو تجاوز الرصيد. تظهر رسالة بالسبب؛ عدّل التواريخ وأعد التقديم.","It overlaps another leave or exceeds the balance. The message gives the reason; change the dates and resubmit."),
 ("لا أرى وحدة معينة","I cannot see a module","صلاحيتك أو باقة شركتك لا تشملها؛ اسأل مالك الحساب.","Your role or your company's plan does not include it; ask the account owner.")]),
("بياناتك والدعم","Your data and support",[
 ("كيف آخذ نسخة من بياناتي؟","How do I take a copy of my data?","في HR نزّل نسخة كاملة من «النسخ الاحتياطي»، واحتفظ بها دوريًا.","In HR, download a full copy from Backup and keep it regularly."),
 ("الصفحة لا تعمل أو بطيئة","The page is slow or not working","حدّث الصفحة (Ctrl+Shift+R) وتأكد من الاتصال. إن استمرت المشكلة راسلنا بلقطة شاشة دون كلمات مرور أو بيانات موظفين.","Refresh the page (Ctrl+Shift+R) and check your connection. If it continues, send us a screenshot without passwords or employee data."),
 ("كيف أقدّم شكوى أو أبلّغ عن مشكلة؟","How do I complain or report a problem?","من صفحة «تقديم شكوى»: تُسجَّل رسالتك وتأخذ رقمًا مرجعيًا. لا ترسل كلمة المرور أبدًا.","Use the Submit a complaint page: your message is recorded and you get a reference number. Never send your password."),
 ("هل أستطيع طلب ديمو ثانٍ؟","Can I request a second demo?","نسخة ديمو واحدة لكل بريد ولكل جوال.","One demo per email address and per mobile number."),
 ("كيف أطلب حذف بياناتي المرسلة من الموقع؟","How do I delete the data I sent from the website?","راسل info@mohkamerp.com من البريد الذي استخدمته، أو اذكر رقم الجوال ورقم الطلب.","Write to info@mohkamerp.com from the email you used, or give the mobile number and request reference."),
 ("كيف ألغي الاشتراك أو أغيّر الباقة؟","How do I cancel or change my plan?","البيع الإلكتروني لم يُفتح بعد. أرسل طلبك كتابةً من صفحة «تقديم شكوى» واختر «اشتراك».","Online sales are not open yet. Send your request in writing from the Submit a complaint page and choose Subscription."),
 ("كم السعر؟ وكيف أدفع؟","What is the price and how do I pay?","الأسعار لم تُعلن بعد، ولا يوجد دفع إلكتروني حاليًا. سجّل رغبتك من صفحة «اطلب / اشترك».","Prices are not announced yet and there is no online payment at present. Register your interest on the Order page.")]),
]
QUICK = [("order.html?kind=demo","طلب ديمو","Request a demo"),("order.html?kind=subscribe","طلب اشتراك","Request a subscription"),("#h-signin","لا أستطيع الدخول","I cannot sign in"),("#h-password","نسيت كلمة المرور","Forgot password"),("#h-price","الأسعار والدفع","Prices and payment"),("#h-backup","نسخة من بياناتي","Copy of my data"),("#h-delete","حذف بياناتي","Delete my data"),("complaint.html","تقديم شكوى","Submit a complaint")]
HIDS = {"I cannot sign in":"h-signin","I forgot my password":"h-password","What is the price and how do I pay?":"h-price","How do I take a copy of my data?":"h-backup","How do I delete the data I sent from the website?":"h-delete"}
# فيديو الحل داخل سؤاله، ولا يُحمَّل إلا عند التشغيل (مصدره tools/videos.py)
QV = {"I forgot my password":"h-password","How do I install it on my phone?":"h-phone","How do I change the language?":"h-lang","How do I correct a posted entry?":"h-correct","How do I add many employees at once?":"h-import","Why was a leave request rejected automatically?":"h-leave","I cannot see a module":"h-module","How do I take a copy of my data?":"h-backup","The page is slow or not working":"h-slow","How do I complain or report a problem?":"h-complaint","How do I delete the data I sent from the website?":"h-delete","Where do I start?":"h-first","What are the month-end steps?":"h-close"}
def qvid(qa, qe):
    n = QV.get(qe)
    if not n: return ''
    return ''.join(f'<span class="{l}"><video controls preload="none" playsinline poster="{n}-{l}.jpg" aria-label="{t}" style="width:100%;max-width:640px;border-radius:12px"><source src="{n}-{l}.mp4" type="video/mp4"></video></span>' for l, t in (("ar", qa), ("en", qe)))
hb = ('<section class="tint"><div class="w"><h2>' + bi("ماذا تريد أن تفعل؟","What do you want to do?") + '</h2><div class="quick">' + ''.join(f'<a class="btn t" href="{u}">{bi(a,e)}</a>' for u,a,e in QUICK) + '</div><label for="hq" class="hql">' + bi("ابحث في المساعدة","Search help") + '</label><input id="hq" class="hq" type="search" autocomplete="off">'
 + '<p id="hnone" class="note" hidden>' + bi('لا توجد نتيجة. راسلنا على support@mohkamerp.com.','No result. Write to support@mohkamerp.com.') + '</p>'
 + ''.join(f'<div class="hcat"><h2>{bi(a,e)}</h2>' + ''.join((f'<details class="qa" id="{HIDS[qe]}">' if qe in HIDS else '<details class="qa">') + f'<summary>{bi(qa,qe)}</summary><p>{bi(aa,ae)}</p>{qvid(qa,qe)}</details>' for qa,qe,aa,ae in items) + '</div>' for a,e,items in HELP)
 + '</div></section>'
 + """<script>(function(){var i=document.getElementById('hq'),n=document.getElementById('hnone');
function norm(s){return s.toLowerCase().replace(/[\\u064B-\\u0652]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي')}
i.addEventListener('input',function(){var q=norm(i.value.trim()),hits=0;document.querySelectorAll('.hcat').forEach(function(c){var k=0;c.querySelectorAll('details').forEach(function(d){var ok=!q||norm(d.textContent).indexOf(q)>-1;d.hidden=!ok;if(ok){k++;hits++}});c.hidden=!k});n.hidden=hits>0});
function jump(){var d=location.hash&&document.getElementById(location.hash.slice(1));if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView({block:'center'})}}
addEventListener('hashchange',jump);jump();})();</script>""")
def vid(n, a, e):
    one = lambda l, t: f'<span class="{l}"><video controls preload="none" playsinline poster="{n}-{l}.jpg" aria-label="{t}" style="width:100%;border-radius:12px"><source src="{n}-{l}.mp4" type="video/mp4"></video></span>'
    return f'<div class="card"><h3>{bi(a,e)}</h3>{one("ar",a)}{one("en",e)}</div>'
hb = sec('فيديوهات قصيرة: تعريف وتدريب وحل مشكلات','Short videos: intro, training and fixes', grid([vid('intro','تعريف بمُحكَم','Introducing Mohkam'), vid('order','كيف تطلب عرضًا تجريبيًا','How to request a demo'),
 vid('h-signin','لا أستطيع الدخول','I cannot sign in'), vid('h-invoice','لماذا لا تصدر الفاتورة؟','Why can the invoice not be issued?'), vid('h-payroll','كيف أصدر مسير الرواتب؟','How do I run payroll?'),
 vid('h-first','تدريب: خطواتك الأولى في ACC','Training: first steps in ACC'), vid('h-close','تدريب: الإقفال الشهري','Training: month-end close')]), ('من دون صوت، ولقطات البرنامج ببيانات تجريبية. وفيديو كل حل داخل سؤاله أدناه.','No sound. Product screenshots use sample data. Each fix has its video inside its question below.')) + hb
page('help','مركز المساعدة','Help centre','إجابات سريعة قبل أن تحتاج الدعم.','Quick answers before you need support.', hb, ("order","اطلب / اشترك","Order"), "مركز مساعدة مُحكَم: الدخول، خطوات ACC وHR الأولى، البيانات والدعم.")

# ----- شكوى أو بلاغ: تُسجَّل في قاعدة ACC (site_complaint_submit)، والبريد بديل عند التعذّر -----
C_URL = API_URL.replace('site_request_submit', 'site_complaint_submit')
def sel(idn, opts):
    return f'<select id="{idn}">' + ''.join(opt(v,a,e) for v,a,e in opts) + '</select>'
cf = ('<form class="form order" id="cForm" novalidate>'
 + '<div class="note">' + bi('جرّب <a href="help.html">مركز المساعدة</a> أولًا. إن لم يحل مشكلتك فاكتبها هنا، وتأخذ رقمًا مرجعيًا.','Try the <a href="help.html">help centre</a> first. If it does not solve your problem, write it here and you get a reference number.') + '</div>'
 + field("c-type","النوع","Type", sel("c-type",[("مشكلة فنية","مشكلة فنية","Technical problem"),("شكوى","شكوى","Complaint"),("اشتراك","اشتراك","Subscription"),("بياناتي","بياناتي","My data"),("الموقع","مشكلة في الموقع","Website problem"),("أخرى","أخرى","Other")]))
 + field("c-product","البرنامج","Product", sel("c-product",[("acc","مُحكَم ACC","Mohkam ACC"),("hr","مُحكَم HR","Mohkam HR"),("both","الاثنان أو الموقع","Both, or the website")]))
 + field("c-name","اسمك","Your name",'<input id="c-name" maxlength="80" autocomplete="name">')
 + field("c-email","بريدك","Your email",'<input id="c-email" type="email" maxlength="120" dir="ltr" autocomplete="email">')
 + field("c-code","رمز الشركة (اختياري)","Company code (optional)",'<input id="c-code" maxlength="40" dir="ltr">')
 + field("c-text","وصف المشكلة (دون كلمات مرور أو بيانات موظفين)","Describe it (no passwords or employee data)",'<textarea id="c-text" rows="6" maxlength="1500"></textarea>')
 + '<div class="hp" aria-hidden="true"><label>Website<input id="c-hp" tabindex="-1" autocomplete="off"></label></div>'
 + f'<label class="opt consent"><input type="checkbox" id="c-ok"> <span>{bi("أوافق على حفظ هذه البيانات للرد علي، وفق","I agree that these details are stored so I can be answered, as described in the")} <a href="privacy.html">{bi("سياسة الخصوصية (مسودة)","Privacy policy (draft)")}</a>.</span></label>'
 + f'<button class="btn t" type="submit">{bi("أرسل","Send")}</button><div id="cMsg" class="msg" role="status" aria-live="polite"></div></form>')
C_JS = """<script>(function(){var URL_='__URL__',KEY='__KEY__',f=document.getElementById('cForm'),m=document.getElementById('cMsg');
function en(){return document.documentElement.lang==='en'}
function t(a,e){return en()?e:a}
function g(i){return document.getElementById(i).value.trim()}
function say(x,c){m.className='msg '+c;m.textContent=x}
function fallback(d,why){
 say((why?why+' ':'')+t('لم تُسجَّل رسالتك آليًا. أرسلها بالبريد:','Your message was not recorded automatically. Send it by email:'),'err');
 var body=t('النوع','Type')+': '+d.type+'\\n'+t('البرنامج','Product')+': '+d.product+'\\n'+t('الاسم','Name')+': '+d.name+'\\n'+t('البريد','Email')+': '+d.email+(d.company_code?'\\n'+t('رمز الشركة','Company code')+': '+d.company_code:'')+'\\n\\n'+d.text;
 var a=document.createElement('a');a.className='btn t';a.href='mailto:support@mohkamerp.com?subject='+encodeURIComponent(d.type)+'&body='+encodeURIComponent(body);a.textContent=t('أرسل بالبريد','Send by email');
 m.appendChild(document.createElement('br'));m.appendChild(a)}
f.addEventListener('submit',function(e){e.preventDefault();
 var d={type:g('c-type'),product:g('c-product'),name:g('c-name'),email:g('c-email'),company_code:g('c-code'),text:g('c-text'),lang:en()?'en':'ar',consent:document.getElementById('c-ok').checked,hp:g('c-hp')};
 var bad=d.name.length<2?['c-name',t('اكتب اسمك.','Enter your name.')]:!/^[^@\\s]+@[^@\\s]+\\.[A-Za-z]{2,}$/.test(d.email)?['c-email',t('البريد غير صحيح.','The email is not valid.')]:d.text.length<10?['c-text',t('صف المشكلة في عشرة أحرف على الأقل.','Describe the problem in at least ten characters.')]:!d.consent?['c-ok',t('يلزم الموافقة على حفظ البيانات.','Please agree to storing the details.')]:null;
 if(bad){say(bad[1],'err');document.getElementById(bad[0]).focus();return}
 var b=f.querySelector('button[type=submit]');b.disabled=true;say(t('جارٍ الإرسال…','Sending…'),'');
 var c=new AbortController(),to=setTimeout(function(){c.abort()},12000);
 fetch(URL_,{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json'},body:JSON.stringify({p:d}),signal:c.signal})
 .then(function(r){return r.json().then(function(j){return {s:r.status,j:j}})})
 .then(function(x){clearTimeout(to);b.disabled=false;
  if(x.s===200&&x.j&&x.j.ok){say(t('سُجّلت رسالتك. رقمك المرجعي: ','Your message is recorded. Reference: ')+(x.j.ref||'-')+t(' — احتفظ به.',' — keep it.'),'ok');f.reset();return}
  fallback(d,x.j&&x.j.code==='P0001'&&!en()?x.j.message:'')})
 .catch(function(){clearTimeout(to);b.disabled=false;fallback(d,'')});
});})();</script>""".replace('__URL__',C_URL).replace('__KEY__',API_KEY)
page('complaint','تقديم شكوى','Submit a complaint','شكوى مكتوبة برقم مرجعي.','A written complaint with a reference number.', '<section class="tint"><div class="w">'+cf+'</div></section>'+C_JS, ("help","مركز المساعدة","Help centre"), "قدّم شكوى أو بلاغًا مكتوبًا برقم مرجعي إلى مُحكَم.")
