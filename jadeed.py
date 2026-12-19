"""Public Jadeed case study, generated in Arabic and English."""

def case_study(t, home, tags, icon):
    process = [
        ('كيف نختار ما نبنيه؟', 'How we choose what to build',
         'بدأنا بقصص المستخدمين. جمعنا احتياجات العميل والتاجر والمشرف في 23 حالة استخدام للنسخة الأولى. نحدّد من يبدأ كل مهمة ومتى تكتمل، ونفصل ما يحتاجه إطلاق النسخة الأولى عمّا يمكن تأجيله.',
         'We started with user stories and scoped the first release to 23 use cases across customers, merchants and administrators. For each task we identify who starts it and what counts as success. That gives us a way to separate launch needs from later improvements.'),
        ('كيف نوزّع العمل؟', 'How we split the work',
         'وزّعنا التحليل بين مجموعات عمل. تناولت مجموعة الحسابات والتحقّق من التجّار، وأخرى المتاجر والمنتجات، وثالثة الموقع والسلة والطلبات. أراجع نقاط التقاء هذه المهام، مثل ما يمكن للعميل رؤيته قبل اعتماد متجر التاجر.',
         'We divided the analysis among squads covering accounts and merchant verification, stores and products, and location, cart and orders. I look at where their work meets, such as what a customer can see before a merchant’s store is approved.'),
        ('كيف نكتشف النواقص؟', 'How we find gaps',
         'نكتب المسار المعتاد والبدائل لكل حالة. يوضّح مخطط النشاط الخيارات المتاحة، ويبيّن مخطط التسلسل متى تتبادل الواجهة والخادم البيانات. ونستخدم مخطط الحالات لمراجعة تغيّر حالة الطلب وتحديد من يستطيع تنفيذ كل خطوة.',
         'We document the main path and alternatives. Activity diagrams show the choices a user can make. Sequence diagrams show when the interface and server exchange data. State diagrams help us check who can move an order from one stage to the next.'),
        ('ماذا أراجع قبل الدمج؟', 'What I check before merging',
         'يعمل الفريق على فروع منفصلة في GitHub. في مراجعة طلب إنشاء متجر، قارنت مخططات النشاط والتسلسل بالمتطلبات قبل اعتماد التعديلات ودمجها. المهم أن يتفق ما يراه التاجر مع القرار الذي يتخذه المشرف.',
         'The team works in separate GitHub branches. When I reviewed the store creation flow, I checked the activity and sequence diagrams against the requirements before merging the changes. The merchant’s view needs to reflect the administrator’s decision.')
    ]
    plan = [
        ('اكتشاف المتاجر', 'Store discovery',
         'نبدأ في Flutter بشاشة لاختيار المنطقة وقائمة تعرض المتاجر القريبة. نختبر اختيار المنطقة يدويًا عند رفض إذن الموقع، ونعرض حالة واضحة إذا لم توجد متاجر.',
         'Start with a small Flutter flow. A customer chooses an area and sees nearby stores. Test manual selection when location access is denied and display a clear empty state when no stores are available.'),
        ('فتح المتجر ونشر المنتجات', 'Opening a store and listing products',
         'نربط طلب التاجر بلوحة مراجعة الإدارة. نتحقق من أن المتجر ينتظر الاعتماد قبل ظهوره، ثم نختبر إضافة منتج وتعديل بياناته ومراجعة ما يظهر للعميل.',
         'Connect the merchant’s application to the admin review panel. Check that the store waits for approval, then test adding and editing a product and verify the customer-facing listing.'),
        ('من السلة إلى التسليم', 'From cart to delivery',
         'نربط السلة بإرسال الطلب واستقباله لدى التاجر. نختبر بقاء كميات المنتجات بعد إغلاق التطبيق، وتطابق حالة الطلب عند الطرفين عندما يبدأ التاجر التنفيذ أو يؤكد التسليم.',
         'Connect the cart to order submission and the merchant’s incoming orders. Test whether quantities persist after closing the app and whether both sides see consistent status changes through delivery.'),
        ('التجربة والتحسين', 'Testing and iteration',
         'نجرّب الرحلة على هواتف فعلية، ونراجع حالات انقطاع الاتصال وإعادة المحاولة. نرتّب الملاحظات حسب تأثيرها على إتمام الطلب، ثم نعيد اختبار المسارات المتأثرة قبل توسيع التجربة.',
         'Try the journey on physical devices, including connection loss and retries. Prioritize feedback by its impact on completing an order, then retest affected flows before expanding the pilot.')
    ]
    def timeline(items):
        rows = ''.join(f'<li><h3>{t(a,b)}</h3><p>{t(c,d)}</p></li>' for a,b,c,d in items)
        return f'<ol class="timeline">{rows}</ol>'

    return f"""
<article class="wrap market">
  <a class="link" href="{home}#jadeed">{icon('case')}{t('العودة إلى المشاريع','Back to projects')}</a>
  <div class="market-lead">
    <div class="intro">
      <span class="kicker">{t('قائد الفريق · قيد التطوير','Team lead · In development')}</span>
      <h1>{t('منصة جديد','Jadeed Market')}</h1>
      <h2>{t('كيف يلتقي العميل والتاجر والمشرف في تجربة واحدة؟','One order, three perspectives')}</h2>
      <p>{t('أقود فريق تطوير منصة تجارة إلكترونية متعدّدة التجّار. نخطط لتطبيق موبايل باستخدام Flutter وDart يربط العميل بالمتاجر القريبة، ويتيح للتاجر إدارة منتجاته وطلباته، مع لوحة مستقلة للإدارة.','I lead the team building a multi-vendor marketplace. We plan to use Flutter and Dart for a mobile experience that connects shoppers with nearby stores and helps merchants manage products and orders. Administrators will use a separate dashboard.')}</p>
      {tags('Flutter','Dart','Agile','UML')}
      <div class="row"><a class="btn" href="#agile">{t('كيف نعمل بمنهجية Agile','Our Agile process')}</a>
      <a class="link" href="#plan">{t('خطة التطوير','Development plan')}</a></div>
    </div>
    <aside class="roles" aria-label="{t('الأدوار في المنصة','Marketplace roles')}">
      <div>{icon('case')}<h3>{t('التاجر','Merchant')}</h3><p>{t('يطلب فتح متجر، ويضيف المنتجات بعد اعتماده.','Applies to open a store and lists products once approved.')}</p></div>
      <div>{icon('db')}<h3>{t('المشرف','Administrator')}</h3><p>{t('يتحقق من التاجر ويراجع طلب فتح المتجر.','Verifies the merchant and reviews the store application.')}</p></div>
      <div>{icon('mobile')}<h3>{t('العميل','Customer')}</h3><p>{t('يكتشف متجرًا قريبًا ويختار منتجاته ويتابع طلبه.','Finds a nearby shop, selects products and tracks the order.')}</p></div>
    </aside>
  </div>
  <section class="chapter" id="agile">
    <div class="chapter-title"><span class="kicker">{t('ما أنجزناه في التحليل','Analysis to date')}</span>
    <h2>{t('كيف نعمل بمنهجية Agile؟','How we work with Agile')}</h2>
    <p>{t('نقسّم العمل إلى مهام صغيرة يمكن للفريق مراجعتها وتعديلها. بصفتي قائد الفريق، أربط بين احتياج المستخدم وما يتفق عليه المصمّم والمطوّر قبل التنفيذ.','We break the work into small, reviewable tasks. As team lead, I connect the user’s need to the behavior designers and developers agree on before implementation.')}</p></div>
    {timeline(process)}
  </section>
  <section id="example" class="example">
    <div>
      <span class="kicker">{t('قصة مستخدم من المشروع','A user story from Jadeed')}</span>
      <h2>{t('ماذا لو رفض العميل إذن الموقع؟','What if a shopper denies location access?')}</h2>
      <p>{t('يريد العميل تصفّح المتاجر القريبة، وقد يفضّل عدم مشاركة موقعه الدقيق. لذلك وثّقنا مسارين لاختيار المكان، وأعددنا مخططات توضّح كيف يصل كلاهما إلى عرض المتاجر.','A shopper wants to browse nearby stores without necessarily sharing a precise location. We documented two ways to select a location and mapped how both lead to store discovery.')}</p>
      <h3>{t('معيار القبول المقترح','Proposed acceptance test')}</h3>
      <p>{t('عندما يرفض العميل الإذن ويختار منطقة يدويًا، يجب أن تظهر نتائج المنطقة المختارة دون طلب الإذن مجددًا. وإذا غيّر المنطقة، يجب تحديث النتائج.','After declining permission, the shopper can select an area and see results without another permission prompt. Changing the area should update the results.')}</p>
      <details><summary>{t('كيف نحوّل القصة إلى مهام؟','How would we break this story down?')}</summary>
        <p>{t('في التطبيق نجهّز شاشة الاختيار وحالات التحميل والنتائج الفارغة. في الخادم نحدّد طريقة البحث حسب المنطقة أو الإحداثيات. ثم نختبر المسارين معًا. إذا أعاد التطبيق طلب الإذن بعد اختيار المنطقة، نعيد المهمة للتصحيح قبل اعتمادها.','On mobile, build the selector, loading state and empty results. On the server, define how to search by area or coordinates. Test both paths together. If the app asks again for permission after a manual selection, return the task for correction before accepting it.')}</p>
      </details>
    </div>
    <div class="walkthrough">
      <div class="demo-caption">{icon('mobile')}{t('مثال تفاعلي لتوضيح السلوك','Interactive example')}</div>
      <fieldset>
        <legend>{t('اختر ردّ العميل على طلب الإذن','Choose the shopper’s response')}</legend>
        <input type="radio" id="manual" name="permission" checked><label for="manual">{t('رفض الإذن','Deny access')}</label>
        <input type="radio" id="gps" name="permission"><label for="gps">{t('سماح','Allow access')}</label>
        <ol class="route manual">
          <li>{t('يعرض التطبيق اختيار المنطقة يدويًا.','Offer manual area selection.')}</li>
          <li>{t('يختار العميل المحافظة أو المنطقة.','The shopper chooses a region or area.')}</li>
          <li>{t('تظهر متاجر المنطقة المختارة.','Show stores in the selected area.')}</li>
        </ol>
        <ol class="route gps">
          <li>{t('يحصل التطبيق على الموقع بإذن العميل.','Use the location with permission.')}</li>
          <li>{t('تُحسب المسافة إلى المتاجر.','Calculate distances to stores.')}</li>
          <li>{t('تظهر المتاجر الأقرب أولًا.','Show the closest stores first.')}</li>
        </ol>
      </fieldset>
      <small>{t('محاكاة تعليمية لا تطلب موقعك ولا تجمع بيانات.','Illustration only. No location request or data collection.')}</small>
    </div>
  </section>
  <section class="chapter" id="plan">
    <div class="chapter-title">
      <span class="kicker">{t('الخطوات المقبلة','Planned work')}</span>
      <h2>{t('خطة تطوير تطبيق الموبايل','Mobile development plan')}</h2>
      <p>{t('هذا ترتيب مقترح لدورات التطوير، قابل للتعديل بعد كل مراجعة. في بداية كل دورة (Sprint)، نختار من قائمة الأولويات هدفًا واحدًا قابلًا للتجربة، ونتفق على البيانات التي يتبادلها التطبيق والخادم ومعايير القبول. في الختام نعرض ما يعمل، ونراجع ما أعاق الفريق، ثم نعدّل الأولويات للدورة التالية.','This proposed sequence can change after each review. Each sprint starts with a testable goal, the data the app and server need to exchange, and acceptance criteria. At the end we plan to demo the working flow, identify blockers and reprioritize the backlog.')}</p>
    </div>
    {timeline(plan)}
  </section>
  <div class="market-end row"><a class="btn" href="{home}#contact">{t('تواصل معي','Contact me')}</a>
    <a class="link" href="{home}#jadeed">{t('العودة إلى المشاريع','Back to projects')}</a>
  </div>
</article>"""
