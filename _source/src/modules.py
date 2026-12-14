# صفحات الوحدات والسيناريوهات (من content4) — ينفَّذ داخل build.py
def I(k,a,e,da,de): return (k,a,e,da,de)
ACC_M=[
("acc-invoices","الفواتير والذمم","Invoices & receivables","ok","إصدار الفواتير ومتابعة ما للعملاء وما عليك للموردين.","Issue invoices and follow what customers owe you and what you owe suppliers.",[
 I("ok","إصدار الفواتير وعرضها وإبطالها","Issue, view and void invoices","صفحتا الفواتير وعرض الفاتورة، مع إبطال موثّق.","Invoice list and invoice view, with documented voiding."),
 I("ok","أعمار الذمم","Receivables aging","أعمار الديون وكشف حساب كل طرف.","Debt aging and a statement for each party."),
 I("ok","الفواتير المفتوحة","Open invoices","ما لم يُسدَّد بعد في مكان واحد.","What is still unpaid, in one place.")],[]),
("acc-inventory","المخزون","Inventory","part","مخزون مرتبط بالدفاتر، بأساس قوي وبنود تشغيلية ما زالت ناقصة.","Inventory tied to the ledger: a solid base, with some operational items still missing.",[
 I("ok","الأصناف والمتوسط المرجّح","Items and weighted average","تقييم المخزون بالمتوسط المرجّح.","Stock valuation using weighted average."),
 I("ok","المستودعات والتحويلات والجرد","Warehouses, transfers and counts","حركة بين المستودعات وجرد.","Movement between warehouses and stock counts."),
 I("ok","الدفعات وFIFO","Batches and FIFO","تتبع الدفعات وصرف الأقدم أولًا.","Batch tracking and first-in first-out issue.")],
 [("استلام البضاعة (GRN)","Goods receipt (GRN)"),("المطابقة الثلاثية","Three-way match"),("الباركود","Barcodes"),("وحدات القياس","Units of measure")]),
("acc-tax","الضرائب والحسابات الآلية","Tax and automatic calculations","ok","ضريبة القيمة المضافة والاستقطاع، وحسابات تجري آليًا بدل الجداول.","VAT and withholding tax, with calculations that run automatically instead of spreadsheets.",[
 I("ok","ضريبة القيمة المضافة","Value-added tax","إعداد الإقرارات من الدفاتر نفسها؛ تُراجَع المتطلبات من موقع الهيئة الرسمي.","Returns prepared from the books; verify requirements on the official authority site."),
 I("ok","ضريبة الاستقطاع","Withholding tax","حساب الاستقطاع آليًا.","Withholding computed automatically."),
 I("ok","تكلفة المباع والإهلاك","Cost of goods sold and depreciation","تُحتسب آليًا.","Computed automatically."),
 I("ok","إعادة تقييم العملة والتكلفة المضافة","FX revaluation and landed cost","إعادة تقييم الأرصدة بالعملة الأجنبية وتحميل التكلفة المضافة على المخزون.","Revaluing foreign-currency balances and adding landed cost to inventory.")],[]),
("acc-einvoice","الفوترة الإلكترونية (زاتكا)","E-invoicing (ZATCA)","part","التجهيز مكتمل جزئيًا؛ والإرسال الفعلي مُعطَّل ولا نعلنه متاحًا.","Preparation is partly in place; live submission is switched off and not announced as available.",[
 I("ok","تجهيز الفاتورة وتجزئتها وتسلسلها","Preparing, hashing and chaining invoices","تجهيز الفاتورة وفحصها بتسلسل موثّق.","Invoice preparation and validation with a documented sequence."),
 I("part","دعم الشهادة في ثلاث بيئات","Certificate support in three environments","تجريبية ومحاكاة وإنتاج.","Sandbox, simulation and production.")],
 [("الإرسال الفعلي للبوابة مُعطَّل ولم يثبت تجريبه","Live gateway submission is switched off and has not been proven in use")]),
("acc-reports","التقارير والتحليل","Reports and analysis","ok","من القوائم المالية إلى منشئ التقارير ولوحة تحكم المؤشرات.","From financial statements to a report builder and an indicator dashboard.",[
 I("ok","التدفق النقدي والتجميع الموحّد","Cash flow and consolidation","تقارير مالية وموحّدة.","Financial and consolidated reports."),
 I("ok","منشئ التقارير ولوحة التحكم","Report builder and dashboard","ابنِ تقريرك وتابع مؤشراتك.","Build your own report and follow your indicators."),
 I("ok","الموازنة مقابل الفعلي وتصدير Excel","Budget vs actual and Excel export","مقارنة وتصدير.","Comparison and export."),
 I("part","حزمة الإيضاحات (IFRS)","Notes pack (IFRS)","بنود IFRS 16 وIAS 36 وIFRS 18 وإيضاحات آلية اختيارية.","IFRS 16, IAS 36 and IFRS 18 items and an optional automatic notes pack.")],[]),
("acc-multi","تعدد الشركات والرقابة","Multi-company and control","ok","شركات وكيانات متعددة معزولة، مع صلاحيات وتدقيق.","Multiple isolated companies and entities, with permissions and audit.",[
 I("ok","منتقي الشركات والمبدّل","Company picker and switcher","اختيار شركة أو كل الشركات بعد الدخول، ومبدّل في الشريط العلوي.","Pick one company or all after sign-in, with a top-bar switcher."),
 I("ok","عزل بين الشركات","Company isolation","يشمله فحص آلي بهجوم اختباري.","Covered by an automated attack-style sweep."),
 I("ok","كيانات متعددة وقوائم موحّدة","Multiple entities and consolidated statements","حساب واحد لعدة كيانات.","One account for several entities."),
 I("ok","مطابقة الشركات الشقيقة","Inter-company reconciliation","مطابقة بين شركات المجموعة.","Reconciliation between group companies."),
 I("ok","الأدوار وفصل الواجبات","Roles and segregation of duties","أدوار افتراضية وتقرير فصل الواجبات.","Default roles and a segregation-of-duties report."),
 I("part","سجل التدقيق","Audit trail","سلسلة تدقيق على القيود؛ وشاشة عرض السجل قيد الإصلاح.","An audit chain on journals; the log viewing screen is being fixed.")],[]),
("acc-integration","الربط والتوسع","Integration","part","ما يعمل اليوم بالملفات والمفاتيح، وما نبنيه لاحقًا.","What works today through files and keys, and what we build next.",[
 I("ok","استيراد دليل الحسابات والأطراف وكشف البنك","Import chart of accounts, parties and bank statements","xlsx وcsv.","xlsx and csv."),
 I("ok","مطابقة بنكية آلية","Automatic bank matching","مطابقة الكشف بالدفاتر.","Matching statements to the books."),
 I("ok","استقبال قيود من نظام خارجي بمفتاح","Accepting journals from an external system via a key","نقطة استقبال بمفتاح.","A key-protected intake point."),
 I("part","واجهة برمجية بمفتاح","Key-based API","عمليتان محدودتان اليوم.","Two limited operations today."),
 I("plan","Webhooks وSSO","Webhooks and SSO","مخطط لها.","Planned.")],
 [("الربط المباشر مع مُحكَم HR غير قائم؛ المسار الحالي ملف CSV","Direct linking with Mohkam HR does not exist yet; today it is a CSV file")])]
