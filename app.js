
(function(){
var d=document.documentElement;
function set(x){d.setAttribute('lang',x);d.setAttribute('dir',x==='ar'?'rtl':'ltr');
 var t=document.querySelector('[data-ar-title]');if(t){document.title=t.getAttribute(x==='ar'?'data-ar-title':'data-en-title');}}
var l='ar';try{l=localStorage.getItem('mk_lang')||'ar';}catch(e){}
set(l);
var b=document.getElementById('lg');
if(b){b.addEventListener('click',function(){var n=d.getAttribute('lang')==='ar'?'en':'ar';set(n);try{localStorage.setItem('mk_lang',n);}catch(e){}});}
})();

(function(){
var KB=[
{k:['محاسب','acc','قيود','فواتير','accounting'],ar:'مُحكَم ACC برنامج محاسبة سحابي: قيود وفواتير وذمم وتقارير وضرائب وإقفال، وهو متاح الآن. التفاصيل في صفحة المنتجات.',en:'Mohkam ACC is cloud accounting: journals, invoices, receivables/payables, reports, tax and close. Available now. See the Products page.'},
{k:['موارد','hr','موظف','عقود','human'],ar:'مُحكَم HR نظام موارد بشرية: موظفون وعقود وإقامات وطلبات وموافقات ومفتش امتثال. متاح الآن.',en:'Mohkam HR covers employees, contracts, residencies, requests, approvals and a compliance inspector. Available now.'},
{k:['سعر','اسعار','أسعار','باقة','باقات','price','plan','cost'],ar:'لدينا أربع باقات: أساسي، متقدم، بريميوم، ألترا. الأسعار تُعلن عند الإطلاق الرسمي. اطلب عرضًا وسنوافيك.',en:'There are four plans: Basic, Advanced, Premium, Ultra. Prices are announced at official launch. Request a demo and we will follow up.'},
{k:['زاتكا','فوترة','zatca','invoice'],ar:'الفوترة الإلكترونية (زاتكا) قيد الإعداد ولن نعلنها قبل اختبارها واعتمادها.',en:'E-invoicing (ZATCA) is in preparation and will not be announced before testing and approval.'},
{k:['مخزن','مخازن','warehouse','مشروع','مشاريع','project'],ar:'المخازن وإدارة المشاريع وحدتان قادمتان، ستبدآن بعد استقرار المنتجين الحاليين.',en:'Warehouses and Project Management are coming next, after the two current products stabilise.'},
{k:['تجريب','demo','ابدأ','start','تواصل','contact','واتس'],ar:'لطلب عرض تجريبي تواصل معنا عبر واتساب: +966 55 022 1850.',en:'To request a demo, WhatsApp us: +966 55 022 1850.'},
{k:['أمان','امان','حماية','security','بيانات'],ar:'نعزل بيانات كل شركة، ونفرض الصلاحيات على الخادم، ونسجل العمليات الحساسة مع نسخ احتياطي.',en:'We isolate each company\'s data, enforce permissions on the server, log sensitive actions, and keep backups.'}];
var d=document.documentElement,bot=document.getElementById('bot');if(!bot)return;
var ms=document.getElementById('ms'),qs=document.getElementById('qs'),bi=document.getElementById('bi');
function L(){return d.getAttribute('lang')==='en'?'en':'ar'}
function add(t,c){var p=document.createElement('p');p.className=c;p.textContent=t;ms.appendChild(p);ms.scrollTop=ms.scrollHeight}
function ans(q){var l=L();q=q.toLowerCase();for(var i=0;i<KB.length;i++){for(var j=0;j<KB[i].k.length;j++){if(q.indexOf(KB[i].k[j])>-1)return KB[i][l]}}
return l==='ar'?'لم أفهم سؤالك تمامًا. اكتب مثلًا: المنتجات، الأسعار، الأمان، أو تواصل معنا عبر واتساب +966 55 022 1850.':'I did not quite get that. Try: products, prices, security, or WhatsApp us at +966 55 022 1850.'}
function ask(q){add(q,'u');setTimeout(function(){add(ans(q),'b')},250)}
function chips(){qs.innerHTML='';(L()==='ar'?['المنتجات','الأسعار','الأمان','عرض تجريبي']:['Products','Prices','Security','Demo']).forEach(function(t){var b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=function(){ask(t==='Products'?'accounting hr':t==='Prices'?'price':t==='Security'?'security':t==='Demo'?'demo':t)};qs.appendChild(b)})}
chips();
document.getElementById('fab').onclick=function(){bot.classList.toggle('open');chips()};
document.getElementById('bf').onsubmit=function(e){e.preventDefault();if(bi.value.trim()){ask(bi.value.trim());bi.value=''}};
var lg=document.getElementById('lg');if(lg)lg.addEventListener('click',function(){setTimeout(chips,50)});
})();

function wa(f){var g=function(n){return f.elements[n].value};var t=document.documentElement.lang==='en'?'Hello Mohkam, I am '+g('n')+' from '+g('c')+'. I am interested in: '+f.elements.p.options[f.elements.p.selectedIndex].textContent+'. '+g('m'):'مرحبًا مُحكَم، أنا '+g('n')+' من '+g('c')+'. أرغب في: '+g('p')+'. '+g('m');window.open('https://wa.me/966550221850?text='+encodeURIComponent(t),'_blank');return false}
(function(){var c=document.querySelector('nav a.cur');function s(){if(c&&innerWidth<=900)c.scrollIntoView({block:'nearest',inline:'center'})}s();var b=document.getElementById('lg');if(b)b.addEventListener('click',function(){setTimeout(s,50)});window.addEventListener('load',s);})();

/* نصوص العناصر التي لا تقبل وسمين (خيارات، تلميحات، أسماء وصول، بدائل الصور) تتبع لغة الواجهة */
(function(){
var d=document.documentElement;
function run(){var l=d.getAttribute('lang')==='en'?'en':'ar';
 document.querySelectorAll('option[data-'+l+']').forEach(function(o){o.textContent=o.getAttribute('data-'+l)});
 [['alt','data-alt-'],['placeholder','data-ph-'],['aria-label','data-al-']].forEach(function(p){document.querySelectorAll('['+p[1]+l+']').forEach(function(e){e.setAttribute(p[0],e.getAttribute(p[1]+l))})})}
new MutationObserver(run).observe(d,{attributes:true,attributeFilter:['lang']});
document.addEventListener('DOMContentLoaded',run);run();
})();

;(function(){var v=document.querySelectorAll('video[data-poster]');
function set(e){e.setAttribute('poster',e.getAttribute('data-poster'))}
if(!('IntersectionObserver' in window)){v.forEach(set);return}
var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){set(x.target);o.unobserve(x.target)}})},{rootMargin:'300px'});
v.forEach(function(e){o.observe(e)})})();
