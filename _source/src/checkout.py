# تجربة رحلة الشراء (محاكاة داخل المتصفح): noindex وغير مرتبطة من القوائم. لا إرسال ولا حفظ ولا حقول بطاقة ولا إنشاء حساب.
# الأسعار تجريبية سنوية لكل مستخدم (قرار المالك 8/12 23:40) وغير معتمدة للنشر. «الاثنان» = السعر لكل برنامج.
CK_PLANS = (("basic","أساسي","Basic",600),("advanced","متقدم","Advanced",1080),("premium","بريميوم","Premium",1680),("ultra","ألترا","Ultra",2400))
CK_AGREE = [
 ("الأطراف","Parties","مزوّد خدمة مُحكَم (الكيان قيد التأسيس) والمنشأة المشتركة المذكورة في الطلب.","The Mohkam service provider (entity under formation) and the subscribing business named in the order."),
 ("الاشتراك","Subscription","ترخيص استخدام للبرنامج والباقة وعدد المستخدمين المختارين، لأعمال المنشأة الداخلية.","A licence to use the chosen product, plan and number of users for the business's internal work."),
 ("الرسوم","Fees","سنوية لكل مستخدم. المبالغ في هذه الصفحة تجريبية وغير معتمدة، ولا يُحصَّل أي مال. الضريبة والتجديد والإلغاء والاسترداد تُحدَّد قبل الإطلاق.","Yearly per user. Amounts on this page are test figures, not approved, and nothing is charged. Tax, renewal, cancellation and refunds will be set before launch."),
 ("بيانات المنشأة","Business data","بيانات المنشأة ملك لها، ويعالجها المزوّد لتقديم الخدمة.","Business data belongs to the business; the provider processes it to deliver the service."),
 ("الدخول","Access","يختار مالك الحساب كلمة مروره بنفسه، وتتحمل المنشأة مسؤولية صلاحيات مستخدميها.","The account owner chooses their own password; the business is responsible for its users' permissions."),
 ("المخرجات النظامية","Statutory outputs","مخرجات المحاسبة والرواتب أدوات مساعدة، ويراجعها العميل ويعتمدها.","Accounting and payroll outputs are aids; the customer reviews and approves them."),
 ("الإنهاء","Termination","شروط الإيقاف ومدة تصدير البيانات وحذفها تُحدَّد قبل الإطلاق.","Suspension terms and data export and deletion periods will be set before launch."),
 ("القانون الواجب","Governing law","أنظمة المملكة العربية السعودية.","The laws of the Kingdom of Saudi Arabia.")]
def ck_step(n, a, e, inner, nav=True):
    b = (f'<div class="cknav">' + (f'<button type="button" class="btn ghost" data-back>{bi("رجوع","Back")}</button>' if n>1 else '') + f'<button type="button" class="btn t" data-next>{bi("التالي","Next")}</button></div>') if nav else ''
    return f'<div class="ckstep" data-step="{n}"{"" if n==1 else " hidden"}><h2 tabindex="-1">{bi(f"{n}) {a}",f"{n}) {e}")}</h2>{inner}{b}</div>'
def ck_in(idn,a,e,attrs=''):
    return field(idn,a,e,f'<input id="{idn}" autocomplete="off" {attrs}>')
