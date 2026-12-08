# موقع مُحكَم — تسليم (2026-12-05)

## ربط mohkamerp.com (6/12/26) — يحل محل ما يخالفه أدناه
- المستودع الجديد للموقع: `hassanmelhadry-collab/mohkamerp-site` (عام)؛ الموقع في جذره والمصدر في `_source/`. `BASE=https://mohkamerp.com/`.
- البناء والنشر من `_source/`: `python3 src/build.py v5 out && python3 tools/check.py "$PWD/out" /tmp/shots && cp -r out/* .. && git add .. && git commit && git push origin main` (لا يُحذف `../CNAME`).
- Pages: من `main` / الجذر، الدومين `mohkamerp.com`، والدومين موثّق في إعدادات الحساب. لا دومين على مستودع الحساب، ولم يُمس ACC ولا HR.
- DNS في Namecheap: 4 سجلات A و4 AAAA وCNAME لـwww وTXT للتوثيق. حُذف سجلا صفحة الانتظار (السجلات السابقة في القسم التالي). SPF البريد لم يُمس.
- الفحص (6/12): `http://mohkamerp.com` يعمل (الرئيسية، hr، terms وprivacy وsitemap وrobots = 200، و_source = 404)؛ روابط ACC وHR على github.io تفتح، وassetlinks = 200. الفحص المحلي 38 صفحة بلا مشاكل.
- **اكتمل (6/12 نحو 01:05):** الشهادة صدرت وEnforce HTTPS مفعّل؛ http وwww يتحولان إلى https://mohkamerp.com؛ 38 صفحة وملفاتها = 200 و_source = 404؛ روابط ACC وHR وassetlinks = 200.
- صفحات `/mohkam/` القديمة (38) صارت تحويلًا (مستودع الحساب، الإيداع d32af96). للرجوع: `git revert d32af96` هناك.
- Netlify: رُفع التحويل المباشر 6/12 23:22 من `_source/netlify-redirect/`.

## سجلات Namecheap قبل التعديل (للتراجع فقط؛ من المالك 7/12)
- CNAME لـ`www` إلى `parkingpage.namecheap.com.` (TTL 30 دقيقة).
- URL Redirect (Unmasked) لـ`@` إلى `http://www.mohkamerp.com/`.
- TXT لـ`@` (من إعدادات البريد، لم يُمس): `v=spf1 include:spf.efwd.registrar-servers.com ~all`.
- DNSSEC غير مفعّل.
- الدومين مكتمل (HTTPS وwww)، فلا يُنفَّذ شيء من خطة الربط.

## البريد الرسمي والصفحات الرسمية (7/12، من المالك)
- العناوين: support@mohkamerp.com (الدعم)، sales@mohkamerp.com (المبيعات والعروض)، info@mohkamerp.com (استفسارات عامة وقانونية وثغرات). لم يُجرَّب إرسال فعلي من هنا؛ التأكد من إعدادات Namecheap لم يتم بعد.
- المصدر: `src/official.py` (يُنفَّذ من build.py): صفحة تواصل، تذييل بالبريد والواتساب وحالة المنتجين، 404 (noindex وخارج sitemap)، favicon وog-image (صارت عربية 8/12 بخط Tajawal من `fonts/` برخصة OFL)، JSON-LD لـOrganization في الرئيسية، ملاحظات الدعم والمبيعات والأمان، و`.well-known/security.txt` (ينتهي 2027-12-07 فيُجدَّد قبله).
- `_config.yml` فيه `include: [".well-known"]` ليُنشر المجلد على Pages. النسخ للجذر بـ `cp -r out/. ..` (النقطة مهمة) ولا يُنشر `_source/out` (في .gitignore).
- الشروط والخصوصية: مسودة، وفيهما info@ للأمور القانونية.


## الروابط
- العام: https://mohkamerp.com/
- النسخة الخاصة (Artifact، قد تكون أقدم): https://claude.ai/artifact/Do7RSGuYS1oayX289CBHai
- الملفات المنشورة: جذر هذا المستودع (38 صفحة).

