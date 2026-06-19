import json

base_html = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__TITLE__</title>
    <meta name="description" content="__META__">
    <link rel="icon" type="image/png" href="./Logo-REKAB-removebg-preview.png">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="css/styles.css">
    <style>
        .service-hero {
            padding-top: 140px;
            padding-bottom: 80px;
            background: linear-gradient(rgba(10, 37, 64, 0.8), rgba(10, 37, 64, 0.8)), url('__IMAGE__') center/cover;
            color: white;
            text-align: center;
        }
        .service-hero h1 { color: white; font-size: clamp(2.5rem, 5vw, 4rem); margin-bottom: 1rem; }
        .service-content { padding: 4rem 0; }
        .intro-text { font-size: 1.2rem; line-height: 1.8; color: var(--text-dark); margin-bottom: 2rem; max-width: 800px; margin-left: auto; margin-right: auto; text-align: center; }
        .features-list { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem; margin: 3rem 0; list-style: none; }
        .features-list li { background: var(--bg-off-white); padding: 1.5rem; border-radius: 10px; display: flex; align-items: center; gap: 1rem; font-weight: 600; }
        .features-list i { color: var(--secondary); font-size: 1.5rem; }
        .faq-section { margin-top: 4rem; background: var(--bg-off-white); padding: 3rem; border-radius: 15px; }
        .faq-item { margin-bottom: 1.5rem; }
        .faq-item h3 { color: var(--primary); margin-bottom: 0.5rem; }
        .cta-section { text-align: center; margin-top: 4rem; }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <a href="index.html" class="logo">
                <img src="./Logo-REKAB-removebg-preview.png" alt="rekab-logo" /> ركاب <span>للسفر</span>
            </a>
            <ul class="nav-links">
                <li><a href="index.html#home">الرئيسية</a></li>
                <li><a href="index.html#services">خدماتنا</a></li>
                <li><a href="index.html#packages">الباقات السياحية</a></li>
                <li><a href="corporate.html">خدمات الشركات B2B</a></li>
                <li><a href="blogs.html">المدونة</a></li>
                <li><a href="index.html#reviews">آراء العملاء</a></li>
            </ul>
            <a href="https://wa.me/966503563555" target="_blank" class="btn btn-whatsapp hide-mobile">
                <i class="fa-brands fa-whatsapp"></i> تواصل معنا
            </a>
            <div class="mobile-menu-btn">
                <i class="fa-solid fa-bars"></i>
            </div>
        </div>
    </nav>

    <section class="service-hero">
        <div class="container">
            <h1>__H1__</h1>
        </div>
    </section>

    <section class="service-content container">
        <p class="intro-text">__INTRO__</p>
        
        <h2 style="text-align: center;">ماذا تشمل خدمتنا؟</h2>
        <ul class="features-list">
            __FEATURES__
        </ul>

        <div class="faq-section">
            <h2 style="text-align: center; margin-bottom: 2rem;">الأسئلة الشائعة</h2>
            __FAQ__
        </div>

        <div class="cta-section">
            <h2>هل أنت مستعد للبدء؟</h2>
            <p>تواصل معنا الآن للحصول على أفضل العروض والأسعار التنافسية.</p>
            <a href="https://wa.me/966503563555?text=__WA_TEXT__" target="_blank" class="btn btn-whatsapp" style="margin-top: 1rem; font-size: 1.2rem; padding: 1rem 2.5rem;">
                <i class="fa-brands fa-whatsapp"></i> احجز الآن عبر الواتساب
            </a>
        </div>
    </section>

    <!-- Floating WhatsApp Button -->
    <a href="https://wa.me/966503563555" target="_blank" class="floating-whatsapp" title="تواصل معنا عبر واتساب">
        <i class="fa-brands fa-whatsapp"></i>
    </a>

    <!-- Custom JS -->
    <script type="module" src="js/main.js"></script>
