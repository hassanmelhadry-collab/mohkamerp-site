import os, html, subprocess, sys, shutil
from playwright.sync_api import sync_playwright
SRC=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=SRC+'/media'; W='/tmp/vid/work'; S='/tmp/vid/shots'
os.makedirs(W,exist_ok=True); shutil.rmtree(S,ignore_errors=True); shutil.copytree(SRC+'/shots',S,ignore=shutil.ignore_patterns('video')); shutil.copytree(SRC+'/shots/video',S,dirs_exist_ok=True)
AR='٠١٢٣٤٥٦٧٨٩'
def T(a,e): return (a,e)
# (عنوان, سطر فرعي, [(خطوة, شرح, لقطة|None)])
V={
'h-first':(T('خطواتك الأولى في ACC','Your first steps in ACC'),T('تدريب: من الإعداد إلى الأرصدة الافتتاحية','Training: from setup to opening balances'),[
 (T('أضف الكيانات','Add your entities'),T('الشركات التي ستعمل عليها','The companies you will work on'),None),
 (T('ابنِ دليل الحسابات','Build the chart of accounts'),T('من قالب جاهز أو من Excel','From a template or from Excel'),'acc-coa.png'),
 (T('اربط الحسابات الأساسية','Map the core accounts'),T('العملاء والنقدية وضريبة القيمة المضافة وغيرها','Receivables, cash, VAT and others'),None),
 (T('حدّد سياسة الاعتماد والمرفقات','Set the approval and attachment policy'),T('قبل بدء التسجيل','Before you start recording'),None),
 (T('أنشئ المستخدمين','Create users'),T('ولكل مستخدم دوره','Each user with a role'),'acc-users.png'),
 (T('أدخل الأرصدة الافتتاحية','Enter opening balances'),T('يجب أن يتساوى المدين والدائن','Debits must equal credits'),'acc-import.png')]),
'h-close':(T('الإقفال الشهري في ACC','Month-end close in ACC'),T('تدريب: ست خطوات بالترتيب','Training: six steps in order'),[
 (T('استكمل المرفقات الناقصة','Complete missing attachments'),T('لكل قيد مستنده','Each entry with its document'),'acc-journals.png'),
 (T('طابق البنك','Reconcile the bank'),T('ارفع كشف البنك وطابقه مع قيود الأستاذ','Upload the statement and match it to the ledger'),'acc-bank.png'),
 (T('شغّل الإهلاك','Run depreciation'),T('للأصول الثابتة','For fixed assets'),None),
 (T('عالج استثناءات الضوابط','Handle control exceptions'),T('قبل الإقفال','Before closing'),None),
 (T('تأكد من توازن ميزان المراجعة','Confirm the trial balance'),T('المدين يساوي الدائن','Debits equal credits'),None),
 (T('أغلق الفترة','Close the period'),T('من «الفترات والسنوات المالية»','From Periods and fiscal years'),'acc-periods.png')]),
'h-password':(T('نسيت كلمة المرور','I forgot my password'),T('حل المشكلة','How to fix it'),[
 (T('تواصل مع مالك الحساب','Contact your account owner'),T('أو مدير النظام في شركتك','Or your system administrator'),None),
 (T('يعيد تعيين كلمة المرور','They reset the password'),T('ثمانية أحرف فأكثر، حروف وأرقام','At least eight characters, letters and numbers'),None),
 (T('لا ترسلها لأحد','Never send it to anyone'),T('ولا حتى للدعم','Not even to support'),None)]),
'h-phone':(T('كيف أثبّته على جوالي؟','Install it on your phone'),T('دون متجر تطبيقات','No app store needed'),[
 (T('افتح البرنامج في متصفح الجوال','Open it in your phone browser'),T('بالرابط المعتاد','Using your usual link'),None),
 (T('اختر «إضافة إلى الشاشة الرئيسية»','Choose Add to Home Screen'),T('أو زر «تثبيت التطبيق»','Or the Install app button'),None),
 (T('افتحه من أيقونته','Open it from its icon'),T('على شاشة جوالك','On your home screen'),'hr-payroll-m.jpg')]),
'h-lang':(T('كيف أغيّر اللغة؟','Change the language'),T('عربي أو إنجليزي','Arabic or English'),[
 (T('انظر أعلى الشاشة','Look at the top of the screen'),T('في أي صفحة من البرنامج','On any screen'),'acc-dashboard.jpg'),
 (T('اضغط English / العربية','Press English / العربية'),T('تتغير لغة الواجهة','The interface language changes'),None)]),
'h-correct':(T('كيف أصحح قيدًا مرحّلًا؟','Correct a posted entry'),T('المرحَّل لا يُعدَّل','A posted entry is not edited'),[
 (T('افتح القيد','Open the entry'),T('من «القيود اليومية»','From Journal entries'),'acc-journals.png'),
 (T('اعكسه','Reverse it'),T('بقيد عكسي أو بإشعار دائن','With a reversing entry or a credit note'),None),
 (T('سجّل القيد الصحيح','Record the correct one'),T('فيبقى الأثر محفوظًا','So the history is kept'),None)]),
'h-import':(T('إضافة موظفين دفعة واحدة','Add many employees at once'),T('في مُحكَم HR','In Mohkam HR'),[
 (T('افتح «الاستيراد والتصدير»','Open Import and export'),T('ونزّل القالب','And download the template'),None),
 (T('املأ القالب وارفعه','Fill it in and upload it'),T('تظهر الأخطاء قبل الحفظ','Errors are shown before saving'),None),
 (T('صحّح ثم احفظ','Fix, then save'),T('وراجع قائمة الموظفين','Then check the employee list'),'hr-dashboard.jpg')]),
'h-leave':(T('لماذا رُفض طلب الإجازة؟','Why was my leave rejected?'),T('رفض تلقائي: سببان','Automatic rejection: two reasons'),[
 (T('اقرأ رسالة السبب','Read the reason message'),T('تظهر مع الرفض','It appears with the rejection'),None),
 (T('تداخل أو تجاوز للرصيد','Overlap or balance exceeded'),T('مع إجازة أخرى أو رصيدك المتاح','With another leave or your balance'),None),
 (T('عدّل التواريخ','Change the dates'),T('وأعد التقديم','And submit again'),None)]),
'h-module':(T('لا أرى وحدة معينة','I cannot see a module'),T('الصلاحية أو الباقة','Role or plan'),[
 (T('صلاحيتك أو باقة شركتك','Your role or your company plan'),T('قد لا تشمل هذه الوحدة','May not include that module'),None),
 (T('اسأل مالك الحساب','Ask the account owner'),T('هو من يمنح الصلاحية','They grant the access'),None)]),
'h-backup':(T('نسخة من بياناتي','A copy of my data'),T('في مُحكَم HR','In Mohkam HR'),[
 (T('افتح «النسخ الاحتياطي»','Open Backup'),T('بصلاحية مناسبة','With the right role'),None),
 (T('نزّل نسخة كاملة','Download a full copy'),T('واحفظها في مكان آمن','And keep it somewhere safe'),None),
 (T('كرّرها دوريًا','Repeat it regularly'),T('لا تنتظر حتى تحتاجها','Do not wait until you need it'),None)]),
'h-slow':(T('الصفحة لا تعمل أو بطيئة','The page is slow or not working'),T('حل المشكلة','How to fix it'),[
 (T('حدّث الصفحة','Refresh the page'),T('Ctrl+Shift+R','Ctrl+Shift+R'),None),
 (T('تأكد من الاتصال','Check your connection'),T('جرّب موقعًا آخر','Try another website'),None),
 (T('استمرت المشكلة؟ راسلنا','Still there? Write to us'),T('support@mohkamerp.com بلقطة دون كلمات مرور أو بيانات موظفين','support@mohkamerp.com, with no passwords or employee data'),None)]),
'h-complaint':(T('كيف أقدّم شكوى أو بلاغًا؟','Submit a complaint or report'),T('كتابةً وبرقم مرجعي','In writing, with a reference number'),[
 (T('افتح «تقديم شكوى»','Open Submit a complaint'),T('mohkamerp.com/complaint.html','mohkamerp.com/complaint.html'),None),
 (T('اختر النوع وصف المشكلة','Choose the type and describe it'),T('دون كلمات مرور أو بيانات موظفين','No passwords or employee data'),None),
 (T('احتفظ بالرقم المرجعي','Keep the reference number'),T('لمتابعة طلبك','To follow up'),None)]),
'h-delete':(T('حذف بياناتي المرسلة من الموقع','Delete data I sent from the website'),T('بطلب مكتوب','By written request'),[
 (T('راسل info@mohkamerp.com','Write to info@mohkamerp.com'),T('من البريد الذي استخدمته','From the email you used'),None),
 (T('أو اذكر رقم الجوال ورقم الطلب','Or give your mobile and reference'),T('حتى نجد بياناتك','So we can find your data'),None)]),
}
CSS=''.join(f"@font-face{{font-family:Tj;font-weight:{w};src:url('file://{SRC}/fonts/tajawal-{s}-{w}-normal.woff2') format('woff2');unicode-range:{r}}}" for w in (500,800) for s,r in (('arabic','U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'),('latin','U+0000-05FF,U+2000-206F')))
CSS+="html,body{margin:0;width:1280px;height:720px;overflow:hidden}body{font-family:Tj;color:#fff;background:linear-gradient(135deg,#0c2b36,#145660);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}h1{font-size:52px;font-weight:800;margin:0 60px}p{font-size:30px;font-weight:500;color:#cfe9ea;margin:14px 60px 0}img{margin-top:28px;max-width:1040px;max-height:450px;border-radius:14px;box-shadow:0 14px 40px #0008}.b{position:absolute;bottom:22px;font-size:20px;color:#8fc3c6}"
def page(l,title,sub,shot):
    d='rtl' if l==0 else 'ltr'
    img=f"<img src='file://{S}/{shot}'>" if shot else ''
    note=('لقطة من البرنامج ببيانات تجريبية' if l==0 else 'Product screenshot with sample data') if shot else ('مُحكَم' if l==0 else 'Mohkam')
    return f"<!doctype html><html dir={d}><meta charset=utf-8><style>{CSS}</style><body><h1>{html.escape(title)}</h1><p><bdi>{html.escape(sub)}</bdi></p>{img}<div class=b>{note}</div>"