HR_M=[
("hr-attendance","الحضور","Attendance","ok","سجلات حضور يُحسب منها التأخير والإضافي ويُعاد حسابهما عند التعديل.","Attendance records from which lateness and overtime are computed and recomputed on edits.",[
 I("ok","سجلات الحضور","Attendance records","حضور وانصراف مع حسابات آلية.","Check-in and check-out with automatic calculations."),
 I("ok","التأخير والإضافي","Lateness and overtime","يُحسبان ويُعاد حسابهما تلقائيًا عند تغيّر السجلات.","Computed and recomputed automatically when records change."),
 I("part","ربط جهاز البصمة","Fingerprint device link","عبر وسيط؛ يتوقف الإعداد على الجهاز.","Through a broker; setup depends on the device.")],[]),
("hr-payroll","الرواتب والبدلات والخصومات","Payroll, allowances and deductions","ok","راتب يُحسب لحظيًا عند الفتح أو التعديل، بقسيمة راتب.","Pay computed instantly on open or edit, with a payslip.",[
 I("ok","الأساسي والسكن والنقل والبدلات والإضافي","Basic, housing, transport, allowances, overtime","مكونات الراتب.","The pay components."),
 I("ok","الخصومات","Deductions","غياب وتأخير وسلف وجزاءات وحصة الموظف من التأمينات.","Absence, lateness, advances, penalties and the employee insurance share."),
 I("ok","قسيمة الراتب وتنبيه موعد الصرف","Payslip and pay-date alert","قسيمة لكل موظف وتنبيه قبل الصرف.","A payslip per employee and an alert before pay date.")],
 [("خصم الغياب من الحضور يظهر اقتراحًا ولا يُطبَّق آليًا","Absence deduction from attendance is a suggestion and is not applied automatically")]),
("hr-leave","الإجازات","Leave","part","رصيد الإجازة السنوية بحسب سنوات الخدمة.","Annual leave balance by years of service.",[
 I("ok","استحقاق سنوي بحسب سنوات الخدمة","Annual entitlement by years of service","مع المستخدم والمعلّق والمتبقي.","With used, pending and remaining."),
 I("part","بدل الإجازة غير المستخدمة","Unused-leave pay","يُحسب في التسوية النهائية، وأيام الرصيد تُدخل يدويًا.","Computed in the final settlement; balance days are entered manually.")],
 [("الاستحقاق الشهري المتراكم غير متاح بعد","Monthly accrual is not available yet")]),
("hr-letters","الخطابات","Letters","ok","مركز لإعداد خطابات الموظفين من بياناتهم.","A centre that prepares employee letters from their records.",[
 I("ok","13 نوع خطاب","13 letter types","منها التعريف بالراتب وإخلاء الطرف ونهاية الخدمة.","Including salary certificate, clearance and end of service."),
 I("ok","تنسيق A4","A4 layout","معاينة بتنسيق صفحة A4.","Preview in A4 page layout.")],
 [("تصدير PDF لم نتحقق منه بعد، ونصوص الخطابات تحتاج مراجعتك قبل استخدامها","PDF export is not yet verified by us, and letter wording needs your review before use")]),
("hr-eos","نهاية الخدمة","End of service","part","تُحسب آليًا بمعاملات قابلة للضبط، وتدخل في صافي التسوية النهائية.","Computed with adjustable parameters and included in the net final settlement.",[
 I("part","حساب نهاية الخدمة","End-of-service calculation","بمعاملات قابلة للضبط.","With adjustable parameters."),
 I("ok","صافي التسوية النهائية","Net final settlement","مع بدل الإجازة والسلف.","Together with leave pay and advances.")],
 [("المعاملات تحتاج مراجعة قانونية قبل الاعتماد عليها","The parameters need legal review before being relied on")]),
("hr-gov","المنصات الحكومية","Government platforms","exp","ملفات تصدير جاهزة للرفع، وليست ربطًا مباشرًا.","Export files ready to upload – not a direct link.",[
 I("exp","ملف حماية الأجور (مدد)","Wage Protection (Mudad) file","CSV أو Excel، وقالب جماعي، مع فحص آيبان وهوية قبل التصدير.","CSV or Excel and a bulk template, with IBAN and ID checks before export."),
 I("exp","ملف التأمينات","Insurance file","CSV أو Excel بالأساس والحصص؛ لم تُطابَق أعمدته مع قالب البوابة.","CSV or Excel with base and shares; columns not yet matched to the portal template."),
 I("part","قوى","Qiwa","مطابقة داخلية فقط دون اتصال بالمنصة.","Internal matching only, with no connection to the platform."),
 I("part","نطاقات","Nitaqat","حساب نسبة السعودة المتوقعة من حدود يضعها المالك.","Expected Saudization ratio from thresholds the owner sets."),
 I("plan","مقيم وغيرها","Muqeem and others","مخطط لها.","Planned.")],
 [("الربط المباشر بالمنصات الحكومية غير قائم، ويحتاج اعتمادًا رسميًا","Direct government-platform linking does not exist; it needs official approval")]),
("hr-integration","الربط والتوسع","Integration","part","استيراد وتصدير وأرشفة تعمل اليوم، والواجهات المفتوحة لاحقًا.","Import, export and archiving work today; open interfaces come later.",[
 I("ok","استيراد Excel بقوالب","Excel import templates","بفحص حجم وصفوف.","With size and row checks."),
 I("ok","تصدير CSV وExcel وأرشيف الشركة","CSV/Excel export and a company archive","أرشيف ZIP مع استعادة.","ZIP archive with restore."),
 I("exp","قيد الرواتب إلى ACC","Payroll journal to ACC","ملف CSV لقيد متوازن: مصروفات بحسب القسم ومستحقات.","A CSV file for a balanced entry: expenses by department and accruals."),
 I("part","الموصّلات","Connectors","وسيط البصمة وقنوات إشعار اختيارية.","Fingerprint broker and optional notification channels.")],
 [("لا توجد واجهة برمجية عامة ولا مفاتيح للعملاء ولا Webhooks حاليًا","There is currently no public API, no customer keys and no webhooks")]),
("hr-compliance","الامتثال","Compliance","ok","أداة تقرأ بياناتك وتنبّه إلى الفجوات قبل زيارة مكتب العمل.","A tool that reads your data and flags gaps before a labour-office visit.",[
 I("ok","مفتش جاهزية زيارة مكتب العمل","Labour-office readiness inspector","قراءة فقط، دون تعديل بياناتك.","Read-only; it never changes your data."),
 I("part","نسبة السعودة المتوقعة","Expected Saudization ratio","من حدود يدخلها المالك.","From thresholds the owner enters.")],
 [("لا نذكر نسبًا أو أحكامًا نظامية قبل التحقق منها رسميًا","We state no rates or legal rules before they are officially verified")])]