## البناء والفحص والنشر (من داخل `_source/`)
    python3 src/build.py v5 out
    python3 tools/check.py "$PWD/out" /tmp/shots     # يحتاج playwright وchromium
    cp -r out/* .. && git add .. && git commit && git push origin main    # لا يُحذف ../CNAME

- `v5/`: مدخلات القالب (الصفحات الأساسية وCSS وJS ورسوم SVG). البناء يعتمد عليها.
- `src/build.py` و`src/modules.py` و`src/extra.css`: المحتوى المضاف وتصحيحات العبارات (قاموس FIX).

## قواعد المحتوى
- تحت الاسم: «إدارة سهلة.. وقرار محكم» / Easy Management, Precise Decision فقط.
- لا ادعاءات غير مثبتة ولا أرقام عملاء. كل ميزة بحالتها. الرسوم «توضيحية».
- الشروط والخصوصية «مسودة». لا أسرار ولا بيانات دخول (المستودع عام).
- مجلد يبدأ بـ `_` لا يُنشر على Pages، لكنه مرئي لمن يتصفح المستودع.

## الفحص المنفذ
- محليًا: 38 صفحة × عروض 360/390/1024/1280 × عربي وإنجليزي: لا أخطاء JS ولا تمرير أفقي ولا روابط داخلية مكسورة. الخطوط الخارجية محجوبة أثناء الفحص.
- على الرابط العام: الرئيسية فُتحت، وملفات النسخة الأولى (38) ردّت 200.

## دفعة 5/12 الثانية
- لقطات HR حقيقية ببيانات تجريبية (`_source/shots/`، مقصوصة من لقطات مستودع hr-cloud المؤرخة 3/11، دون اسم المستخدم). تُحدَّث عند توحيد الواجهة.
- صفحتا `terms.html` و`privacy.html` بالعربية والإنجليزية، «مسودة قيد المراجعة القانونية» (المصدر `src/legal.py`).
- canonical وog:url وsitemap وrobots.txt على mohkamerp.com.
- Netlify القديم: تحويل إلى الرابط الجديد (ملفات `_source/netlify-redirect/`).

## المتبقي
- لقطات 7/12 (من الديمو الحالي ببطاقة دور، مقصوصة بالتكبير، ببيانات تجريبية وبلا اسم المستخدم): ACC: لوحة التحكم، فواتير المبيعات، التقارير، تقرير الضريبة، تبديل الشركات. HR (ديمو `hassanmelhadry-collab.github.io/hr-cloud/demo/` ببطاقة «مدير HR»): لوحة التحكم ومسير الرواتب. ظاهرة في الرئيسية وacc وhr وصفحات الوحدات acc-invoices وacc-reports وacc-tax وacc-multi وhr-payroll.
- ما زال برسم توضيحي: acc-inventory (مخزون الديمو فارغ)، acc-einvoice، acc-integration. صورة HR للجوال `hr-payroll-m.jpg` من 3/11 ولم تُحدَّث.
- مراجعة محامٍ للشروط والخصوصية.
- البريد الرسمي، Google Search Console (إضافة mohkamerp.com وإرسال sitemap.xml) بانتظار المالك.
- `.nojekyll` غير مضاف عمدًا (إضافته تنشر `_source`).

## 8/12
- صورة المشاركة بالعربية، وتباين الأزرار والرابط الحالي وزر واتساب وأرقام الشريط (WCAG AA)، وأسماء وصول لحقول نموذج التواصل.
- فحص axe (390 و1280، عربي وإنجليزي): بقي سطر العبارة تحت الشعار فقط (4.45 مقابل 4.5) ولم يُغيَّر لأنه جزء من الشعار. رأس الجوال 110px.
- صورة HR للجوال لم تُحدَّث: مسير الرواتب في ديمو HR (35cba9d) يبتر المبالغ على 360 و390 و430. تُلتقط بعد إصلاح البرنامج.

## الخدمة الذاتية (8/12 مساءً)
- `src/selfserve.py` ينتج order.html (اطلب/اشترك) وhelp.html (مركز المساعدة) وpay-test.html (دفع تجريبي، noindex وغير مربوط وخارج sitemap).
- الطلبات: `public.site_request_submit(p jsonb)` في قاعدة ACC (mohkam-accounts)، يملكها ويعدّلها فريق ACC، والجدول `acc.site_requests` لا يقرأه الزائر. HR لا ينشئ جدولًا ثانيًا. أي تغيير في الحقول يُنسَّق مع ACC.
- عند تعذّر الإرسال تعرض الصفحة واتساب والبريد معبأين، فلا يضيع الطلب.
- فحص حي 8/12: طلب اختبار R-3C85A52A (اسم الشركة «اختبار — تجاهل هذا الطلب») وصل إلى الجدول بحالة new.
- حدود الخادم: إعادة الطلب خلال 10 دقائق ترجع المرجع نفسه، 3 طلبات يوميًا للجوال، 30 في الساعة و150 في اليوم إجمالًا.
- الدفع: Paddle sandbox فقط (رمز test_ ومعرّف pri_)، لا مال حقيقي ولا أسعار قبل اعتماد المالك واكتمال الكيان القانوني.
- `google761e914cfd57855b.html` في جذر المستودع لتحقق Search Console: لا يُحذف. sitemap.xml أُرسلت وحالتها Success.