def num(i,l): return (AR[i] if l==0 else str(i))+'. '
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':720})
    for n,(title,sub,steps) in V.items():
        if only and n not in only: continue
        for l,code in enumerate(('ar','en')):
            slides=[(title[l],sub[l],None,4)]+[(num(i,l)+st[l],d[l],sh,6 if sh else 5) for i,(st,d,sh) in enumerate(steps,1)]
            parts=[]
            for k,(t,s,sh,sec) in enumerate(slides):
                f=f'{W}/{n}-{code}-{k}'; open(f+'.html','w').write(page(l,t,s,sh))
                pg.goto('file://'+f+'.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(120)
                over=pg.evaluate('document.body.scrollHeight>720||document.body.scrollWidth>1280')
                assert not over,(n,code,k)
                pg.screenshot(path=f+'.png')
                if k==0: pg.screenshot(path=f'{OUT}/{n}-{code}.jpg',type='jpeg',quality=82)
                subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f+'.png','-vf',f'format=yuv420p,loop=-1:1,trim=duration={sec},fade=in:d=0.35,fade=out:st={sec-0.35}:d=0.35','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p',f+'.mp4'],check=True)
                parts.append(f+'.mp4')
            lst=f'{W}/{n}-{code}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in parts))
            subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',f'{OUT}/{n}-{code}.mp4'],check=True)
            print(n,code,sum(x[3] for x in slides),os.path.getsize(f'{OUT}/{n}-{code}.mp4'))
    b.close()