PN={"acc":("مُحكَم ACC للمحاسبة","Mohkam ACC – Accounting"),"hr":("مُحكَم HR للموارد البشرية","Mohkam HR – Human Resources")}
for prod,group in (("acc",ACC_M),("hr",HR_M)):
    pa,pe=PN[prod]
    for slug,ta,te,s,la,le,items,gaps in group:
        tl='<div class="tl">'+''.join(f'<div class="it {k}" style="animation-delay:{j*60}ms"><b>{bi(a,e)}</b> {st(k)}<p>{bi(d,f)}</p></div>' for j,(k,a,e,d,f) in enumerate(items))+'</div>'
        gp=''.join(f'<li>{bi(a,e)}</li>' for a,e in gaps)
        gapbox=f'<div class="gap"><b>{bi("ما يجب أن تعرفه","What you should know")}</b><ul style="padding-inline-start:20px">{gp}</ul></div>' if gaps else ''
        rel=''.join(f'<li><a href="{x[0]}.html">{bi(x[1],x[2])}</a></li>' for x in group if x[0]!=slug)
        rail=f'<aside class="rail"><h4>{bi("حالة الوحدة","Module status")}</h4><div class="big">{st(s)}</div><h4>{bi("المنتج","Product")}</h4><div class="big" style="font-size:18px"><a href="{prod}.html">{bi(pa,pe)}</a></div><h4>{bi("وحدات أخرى","Other modules")}</h4><ul>{rel}</ul></aside>'
        ill=f'<div class="illus">{MOCK_ACC if prod=="acc" else MOCK_HR}<p style="font-size:14px;color:var(--mu);margin:10px 0 26px">{bi("رسم توضيحي وليس لقطة من البرنامج.","An illustration, not a screenshot of the product.")}</p></div>'
        if prod=="hr": ill = SHOT_P if slug=="hr-payroll" else SHOT_D
        if prod=="acc" and slug in ("acc-invoices","acc-reports","acc-tax","acc-multi","acc-integration"): ill = {"acc-invoices":SHOT_AI,"acc-reports":SHOT_AR,"acc-tax":SHOT_AT,"acc-multi":SHOT_AM,"acc-integration":SHOT_AN}[slug]
        body=(f'<div class="mod">{rail}<div><p class="lead" style="margin-top:0">{bi(la,le)}</p>{ill}<h2 style="font-size:26px">{bi("ما يقدمه فعلًا","What it does today")}</h2>{tl}{gapbox}'
              +note("هذه الحالات من مراجعة الكود واختبارات آلية وتجربة محدودة، وتُعاد مراجعتها قبل أي إطلاق تجاري. المخرجات النظامية والمحاسبية تساعد المستخدم، وهو المسؤول عن مراجعتها.","These statuses come from code review, automated tests and limited use, and are re-checked before any commercial launch. Statutory and accounting outputs assist the user, who remains responsible for reviewing them.")+'</div></div>')
        page(slug,ta,te,la,le,body,("modules","كل الوحدات","All modules"),f"{ta} في {pa}: ما يعمل اليوم وحالته الفعلية.")
