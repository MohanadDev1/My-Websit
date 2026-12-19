"""Rebuild the bilingual pages with Python 3.9+. No external dependencies."""
from pathlib import Path
import json
from jadeed import case_study
out=Path(__file__).resolve().parent
github='https://github.com/MohanadDev1'
email='hani.rdwani@taiz.edu.ye'
whatsapp='https://wa.me/967773030064'
icons={
'mobile':'<rect x="5" y="2" width="14" height="20" rx="3"/><path d="M10 5h4M11 19h2"/>',
'case':'<rect x="3" y="7" width="18" height="14" rx="3"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 12q9 5 18 0M12 12v3"/>',
'cv':'<path d="M7 3h7l5 5v11a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2ZM14 3v6h5M9 13h6M9 17h4"/>',
'globe':'<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M3 12h18"/>',
'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4"/>',
'moon':'<path d="M21 13A9 9 0 1 1 11 3a7.6 7.6 0 0 0 10 10Z"/>',
'mail':'<rect x="2" y="4.5" width="20" height="15" rx="3"/><path d="m3 6 9 7 9-7"/>',
'git':'<path d="M9 22v-4c0-1 .3-1.6 1-2-3.8-.4-7.4-1.6-7.4-7 0-1.3.6-2.7 1.6-3.6-.4-1-.5-2.2.1-3.6 1.7 0 3.2.9 4.1 1.5a14 14 0 0 1 7.2 0c.9-.6 2.4-1.5 4.1-1.5.6 1.4.5 2.6.1 3.6 1 .9 1.6 2.3 1.6 3.6 0 5.4-3.6 6.6-7.4 7 .7.4 1 1.1 1 2v4M9 19c-5 1.6-5-3-7-3"/>',
'copy':'<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M15 5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v8q0 2 2 2"/>',
'pin':'<path d="M20 10q0 5-8 12Q4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/>',
'code':'<path d="m7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16"/>',
'pen':'<path d="m3 3 14 4 3 8-5 5-8-3ZM3 3l8 8m4 9 2 2 5-5-2-2"/><circle cx="12" cy="12" r="2"/>',
'db':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 4 16 4 16 0V5M4 12c0 4 16 4 16 0"/>',
'menu':'<path d="M3 6h18M3 12h18M3 18h18"/>',
'close':'<path d="m5 5 14 14M5 19 19 5"/>',
}
def icon(n):
 return f'<svg class="icon {n}" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icons[n]}</svg>'
def tags(*items):
 return '<ul class="tags">'+''.join(f'<li dir="ltr">{x}</li>' for x in items)+'</ul>'
def ext(url,label,cls='link'):
 return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>'
def ribbons():
 # Taper two bundles of lines into a single wave behind the portrait.
 curves=[]
 for i in range(16):
  path=f'M 0 {243+i*6} C 160 {18+i*12}, 225 {465-i*10}, 434 265 S 662 {22+i*15}, 810 {145+i*7}'
  curves.append(f'<path pathLength="1" d="{path}"/>')
 return ('<svg class="waves" aria-hidden="true" viewBox="0 0 810 500" fill="none" stroke="currentColor">'
         + ''.join(curves)+'</svg>')

def emblem(media):
 if media:
  bars=''.join(f'<path style="--beat:{k*65}ms" d="M{x} {36-h}v{2*h}"/>' for k,(x,h) in enumerate([(6,5),(13,13),(20,8),(27,19),(89,16),(96,8),(103,12),(110,4)]))
  art=f'<g class="bars">{bars}</g><circle cx="58" cy="36" r="23"/><path fill="currentColor" d="M52 26 68 36 52 46Z"/>'
 else:
  art=('<g class="speaker"><path d="M45 25 79 10v49L45 45H31a10 10 0 0 1 0-20zM45 25v20M34 45l5 16h11l-6-16M79 25a10 10 0 0 1 0 20"/>'
       '<path class="echo" d="m93 21 8-7M96 35h10M93 49l8 7"/></g>')
 return '<svg aria-hidden="true" class="emblem" viewBox="0 0 116 72" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'+art+'</svg>'