ck = ('<section class="tint"><div class="w"><div class="ckflag">' + bi("تجريبي — محاكاة. لا يُحصَّل مال، ولا يُنشأ حساب، ولا تُرسل بياناتك ولا تُحفظ. استخدم بيانات وهمية.","TEST — simulation. No money is charged, no account is created, and your details are not sent or saved. Use made-up data.") + '</div>'
 '<div class="form order" id="ck">'
 + ck_step(1,"البرنامج","Product",'<fieldset><legend>'+bi("اختر","Choose")+'</legend>'+radio("ckp","acc","مُحكَم ACC للمحاسبة","Mohkam ACC",True)+radio("ckp","hr","مُحكَم HR للموارد البشرية","Mohkam HR")+radio("ckp","both","الاثنان","Both")+'</fieldset>' + field("ck-country","الدولة","Country",country_select("ck-country")) + '<div class="note ckintl" hidden>' + INTL_NOTE + '</div>')
 + ck_step(2,"الباقة","Plan",'<fieldset><legend>'+bi("سعر تجريبي سنوي","Yearly test price")+'</legend>'+''.join(radio("ckl",k,f'{a} — <span data-price="{k}">{v:,} ريال</span> سنويًا',f'{e} — <span data-price="{k}">SAR {v:,}</span> a year',k=="basic") for k,a,e,v in CK_PLANS)+'</fieldset><p>'+bi("السعر سنوي لكل مستخدم ولكل برنامج. الدولار تقريبي (3.75 ريال للدولار).","Yearly, per user, per product. USD is approximate (SAR 3.75 per USD).")+'</p>')
 + ck_step(3,"المستخدمون","Users",ck_in("ck-users","عدد المستخدمين","Number of users",'type="number" min="1" max="5000" value="3" inputmode="numeric"'))
 + ck_step(4,"الإجمالي","Total",'<div class="cksum" data-sum></div>')
 + ck_step(5,"بيانات المنشأة","Business details",
     ck_in("ck-co","اسم المنشأة","Company name",'maxlength="120"') + ck_in("ck-cr","السجل التجاري (اختياري)","Commercial registration (optional)",'maxlength="20" dir="ltr"')
     + ck_in("ck-vat","الرقم الضريبي (اختياري)","VAT number (optional)",'maxlength="20" dir="ltr"') + ck_in("ck-name","اسم المسؤول","Contact name",'maxlength="80"')
     + ck_in("ck-phone","الجوال","Mobile",'type="tel" maxlength="20" dir="ltr" placeholder="+9665XXXXXXXX"') + ck_in("ck-email","البريد الإلكتروني (يصل إليه رابط التفعيل)","Email (receives the activation link)",'type="email" maxlength="120" dir="ltr" placeholder="name@example.com"'))
 + ck_step(6,"الاتفاقية","Agreement",'<div class="ckflag">'+bi("مسودة غير ملزمة، لم يراجعها محامٍ بعد.","Non-binding draft, not yet reviewed by a lawyer.")+'</div><div class="ckagree" tabindex="0">'+''.join(f'<h3>{bi(a,e)}</h3><p>{bi(c,d)}</p>' for a,e,c,d in CK_AGREE)+'</div>'
     + f'<label class="opt consent"><input type="checkbox" id="ck-agree"> <span>{bi("قرأت مسودة الاتفاقية وأوافق عليها لأغراض التجربة.","I have read the draft agreement and accept it for this test.")}</span></label>')
 + ck_step(7,"الدفع","Payment",'<div class="ckpay"><b>'+bi("شاشة دفع تجريبي","TEST payment screen")+'</b><p>'+bi("لا توجد حقول بطاقة. اختر نتيجة المحاكاة.","There are no card fields. Choose the simulated result.")+'</p><div class="cksum" data-sum></div><div class="cknav"><button type="button" class="btn t" id="ck-ok">'+bi("محاكاة دفع ناجح","Simulate successful payment")+'</button><button type="button" class="btn ghost" id="ck-fail">'+bi("محاكاة فشل الدفع","Simulate failed payment")+'</button><button type="button" class="btn ghost" data-back>'+bi("رجوع","Back")+'</button></div></div><div id="ck-failmsg" class="msg" role="status" aria-live="polite"></div>', nav=False)
 + ck_step(8,"ما بعد الدفع","After payment",'<div class="msg ok" role="status">'+bi("تمت المحاكاة. رقم تجريبي: ","Simulation complete. Test reference: ")+'<b id="ck-ref" dir="ltr"></b></div><p>'+bi("في النسخة الحقيقية: يؤكد الخادم الدفع، ثم تُنشأ شركة نظيفة آليًا دون موافقة إدارية، ويصلك رابط تفعيل على بريدك تختار منه كلمة مرورك بنفسك.","In the real version: the server confirms payment, a clean company is created automatically with no manual approval, and you receive an activation link by email where you choose your own password.")+'</p>'
     + '<fieldset class="ckmock" disabled><legend>'+bi("شكل شاشة التفعيل (معطّلة في التجربة)","Activation screen preview (disabled in the test)")+'</legend>'+ck_in("ck-code","رمز الشركة","Company code")+ck_in("ck-user","اسم الدخول","Username")+ck_in("ck-pw","كلمة المرور (يختارها العميل)","Password (chosen by the customer)")+'</fieldset>'
     + '<p><b>'+bi("لم يُنشأ حساب ولم يُحصَّل أي مبلغ.","No account was created and nothing was charged.")+'</b></p><button type="button" class="btn ghost" id="ck-again">'+bi("أعد التجربة","Start again")+'</button>', nav=False)
 + '<div id="ck-msg" class="msg" role="status" aria-live="polite"></div></div></div></section>')