mi=''
for prod,mk,group in (("acc","A",ACC_M),("hr","H",HR_M)):
    pa,pe=PN[prod]
    mi+=f'<section class="{"alt" if prod=="hr" else ""}"><div class="w"><div class="grpt"><span class="ic">{mk}</span><h3>{bi(pa,pe)}</h3></div><div class="mgrid">'+''.join(f'<a class="mc" href="{x[0]}.html"><h3>{bi(x[1],x[2])}</h3><p>{bi(x[4],x[5])}</p>{st(x[3])}</a>' for x in group)+'</div></div></section>'
page('modules','الوحدات','Modules','صفحة لكل وحدة، بحالتها الفعلية وما لم يكتمل.','A page for every module, with its actual status and what is not finished.',mi,("features","جدول الميزات الكامل","Full feature table"),"وحدات مُحكَم ACC وHR بحالة كل منها.")
def case(ta,te,sa,se,pa,pe,ua,ue):
    return f'<div class="case"><span class="tagc">{bi("سيناريو توضيحي","Illustrative scenario")}</span><h3>{bi(ta,te)}</h3><div class="cols3"><div><b>{bi("الموقف","Situation")}</b>{bi(sa,se)}</div><div><b>{bi("ما يخدمه في مُحكَم","What helps in Mohkam")}</b>{bi(pa,pe)}</div><div><b>{bi("ما نحرص على قوله","What we are careful to say")}</b>{bi(ua,ue)}</div></div></div>'