</body>
</html>
"""

pages = [
    {
        "filename": "حجز-تذاكر-طيران-الرياض.html",
        "title": "حجز تذاكر طيران من الرياض — أسعار مميزة",
        "meta": "احجز تذاكرك على أفضل الخطوط الجوية الدولية والمحلية من الرياض مع ركاب للسفر. أسعار تنافسية وخدمة فورية عبر الواتساب",
        "h1": "حجز تذاكر طيران دولية ومحلية من الرياض",
        "image": "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "نحن في وكالة ركاب للسفر والسياحة بالرياض ندرك أهمية راحتك ووقتك، لذلك نقدم لك خدمة حجز تذاكر الطيران للرحلات الدولية والمحلية بأفضل الأسعار المتاحة. سواء كنت تخطط لرحلة عمل عاجلة أو عطلة عائلية للاسترخاء، فريقنا مستعد لتوفير خيارات طيران متعددة تتناسب مع ميزانيتك وتفضيلاتك. نتعامل مع كبرى شركات الطيران العالمية لنضمن لك تجربة سفر سلسة، آمنة، ومريحة من لحظة الإقلاع وحتى الوصول.",
        "features": ["<li><i class='fa-solid fa-plane-departure'></i> حجوزات على جميع الخطوط العالمية</li>", "<li><i class='fa-solid fa-tags'></i> أسعار تنافسية وعروض حصرية</li>", "<li><i class='fa-solid fa-headset'></i> دعم فني على مدار الساعة</li>", "<li><i class='fa-solid fa-exchange-alt'></i> مرونة في تعديل وإلغاء الحجوزات</li>"],
        "faq": """
            <div class="faq-item"><h3>كيف يمكنني حجز تذكرة طيران من الرياض؟</h3><p>ببساطة تواصل معنا عبر الواتساب، وسيقوم فريقنا بتقديم أفضل العروض المتاحة لوجهتك المطلوبة.</p></div>
            <div class="faq-item"><h3>هل توفرون تذاكر طيران مخفضة؟</h3><p>نعم، نحن نبحث دائماً عن أفضل الأسعار والخصومات التي تقدمها شركات الطيران لعملائنا.</p></div>
        """,
        "wa_text": "مرحباً، أريد الاستفسار عن حجز تذاكر طيران"
    },
    {
        "filename": "تأشيرات-السفر.html",
        "title": "استخراج تأشيرات سفر من الرياض — ركاب",
        "meta": "نساعدك في استخراج تأشيرة سفرك إلى أوروبا وأمريكا وآسيا وغيرها. خبرة موثوقة وإجراءات سريعة من الرياض",
        "h1": "خدمة استخراج تأشيرات السفر من الرياض",
        "image": "https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "استخراج التأشيرة لم يعد أمراً معقداً مع وكالة ركاب. نحن نقدم خدمات شاملة لتسهيل استخراج كافة أنواع التأشيرات (الشنغن، الأمريكية، البريطانية، وغيرها) للمواطنين والمقيمين في الرياض. يقوم فريقنا المتخصص بتجهيز المستندات، حجز المواعيد، وتقديم الاستشارات اللازمة لضمان قبول طلبك بأسرع وقت ممكن. وفر وقتك وجهدك ودعنا ننجز هذه المهمة باحترافية تامة.",
        "features": ["<li><i class='fa-solid fa-passport'></i> استخراج تأشيرات الشنغن وأمريكا</li>", "<li><i class='fa-solid fa-file-signature'></i> تجهيز الملفات وتعبئة النماذج</li>", "<li><i class='fa-solid fa-calendar-check'></i> حجز المواعيد في السفارات</li>", "<li><i class='fa-solid fa-user-tie'></i> استشارات متخصصة لتفادي الرفض</li>"],
        "faq": """
            <div class="faq-item"><h3>ما هي التأشيرات التي تقومون باستخراجها؟</h3><p>نساعد في استخراج تأشيرات الشنغن الأوروبية، التأشيرة الأمريكية، البريطانية، وغيرها من الوجهات العالمية.</p></div>
            <div class="faq-item"><h3>كم يستغرق استخراج التأشيرة؟</h3><p>تعتمد المدة على السفارة المقصودة، ولكننا نضمن تجهيز أوراقك وحجز أقرب موعد متاح بسرعة قياسية.</p></div>
        """,
        "wa_text": "مرحباً، أريد المساعدة في استخراج تأشيرة سفر"
    },
    {
        "filename": "حجز-فنادق.html",
        "title": "حجز فنادق ومنتجعات من الرياض — أفضل الأسعار | ركاب",
        "meta": "احجز إقامتك في أفضل الفنادق والمنتجعات حول العالم من الرياض مع ركاب للسفر. خصومات حصرية وتأكيد فوري.",
        "h1": "حجز فنادق ومنتجعات عالمية بأسعار مميزة",
        "image": "https://images.unsplash.com/photo-1542314831-c6a4d1404040?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "إقامتك هي أساس نجاح رحلتك! نوفر في ركاب خدمات حجز الفنادق والمنتجعات الفاخرة والاقتصادية في جميع أنحاء العالم. بفضل شراكاتنا الواسعة مع أفضل سلاسل الفنادق العالمية، نضمن لك الحصول على أسعار تنافسية لا تتوفر بسهولة في مواقع الحجز العامة. سواء كنت تبحث عن فندق في قلب المدينة أو منتجع هادئ على الشاطئ، نحن نوفر لك الخيار الأمثل لإقامة مريحة لا تُنسى.",
        "features": ["<li><i class='fa-solid fa-hotel'></i> خيارات واسعة من الفنادق والمنتجعات</li>", "<li><i class='fa-solid fa-percent'></i> أسعار حصرية أقل من مواقع الحجز العامة</li>", "<li><i class='fa-solid fa-check-double'></i> تأكيد حجز فوري ومضمون</li>", "<li><i class='fa-solid fa-bed'></i> تلبية الطلبات الخاصة (غرف عائلية، إطلالات)</li>"],
        "faq": """
            <div class="faq-item"><h3>هل يمكنني حجز فندق ودفع المبلغ لاحقاً؟</h3><p>نوفر خيارات دفع مرنة لبعض الفنادق، يرجى الاستفسار عن الشروط عبر الواتساب.</p></div>
            <div class="faq-item"><h3>هل تشمل الأسعار الضرائب؟</h3><p>نعم، جميع الأسعار التي نقدمها لعملائنا تكون شاملة للرسوم والضرائب لضمان الشفافية المطلقة.</p></div>
        """,
        "wa_text": "مرحباً، أريد الاستفسار عن حجز فنادق"
    },
    {
        "filename": "باقات-عمرة-وحج.html",
        "title": "باقات عمرة وحج متكاملة من الرياض | وكالة ركاب",
        "meta": "اكتشف أفضل باقات العمرة والحج من الرياض مع خدمات النقل والسكن القريب من الحرمين. احجز الآن لرحلة إيمانية مريحة.",
        "h1": "باقات عمرة وحج متكاملة من الرياض",
        "image": "https://images.unsplash.com/photo-1580282146958-8b9eb6c5a5ff?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "نسعى في ركاب لتقديم تجربة إيمانية روحانية تفوق التوقعات من خلال باقات العمرة والحج المتكاملة. ندرك أهمية القرب من الحرمين الشريفين، لذا نوفر سكن في فنادق مطلة وقريبة لتسهيل أداء المناسك. تشمل برامجنا التنقلات المريحة، وتذاكر الطيران، وخدمات الإرشاد. دعنا نتولى جميع الترتيبات اللوجستية لتتفرغ أنت للعبادة بأجواء مليئة بالروحانية والسكينة.",
        "features": ["<li><i class='fa-solid fa-kaaba'></i> إقامة في فنادق قريبة من الحرمين</li>", "<li><i class='fa-solid fa-bus'></i> تنقلات حديثة ومريحة</li>", "<li><i class='fa-solid fa-user-check'></i> مرشدون ذوو خبرة</li>", "<li><i class='fa-solid fa-plane'></i> باقات تشمل الطيران من وإلى الرياض</li>"],
        "faq": """
            <div class="faq-item"><h3>هل توفرون باقات عمرة في رمضان؟</h3><p>نعم، لدينا برامج مخصصة للعمرة في شهر رمضان المبارك تشمل الطيران والإقامة في فنادق الحرم.</p></div>
            <div class="faq-item"><h3>هل يمكن تفصيل باقة عمرة خاصة للعائلة؟</h3><p>بالتأكيد، يمكننا تصميم برنامج خاص يناسب متطلبات العائلة من حيث نوع الغرف ووسائل النقل.</p></div>
        """,
        "wa_text": "مرحباً، أريد الاستفسار عن باقات العمرة"
    },
    {
        "filename": "برامج-شهر-العسل.html",
        "title": "برامج شهر العسل السياحية المميزة | ركاب للسفر",
        "meta": "نصمم لك أجمل برامج شهر العسل الرومانسية إلى المالديف، أوروبا، وغيرها. تنظيم متكامل لتجربة لا تُنسى من الرياض.",
        "h1": "برامج شهر العسل السياحية المميزة",
        "image": "https://images.unsplash.com/photo-1606213797825-720641b997c6?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "شهر العسل هو بداية حياة جديدة، ويجب أن يكون رحلة لا تُنسى! في وكالة ركاب، نقدم برامج شهر عسل مصممة خصيصاً لتوفير أعلى درجات الرومانسية، الخصوصية، والرفاهية. سواء كنت تحلم بفيلا فوق الماء في المالديف، أو جولة رومانسية في شوارع باريس، نحن نهتم بأدق التفاصيل مثل الاستقبال بالورود والعشاء الرومانسي وتجارب السبا، لضمان رحلة استثنائية لك ولشريك حياتك.",
        "features": ["<li><i class='fa-solid fa-heart'></i> باقات مصممة للعرسان الجدد</li>", "<li><i class='fa-solid fa-gift'></i> مفاجآت وترحيب خاص في الفندق</li>", "<li><i class='fa-solid fa-umbrella-beach'></i> وجهات استوائية وأوروبية رومانسية</li>", "<li><i class='fa-solid fa-camera'></i> تنسيق جلسات تصوير وجولات خاصة</li>"],
        "faq": """
            <div class="faq-item"><h3>ما هي أفضل وجهات شهر العسل الحالية؟</h3><p>تعتبر المالديف، بالي، وسويسرا من أبرز الوجهات المفضلة لشهر العسل بين عملائنا.</p></div>
            <div class="faq-item"><h3>هل يمكن تعديل برامج شهر العسل؟</h3><p>نعم، نصمم البرامج بالكامل بناءً على تفضيلات وميزانية العرسان لضمان رحلة مخصصة تماماً.</p></div>
        """,
        "wa_text": "مرحباً، أود تخطيط رحلة شهر العسل"
    },
    {
        "filename": "دراسة-بالخارج.html",
        "title": "الدراسة في الخارج والسفر الطلابي | وكالة ركاب",
        "meta": "نقدم خدمات متكاملة للدراسة في الخارج والسفر الطلابي. قبول جامعي، تأشيرات دراسية، وحجز سكن بأسعار مخفضة.",
        "h1": "الدراسة في الخارج والسفر الطلابي",
        "image": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "استثمر في مستقبلك مع خدمات ركاب للدراسة في الخارج. نحن نقدم الدعم الشامل للطلاب الراغبين في دراسة اللغة أو إكمال دراستهم الأكاديمية في أفضل الجامعات والمعاهد العالمية. بدءاً من تأمين القبولات الدراسية، مروراً باستخراج التأشيرة الطلابية، وصولاً إلى حجز تذاكر الطيران وتأمين السكن الطلابي المناسب. معنا، ستكون رحلتك التعليمية منظمة وخالية من التوتر لتتفرغ للتفوق الأكاديمي.",
        "features": ["<li><i class='fa-solid fa-graduation-cap'></i> تأمين القبولات في المعاهد والجامعات</li>", "<li><i class='fa-solid fa-id-card'></i> المساعدة في استخراج التأشيرة الدراسية</li>", "<li><i class='fa-solid fa-house-user'></i> ترتيب خيارات السكن والإقامة</li>", "<li><i class='fa-solid fa-plane-arrival'></i> حجز طيران مخفض واستقبال في المطار</li>"],
        "faq": """
            <div class="faq-item"><h3>ما هي الدول المتاحة لبرامج دراسة اللغة؟</h3><p>نوفر برامج في بريطانيا، أمريكا، كندا، أستراليا، ونيوزيلندا، بالإضافة لعدة دول أوروبية أخرى.</p></div>
            <div class="faq-item"><h3>هل تساعدون في ترجمة الوثائق؟</h3><p>نعم، نوجهكم لأفضل مراكز الترجمة المعتمدة كجزء من خدمات تجهيز ملف التأشيرة والقبول.</p></div>
        """,
        "wa_text": "مرحباً، أريد الاستفسار عن برامج الدراسة بالخارج"
    },
    {
        "filename": "تامين-سفر.html",
        "title": "تأمين السفر الطبي الدولي والمحلي | ركاب",
        "meta": "احصل على وثيقة تأمين طبي للسفر بأفضل التغطيات من وكالة ركاب. حماية كاملة من الطوارئ الطبية وإلغاء الرحلات.",
        "h1": "التأمين الطبي للسفر",
        "image": "https://images.unsplash.com/photo-1450101499163-c8848c66cb85?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80",
        "intro": "لا تدع الظروف الطارئة تفسد متعة سفرك. نوفر لك في ركاب وثائق التأمين الطبي للسفر المعتمدة التي تغطي كافة أنحاء العالم، بما في ذلك دول الشنغن. توفر وثيقة التأمين راحة البال لك ولعائلتك من خلال تغطية المصاريف الطبية المفاجئة، تأخير أو فقدان الأمتعة، وإلغاء الرحلات. استخرج وثيقتك فورياً معنا لضمان حماية كاملة طوال فترة رحلتك.",
        "features": ["<li><i class='fa-solid fa-shield-halved'></i> تغطية شاملة للطوارئ الطبية في الخارج</li>", "<li><i class='fa-solid fa-file-medical'></i> وثائق معتمدة لاستخراج تأشيرات الشنغن</li>", "<li><i class='fa-solid fa-suitcase'></i> تعويضات تأخير الرحلات وفقدان الأمتعة</li>", "<li><i class='fa-solid fa-bolt'></i> إصدار فوري للوثيقة عبر الإنترنت</li>"],
        "faq": """
            <div class="faq-item"><h3>هل التأمين الطبي ضروري للسفر إلى أوروبا؟</h3><p>نعم، التأمين الطبي بحد أدنى من التغطية هو شرط إلزامي للحصول على تأشيرة الشنغن لجميع الدول الأوروبية.</p></div>
            <div class="faq-item"><h3>كيف يتم حساب تكلفة التأمين؟</h3><p>تعتمد التكلفة على وجهة السفر، مدة الرحلة، وعمر المسافر، وتتميز أسعارنا بالتنافسية العالية.</p></div>
        """,
        "wa_text": "مرحباً، أريد إصدار وثيقة تأمين طبي للسفر"
    }
]

for p in pages:
    features_html = "".join(p["features"])
    html = base_html.replace('__TITLE__', p['title'])
    html = html.replace('__META__', p['meta'])
    html = html.replace('__H1__', p['h1'])
    html = html.replace('__IMAGE__', p['image'])
    html = html.replace('__INTRO__', p['intro'])
    html = html.replace('__FEATURES__', features_html)
    html = html.replace('__FAQ__', p['faq'])
    html = html.replace('__WA_TEXT__', p['wa_text'])
    with open(p["filename"], "w", encoding="utf-8") as f:
        f.write(html)

print("Generated HTML pages successfully.")