def page(ar,case):
 def t(a,b):return a if ar else b
 lang=t('ar','en')
 name=t('مهند هاني','Mohanad Hani')
 role=t('مطوّر ويب وتطبيقات موبايل','Web & mobile developer')
 home=t('index.html','en.html')
 story=t('dalilak.html','dalilak-en.html')
 market=t('jadeed.html','jadeed-en.html')
 switch=t('dalilak-en.html','dalilak.html') if case else t('en.html','index.html')
 if case=='jadeed':
  story=market
  switch=t('jadeed-en.html','jadeed.html')
 base=home if case else ''
 desc=t('مهند هاني، مطوّر ويب وتطبيقات موبايل باستخدام Flutter وDart. تعرّف على دليلك وكيف أقود فريق جديد بمنهجية Agile.','Mohanad Hani, web and mobile developer using Flutter and Dart. Explore Dalilak and how I lead the Jadeed Market team with Agile.')
 title=name+' | '+role
 if case:
  title=t('دليلك | دراسة حالة بقلم مهند هاني','Dalilak | A case study by Mohanad Hani')
  desc=t('كيف طوّر فريق سوفت ديفز منصة للخدمات في اليمن، ودوري في ربط الواجهات والطلبات والمحادثة.','How SoftDevs built a local services marketplace in Yemen and my role in its web application, assistant and order chat.')
 if case=='jadeed':
  title=t('جديد | كيف أقود فريق تطوير تطبيق موبايل بمنهجية Agile','Jadeed Market | Leading an Agile mobile team')
  desc=t('من قصص المستخدمين إلى خطة تنفيذ تطبيق جديد باستخدام Flutter وDart. دراسة حالة يشرح فيها مهند هاني قرارات الفريق ومراجعاته.','Mohanad Hani on leading Jadeed Market, from user stories and design reviews to a Flutter and Dart development plan.')
 nav=[('home',t('الرئيسية','Home')),('work',t('مشاريعي','Projects')),('about',t('عنّي','About')),('skills',t('مهاراتي','Skills')),('contact',t('تواصل معي','Contact'))]
 links=''.join(f'<a href="{base}#{k}">{v}</a>' for k,v in nav)
 cv=f'<a class="btn outline" href="Mohanad-Hani-CV.pdf" download>{icon("cv")}{t("السيرة الذاتية","Résumé")} <small>{t("EN","PDF")}</small></a>'
 source=lambda repo:ext(github+'/'+repo,icon('git')+'GitHub')
 live=ext('https://dalilak-ye.vercel.app/',icon('globe')+t('زيارة دليلك','Visit Dalilak'))
 schema={'@context':'https://schema.org','@type':'Person','name':'Mohanad Hani','alternateName':'مهند هاني','sameAs':[github],'jobTitle':'Web and mobile developer','affiliation':{'@type':'CollegeOrUniversity','name':'Taiz University'}}
 head=f'''<!doctype html>
<html lang="{lang}" dir="{t('rtl','ltr')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{('article' if case else 'profile')}">
<link rel="alternate" hreflang="{t('en','ar')}" href="{switch}">
<link rel="alternate" hreflang="{lang}" href="{story if case else home}">
<link rel="icon" href="assets/black.png">
<link rel="preload" href="assets/cairo-{t('arabic','latin')}.woff2" as="font" type="font/woff2" crossorigin>
<script src="theme.js"></script>
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="motion.css">
<script src="script.js" defer></script>
<script src="motion.js" defer></script>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head>
<body id="home">
<a class="skip" href="#content">{t('تخطَّ إلى المحتوى','Skip to content')}</a>
<header><div class="wrap bar">
<a class="brand" aria-label="{name}" href="{base}#home"><img class="white" src="assets/white.png" alt=""><img class="black" src="assets/black.png" alt=""></a>
<nav id="nav" aria-label="{t('التنقل','Navigation')}">{links}</nav>
<div class="tools">
<a id="lang" href="{switch}" lang="{t('en','ar')}" hreflang="{t('en','ar')}">{icon('globe')}{t('English','العربية')}</a>
<button id="theme" hidden aria-label="{t('الوضع الفاتح','Light mode')}" aria-pressed="false">{icon('sun')}{icon('moon')}</button>
<button id="menu" hidden aria-label="{t('القائمة','Menu')}" aria-expanded="false" aria-controls="nav">{icon('menu')}{icon('close')}</button>
</div></div></header>
<main id="content">'''
 tail=f'''</main>
<footer><div class="wrap foot"><span dir="ltr">© <span id="year">2026</span> Mohanad Hani</span>
{ext(github+'/My-Websit',icon('code')+t('مستودع الموقع الشخصي','Portfolio repository'))}
<a href="#home">{t('أعلى الصفحة','Back to top')}</a></div></footer>
</body></html>'''
 if case=='jadeed': return head+case_study(t,home,tags,icon)+tail
 stack=tags('Next.js','TypeScript','Supabase','PostgreSQL')
 shots=f'''<div class="shots" aria-hidden="true"><img src="assets/dalilak-4.webp" width="716" height="1235" alt=""><img src="assets/dalilak-5.webp" width="679" height="901" alt=""></div>'''
 if case:
  parts=[
   (5,'من البحث إلى الطلب','From search to a request','من يحتاج مصمّمًا في مدينته قد يبدأ بالسؤال في أكثر من مجموعة. في دليلك يستطيع استكشاف الخدمات، ومراجعة أعمال مقدّم الخدمة، ثم إرسال طلب من المكان نفسه.','Finding a local designer can mean asking around in several groups. In Dalilak, a customer can explore services, review a provider’s work and send a request in one place.'),
   (4,'حساب واحد، ودوران','One account, two roles','قد يطلب المصمّم خدمة برمجية اليوم ويعرض تصميماته غدًا. لذلك فصلنا مساحة العميل عن مساحة مقدّم الخدمة، مع إبقاء حساب واحد. ينتقل المستخدم بين المهمّتين من دون إنشاء حساب ثانٍ.','A designer might hire a developer today and offer design services tomorrow. We gave customers and providers separate workspaces under one account, so switching tasks doesn’t require a second sign-up.'),
   (3,'محادثتان لغرضين مختلفين','Two conversations with different jobs','نفّذت المساعد الذكي لمساعدة الزائر على تحديد الخدمة التي يبحث عنها. وعندما يبدأ الطلب، ترتبط محادثة العميل ومقدّم الخدمة بذلك الطلب، حتى تظل تفاصيل الاتفاق قريبة من حالة التنفيذ والتسليم.','I implemented the assistant to help visitors narrow down what they need. Once a request starts, a dedicated chat keeps the customer’s conversation with the provider attached to that order alongside its status and delivery.')]
  gallery=''.join(f'<section class="step"><div><h2>{t(a,b)}</h2><p>{t(c,d)}</p></div><a href="assets/dalilak-{i}.webp"><img loading="lazy" src="assets/dalilak-{i}.webp" alt="{t("تكبير لقطة من دليلك","Enlarge Dalilak screenshot")} | {t(a,b)}"></a></section>' for i,a,b,c,d in parts)
  return head+f'''<article class="wrap story"><a class="link" href="{home}#work">{icon('case')}{t('كل المشاريع','All projects')}</a>
  <div class="intro"><span class="kicker">{t('دراسة حالة','Case study')} · SoftDevs</span>
  <h1>{t('دليلك','Dalilak')}</h1><h2>{t('كيف نربط اختيار الخدمة بمتابعة تسليمها؟','How do we connect service discovery to delivery?')}</h2>
  <p>{t('تولّيت مسؤولية التطوير البرمجي ضمن فريق سوفت ديفز مع زميلتي حنين العامري. بنيت الواجهات وربطتها بالخادم ودمجت Supabase، ونفّذت المساعد الذكي ومحادثة الطلب.','I led software development on the SoftDevs team with Haneen Al-Amery. I built the interfaces, connected them to the server, integrated Supabase and implemented the assistant and order chat.')}</p>
  {stack}<div class="row">{live}{source('Dalilak')}</div></div>{gallery}
  <section class="end"><h2>{t('كيف نُظّم الكود؟','How the code is organized')}</h2>
  <p>{t('فصلنا صفحات التنقّل في Next.js عن منطق الخدمات والطلبات. لكل ميزة مكان لاستعلامات القراءة وإجراءات التعديل على الخادم، فتستطيع الواجهة عرض حالة الطلب دون كتابة استعلامات قاعدة البيانات داخل مكوّنات العرض.','We separated Next.js routes from service and request logic. Each feature groups its read queries and server actions, so a view can show order status without embedding database queries in the component.')}</p>
  <div class="row">{ext(github+'/Dalilak/blob/main/docs/ARCHITECTURE.md',icon('code')+t('اقرأ توثيق البنية','Read the architecture notes'))}<a class="btn" href="{home}#contact">{t('تواصل معي','Contact me')}</a></div></section></article>'''+tail
 skills=[
 ('code','تطوير الواجهات','Front-end development','أبني واجهات عربية وإنجليزية تتكيّف مع اتجاه القراءة وحجم الشاشة.','I build Arabic and English interfaces that adapt to reading direction and screen size.','React · Next.js · TypeScript'),
 ('mobile','تطبيقات الموبايل','Mobile development','أطوّر تطبيقات الموبايل باستخدام Flutter ولغة Dart، وأصمّم مسارات تراعي سهولة التنقّل على الهاتف.','I build mobile apps with Flutter and Dart, designing flows for small screens and touch navigation.','Flutter · Dart'),
 ('db','تحليل الأنظمة','Systems analysis','أحدّد أدوار المستخدمين ومراحل الطلب، ثم أربط الواجهة بإجراءات الخادم والبيانات.','I map user roles and request states, then connect the interface to server actions and data.','Supabase · PostgreSQL · C#'),
 ('pen','التصميم البصري','Visual design','أحوّل الهوية البصرية إلى خطوط وألوان ومكوّنات واضحة ومتّسقة.','I translate a brand into typography, color and reusable interface components.','UI/UX · Branding')]
 columns=''.join(f'<article>{icon(n)}<h3>{t(a,b)}</h3><p>{t(c,d)}</p><bdi dir="ltr">{e}</bdi></article>' for n,a,b,c,d,e in skills)
 return head+f'''
<section class="hero">
<div class="wrap split">
<div class="bio">
<div class="kicker">{t('مرحبًا، أنا','Hello, I’m')}</div>
<h1>{name}<span>.</span></h1>
<h2>{role}</h2>
<p>{t('أصمّم واجهات الويب وأطوّر تطبيقات الموبايل باستخدام Flutter وDart. قدتُ تطوير «دليلك»، وأقود اليوم فريق «جديد» لبناء سوق إلكترونية متعدّدة التجّار.','I design web interfaces and build mobile apps with Flutter and Dart. I led development on Dalilak and now lead the team building Jadeed Market, a multi-vendor marketplace.')}</p>
<div class="row"><a class="btn" href="#work">{icon('case')}{t('استكشف مشاريعي','View projects')}</a>{cv}</div>
<div class="meta"><span>{icon('pin')}{t('تعز، اليمن','Taiz, Yemen')}</span>{ext(github,icon('git')+'GitHub')}<a href="#contact">{icon('mail')}{t('تواصل معي','Get in touch')}</a></div>
</div>
<div class="visual">
{ribbons()}
<div class="frame"><img src="assets/mohanad.webp" width="950" height="1198" alt="{name}" fetchpriority="high"></div>
<div class="symbol" aria-hidden="true">{icon('code')}</div>
<div class="marker" aria-hidden="true" dir="ltr">MOHANAD HANI</div>
</div>
</div></section>
<section class="section wrap" id="work">
<div class="headline"><h2>{t('مشاريع مختارة','Selected projects')}</h2>{ext(github+'?tab=repositories',icon('git')+t('كل المستودعات','All repositories'))}</div>
<article class="featured"><div class="copy">
<div class="kicker">{t('منصة خدمات يمنية','Yemeni services marketplace')}</div><h3>{t('دليلك','Dalilak')}</h3>
<p>{t('قدت التطوير البرمجي ضمن فريق سوفت ديفز. ربطت الواجهات بالخادم ونفّذت المساعد الذكي ومحادثة خاصة بكل طلب.','I led development on the SoftDevs team, connected the interface to the backend and implemented the assistant and a dedicated chat for each order.')}</p>
{stack}<div class="row"><a class="btn" href="{story}">{t('دراسة الحالة','Case study')}</a>{live}{source('Dalilak')}</div>
</div>{shots}</article>
<article id="jadeed" class="jadeed">
<svg class="layers" aria-hidden="true" viewBox="0 0 140 116" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round">
<path d="M8 81 70 51 132 81 70 111Z" fill="currentColor" fill-opacity=".09"/>
<path d="M8 58 70 28 132 58 70 88Z" fill="var(--panel)"/>
<path d="M8 35 70 5 132 35 70 65Z" fill="var(--panel)"/>
<path d="M8 35 70 5 132 35 70 65Z" fill="currentColor" fill-opacity=".21"/>
</svg>
<div><div class="kicker">{t('قيد التطوير','In development')}</div>
<h3>{t('منصة جديد','Jadeed Market')}</h3>
<p>{t('أقود فريق تطوير «جديد»، منصة تربط العملاء بالمتاجر القريبة. قسّمنا العمل إلى قصص مستخدمين، وراجعتُ مخططات الفريق قبل دمجها. نخطط لتنفيذ تطبيق الموبايل باستخدام Flutter وDart.','I lead the team building Jadeed Market to connect shoppers with nearby stores. We broke the work into user stories, and I reviewed the team’s diagrams before merging them. We plan to build the mobile app with Flutter and Dart.')}</p>
{tags('Agile','Flutter','Dart','UML')}
<div class="row"><a class="btn" href="{market}">{t('كيف أقود الفريق بمنهجية Agile','How I lead the Agile team')}</a>
<a class="link" href="{market}#plan">{t('خطة تطوير التطبيق','Mobile roadmap')}</a></div></div>
</article>
<div class="pair">
<article>{emblem(False)}<div class="kicker">{t('موقع تسويقي','Marketing site')}</div><h3 dir="ltr">EMT</h3>
<p>{t('صمّمت مسارًا عربيًا يبدأ باستعراض خدمات التسويق ومراحل العمل وينتهي بتواصل مباشر عبر واتساب من الهاتف.','I built an Arabic site that walks visitors through marketing services and the agency’s process, then lets them start a WhatsApp conversation on mobile.')}</p>
{tags('HTML','Tailwind CSS','JavaScript')}{source('EMT-Website')}</article>
<article>{emblem(True)}<div class="kicker">{t('نموذج أولي','Prototype')}</div><h3 dir="ltr">CoderaTube</h3>
<p>{t('واجهة ثنائية اللغة لإدخال رابط فيديو ومعاينة بياناته واختيار الصيغة. يستخدم النموذج بيانات تجريبية لمحاكاة خطوة الاستخراج.','A bilingual interface for pasting a video link, previewing its details and choosing a format. The prototype uses simulated metadata for the extraction step.')}</p>
{tags('Next.js','TypeScript','Tailwind CSS')}{source('CoderaTube')}</article>
</div></section>
<section class="section wrap about" id="about"><div>
<h2>{t('عنّي','About me')}</h2>
<p>{t('أدرس هندسة البرمجيات في جامعة تعز. عملت في التصميم الجرافيكي والتسويق لمتاجر محلية، واليوم أستفيد من تلك الخبرة عندما أقرّر ما الذي يحتاج المستخدم إلى رؤيته أولًا.','I study software engineering at Taiz University. My experience designing graphics and marketing local shops informs a question I ask on every project. What does the user need to see first?')}</p>
<p>{t('أشارك عبر كوديرا شروحات عربية عن البرمجة والذكاء الاصطناعي، وأتعلّم أساسيات الأمن السيبراني على لينكس.','Through CODERA, I explain programming and AI in Arabic. I also study cybersecurity fundamentals on Linux independently.')}</p>{cv}</div>
<dl><dt>{t('جامعة تعز','Taiz University')}</dt><dd>{t('هندسة البرمجيات · قيد الدراسة','Software engineering · In progress')}</dd>
<dt>Elite Soft</dt><dd>{t('تدريب عملي في البرمجة بلغة <bdi dir="ltr">C#</bdi>','Practical C# training')}</dd>
<dt>{t('معهد الاتصالات العام، صنعاء','General Telecommunications Institute, Sana’a')}</dt><dd>{t('دبلوم تصميم جرافيكي','Graphic design diploma')}</dd></dl></section>
<section class="section wrap" id="skills"><h2>{t('مهاراتي','Skills')}</h2><div class="skills">{columns}</div></section>
<section id="contact"><div class="wrap contact">
<div><h2>{t('تواصل معي','Get in touch')}</h2><p>{t('إذا كانت لديك فرصة عمل أو فكرة مشروع، أرسل لي نبذة عن الفريق والدور المطلوب.','Hiring or planning a project? Tell me a little about your team and the role you have in mind.')}</p></div>
<div><div class="row address"><a class="link" href="mailto:{email}">{icon('mail')}<bdi>{email}</bdi></a><button hidden id="copy" aria-label="{t('نسخ البريد','Copy email')}">{icon('copy')}</button></div>
<span id="status" role="status"></span>
<div class="row">{ext(whatsapp,t('واتساب','WhatsApp'),'btn')}{ext(github,icon('git')+'GitHub')}{ext('https://instagram.com/99i.g',t('إنستغرام','Instagram'))}</div></div></div></section>'''+tail
for ar in (True,False):
 for case, filename in [(None,'index.html' if ar else 'en.html'),('dalilak','dalilak.html' if ar else 'dalilak-en.html'),('jadeed','jadeed.html' if ar else 'jadeed-en.html')]:
  (out/filename).write_text(page(ar,case),encoding='utf8')