cs=case("شركة مقاولات متوسطة","A mid-sized contracting company","عشرات الموظفين، ورواتب وبدلات تتغير كل شهر، وتُحسب في جداول.","Dozens of staff, pay and allowances that change monthly, calculated in spreadsheets.","الرواتب والبدلات والخصومات تُحسب لحظيًا مع قسيمة راتب، وملف حماية الأجور جاهز للرفع بفحص آيبان.","Pay, allowances and deductions are computed instantly with a payslip, and a Wage Protection file is ready to upload with IBAN checks.","الرفع إلى المنصة يتم يدويًا من الملف، فلا ربط مباشر بالمنصات الحكومية.","The upload to the platform is manual from the file; there is no direct government link.")
cs+=case("مجموعة من ثلاث شركات","A group of three companies","كل شركة في ملف، والإقفال يتأخر، ولا رؤية موحدة.","Each company in its own file, closing runs late and there is no single view.","كيانات متعددة معزولة في حساب واحد، ومطابقة بين الشركات الشقيقة، وقوائم موحّدة وتقرير فصل الواجبات (ACC).","Isolated entities in one account, sister-company reconciliation, consolidated statements and a segregation-of-duties report (ACC).","العزل تشمله فحوص آلية، ولا نذكر أرقام أداء لم تُقَس.","Isolation is covered by automated tests; we quote no performance figures we have not measured.")
cs+=case("متجر يريد ضبط المخزون","A retailer tightening inventory control","أصناف في عدة مستودعات وحاجة لمعرفة التكلفة بدقة.","Items across several warehouses and a need to know cost precisely.","متوسط مرجّح ومستودعات وتحويلات وجرد ودفعات وFIFO، وتكلفة المباع آلية.","Weighted average, warehouses, transfers, counts, batches and FIFO, with automatic cost of goods sold.","استلام البضاعة والمطابقة الثلاثية والباركود ووحدات القياس غير متاحة بعد.","Goods receipt, three-way match, barcodes and units of measure are not available yet.")
cs+=case("منشأة تستعد لزيارة مكتب العمل","An establishment preparing for a labour-office visit","أوراق متفرقة وتواريخ تنتهي دون انتباه.","Scattered papers and dates that expire unnoticed.","مفتش جاهزية يقرأ بياناتك ويرصد الفجوات دون تعديلها، وتنبيهات قبل انتهاء الإقامات والتراخيص.","A readiness inspector reads your data and flags gaps without changing it, with alerts before residencies and licences expire.","لا نذكر أحكامًا أو نسبًا نظامية قبل التحقق منها رسميًا.","We state no legal rules or rates before they are officially verified.")
cs='<section class="tint"><div class="w"><p class="lead">'+bi("سيناريوهات مصوغة لتصوّر الاستخدام، وليست قصص عملاء. لا نذكر عميلًا ولا نتيجة قبل أن يكون لدينا عميل حقيقي موافق.","Scenarios written to picture usage, not customer stories. We name no customer and quote no result until we have a real customer who consents.")+'</p>'+cs+'</div></section>'
page('cases','سيناريوهات','Scenarios','كيف قد يخدمك مُحكَم في مواقف واقعية.','How Mohkam could serve you in realistic situations.',cs,("contact","اطلب عرضًا تجريبيًا","Request a demo"),"سيناريوهات توضيحية لاستخدام مُحكَم.")