CK_JS = """<script>
(function(){
var P=%s,root=document.getElementById('ck'),msg=document.getElementById('ck-msg'),cur=1;
function en(){return document.documentElement.lang==='en'}
function t(a,e){return en()?e:a}
function $(i){return document.getElementById(i)}
function val(n){var r=root.querySelector('input[name="'+n+'"]:checked');return r?r.value:''}
function users(){var v=$('ck-users').value.trim();return /^[0-9]{1,4}$/.test(v)?+v:0}
function calc(){var p=P[val('ckl')],k=val('ckp'),n=k==='both'?2:1,u=users();var sa=$('ck-country').value==='SA',v=sa?p.v:p.usd;return {p:p,k:k,n:n,u:u,sa:sa,v:v,total:v*u*n}}
function money(v,sa,l){var x=v.toLocaleString('en-US');return sa?(l==='en'?'SAR '+x:x+' ريال'):(l==='en'?'about USD '+x:'نحو '+x+' دولار')}
function prices(){var sa=$('ck-country').value==='SA';root.querySelectorAll('[data-price]').forEach(function(s){var p=P[s.getAttribute('data-price')];s.textContent=money(sa?p.v:p.usd,sa,s.closest('.en')?'en':'ar')})}
function sum(){var c=calc(),prod=c.k==='acc'?'ACC':c.k==='hr'?'HR':'ACC + HR';
 var rows=[[t('البرنامج','Product'),prod],[t('الدولة','Country'),$('ck-country').options[$('ck-country').selectedIndex].textContent],[t('الباقة','Plan'),t(c.p.a,c.p.e)],[t('المستخدمون','Users'),c.u],[t('الحساب','Calculation'),c.v.toLocaleString('en-US')+' × '+c.u+(c.n>1?' × 2':'')],[t('الإجمالي السنوي التجريبي','Test yearly total'),money(c.total,c.sa,en()?'en':'ar')]];
 root.querySelectorAll('[data-sum]').forEach(function(box){box.textContent='';var dl=document.createElement('dl');rows.forEach(function(r){var a=document.createElement('dt'),b=document.createElement('dd');a.textContent=r[0];b.textContent=r[1];dl.appendChild(a);dl.appendChild(b)});var s=document.createElement('small');s.textContent=t('أسعار تجريبية غير معتمدة، ولم تُحسب ضريبة.','Test prices, not approved; no tax calculated.');box.appendChild(dl);box.appendChild(s)})}
var intl=mkIntl($('ck-country'),$('ck-phone'),root.querySelector('.ckintl'));
$('ck-country').addEventListener('change',function(){prices();sum()});
function say(x){msg.className='msg'+(x?' err':'');msg.textContent=x||''}
function show(n){cur=n;say('');$('ck-failmsg').className='msg';$('ck-failmsg').textContent='';sum();root.querySelectorAll('.ckstep').forEach(function(s){s.hidden=+s.dataset.step!==n});var h=root.querySelector('.ckstep[data-step="'+n+'"] h2');h.focus({preventScroll:true});h.scrollIntoView({block:'center'})}
function bad(){
 if(cur===3&&!(users()>=1&&users()<=5000))return ['ck-users',t('أدخل عدد مستخدمين بين 1 و5000.','Enter a number of users between 1 and 5000.')];
 if(cur===5){var g=function(i){return $(i).value.trim()};
  if(g('ck-co').length<2)return ['ck-co',t('اكتب اسم المنشأة.','Enter the company name.')];
  if(g('ck-name').length<2)return ['ck-name',t('اكتب اسم المسؤول.','Enter the contact name.')];
  if(!intl.ok(mkPhone(g('ck-phone'))))return ['ck-phone',t('اكتب رقم الجوال مع مفتاح الدولة.','Enter the mobile number with its country code.')];
  if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(g('ck-email')))return ['ck-email',t('البريد غير صحيح.','The email is not valid.')]}
 if(cur===6&&!$('ck-agree').checked)return ['ck-agree',t('يلزم الموافقة على المسودة للمتابعة.','Accept the draft to continue.')];
 return null}
root.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
 if(b.hasAttribute('data-next')){var x=bad();if(x){say(x[1]);$(x[0]).focus();return}show(cur+1)}
 else if(b.hasAttribute('data-back'))show(cur-1);
 else if(b.id==='ck-fail'){var m=$('ck-failmsg');m.className='msg err';m.textContent=t('محاكاة: لم يتم الدفع. لا تُنشأ شركة، ويمكنك المحاولة مرة أخرى.','Simulation: payment failed. No company is created; you can try again.')}
 else if(b.id==='ck-ok'){$('ck-ref').textContent='TEST-'+Date.now().toString(36).toUpperCase().slice(-6);show(8)}
 else if(b.id==='ck-again'){root.querySelectorAll('input').forEach(function(i){if(i.type==='radio'||i.type==='checkbox')i.checked=i.defaultChecked;else i.value=i.defaultValue});$('ck-country').value='SA';intl.sync();prices();show(1)}});
new MutationObserver(function(){sum();say('')}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
prices();sum();
})();
</script>""" % json.dumps({k:{"a":a,"e":e,"v":v,"usd":round(v/3.75)} for k,a,e,v in CK_PLANS}, ensure_ascii=False)
page('checkout-test','تجربة رحلة الشراء','Purchase journey test','محاكاة داخلية. أسعار تجريبية.','Internal simulation. Test prices.', ck + INTL_JS + CK_JS, ("order","اطلب / اشترك","Order"), "صفحة اختبار داخلية لرحلة الشراء.")
_h = open(f'{OUT}/checkout-test.html', encoding='utf-8').read()
open(f'{OUT}/checkout-test.html', 'w', encoding='utf-8').write(_h.replace('</head>', '<meta name="robots" content="noindex,nofollow"><style>a.wa,#bot,#fab{display:none!important}</style></head>', 1))

# 14/12: المحاكاة للمالك وحده. النسخة الكاملة تُبنى في _source/owner/ (لا تُنشر)، ومكانها العام إشعار فقط.
import os as _os
_full = open(f'{OUT}/checkout-test.html', encoding='utf-8').read()
_od = _os.path.join(_os.path.dirname(_os.path.abspath(OUT)), 'owner'); _os.makedirs(_od, exist_ok=True)
open(_os.path.join(_od, 'checkout-test.html'), 'w', encoding='utf-8').write(_full)
page('checkout-test','تجربة رحلة الشراء','Purchase journey test','غير متاحة للعموم.','Not open to the public.', '<section class="tint"><div class="w">' + note("البيع الإلكتروني لم يُفتح بعد. لتسجيل رغبتك استخدم صفحة «اطلب / اشترك».","Online sales are not open yet. To register your interest use the Order page.") + '</div></section>', ("order","اطلب / اشترك","Order"), "البيع الإلكتروني لم يُفتح بعد.")
_h = open(f'{OUT}/checkout-test.html', encoding='utf-8').read()
open(f'{OUT}/checkout-test.html', 'w', encoding='utf-8').write(_h.replace('</head>', '<meta name="robots" content="noindex,nofollow"></head>', 1))
