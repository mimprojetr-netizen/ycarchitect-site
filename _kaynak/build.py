# YC ARCHITECT web sitesi ureteci. Calistir: python3 -I build.py  -> ../site/*.html
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

U = 'https://images.unsplash.com/photo-'
def img(pid, w=1600):
    return f'{U}{pid}?auto=format&fit=crop&w={w}&q=80'

IMG = {
    'hero':     '1748063578185-3d68121b11ff',  # mavi saatte isikli modern ev
    'mimari':   '1613490493576-7fde63acd811',
    'ic':       '1724582586458-a51791349977',
    'gorsel':   '1657346088167-b982455bf29a',
    'uygulama': '1483366774565-c783b9f70e2c',
    'yaklasim': '1601993957728-1e56ab70c5a8',
    'stud':     '1520529890308-f503006340b4',
    'yamac':    '1698994705178-d244d73ea573',
    'koridor':  '1711873316332-acb6930211e1',
}

PROJECTS = []  # asagidaki PROJELER bolumundeki ornege bakin

def t(tr, en):
    return f'<span class="tr">{tr}</span><span class="en" lang="en">{en}</span>'

ARROW = '<svg class="arr" viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'
IG = 'https://www.instagram.com/ycarchitect/'
MAIL = 'info@ycarchitect.com.tr'

NAV = [
    ('projeler.html', 'Projeler', 'Projects'),
    ('uzmanlik.html', 'Uzmanlık', 'Expertise'),
    ('hakkimizda.html', 'Hakkımızda', 'About'),
    ('iletisim.html', 'İletişim', 'Contact'),
]

def header(active, dark):
    links = ''.join(
        f'<a href="{h}"{" class=on" if h == active else ""}>{t(a, b)}</a>' for h, a, b in NAV)
    return f'''<header class="site-head{' over' if dark else ''}">
  <a class="brand" href="index.html" aria-label="YC ARCHITECT ana sayfa">
    <img class="logo-dark" src="assets/logo-yatay-siyah.svg" alt="YC ARCHITECT">
    <img class="logo-light" src="assets/logo-yatay-beyaz.svg" alt="">
  </a>
  <nav class="menu" id="menu">{links}</nav>
  <div class="head-right">
    <button class="lang" type="button" data-lang-toggle aria-label="Dil / Language"><b data-l="tr">TR</b><i>/</i><b data-l="en">EN</b></button>
    <button class="burger" type="button" aria-label="Menü" aria-controls="menu" aria-expanded="false"><span></span><span></span></button>
  </div>
</header>'''

FOOT = f'''<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="assets/logo-tam-beyaz.svg" alt="YC ARCHITECT" class="foot-logo">
      <p class="slogan">{t('Çizgiden mekâna', 'From line to space')}</p>
    </div>
    <div>
      <h4>{t('İletişim', 'Contact')}</h4>
      <p><a href="mailto:{MAIL}">{MAIL}</a></p>
      <p><a href="iletisim.html">{t('Görüşme planla', 'Schedule a meeting')}</a></p>
    </div>
    <div>
      <h4>{t('Takip edin', 'Follow')}</h4>
      <p><a href="{IG}" target="_blank" rel="noopener">Instagram · @ycarchitect</a></p>
    </div>
    <div>
      <h4>{t('Stüdyo', 'Studio')}</h4>
      <p><a href="projeler.html">{t('Projeler', 'Projects')}</a></p>
      <p><a href="uzmanlik.html">{t('Uzmanlık', 'Expertise')}</a></p>
      <p><a href="hakkimizda.html">{t('Hakkımızda', 'About')}</a></p>
    </div>
  </div>
  <div class="wrap foot-legal">
    <span>© 2026 YC ARCHITECT · ARCHITECTURE • DESIGN • IMPLEMENTATION</span>
    <span><a href="kvkk.html">{t('KVKK Aydınlatma Metni', 'Privacy Notice')}</a></span>
    <span class="credit">{t('Görseller atmosfer amaçlıdır (Unsplash).', 'Imagery is for mood only (Unsplash).')}</span>
  </div>
</footer>'''

def page(fname, title_tr, title_en, body, active='', dark=False, desc=''):
    d = desc or 'YC ARCHITECT — mimari proje, iç mimari, 3D görselleştirme ve uygulama. Çizgiden mekâna.'
    html = f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_tr} — YC ARCHITECT</title>
<meta name="description" content="{d}">
<meta property="og:title" content="YC ARCHITECT — {title_tr}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{img(IMG['hero'], 1200)}">
<meta name="theme-color" content="#141414">
<link rel="icon" href="assets/monogram-siyah.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=3">
<script>try{{if(localStorage.getItem('yc-lang')==='en')document.documentElement.lang='en'}}catch(e){{}}</script>
</head>
<body data-title-tr="{title_tr} — YC ARCHITECT" data-title-en="{title_en} — YC ARCHITECT">
{header(active, dark)}
<main>
{body}
</main>
{FOOT}
<script src="assets/site.js?v=3"></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(html)

def label(tr, en):
    return f'<p class="label">{t(tr, en)}</p>'

def more(href, tr, en, cls='more'):
    return f'<a class="{cls}" href="{href}">{t(tr, en)} {ARROW}</a>'

SERVICES = [
    ('mimari', '01', 'Mimari Proje', 'Architectural Design',
     'Konsept tasarımdan uygulama projesine; arazi, iklim ve programı okuyan, kimlik taşıyan yapılar.',
     'From concept to construction documents; buildings with identity that read site, climate and programme.',
     ['Konsept ve avan proje', 'Ruhsat ve uygulama projesi', 'Konut, villa, ticari yapı', 'Revit ile BIM tabanlı süreç'],
     ['Concept and schematic design', 'Permit and construction drawings', 'Residential, villa, commercial', 'BIM-based workflow in Revit']),
    ('ic', '02', 'İç Mimari', 'Interior Architecture',
     'Işık, malzeme ve ölçünün dengesiyle; yaşayan, sade ve zamansız iç mekânlar.',
     'Quiet, timeless interiors shaped by the balance of light, material and proportion.',
     ['Mekân kurgusu ve yerleşim', 'Malzeme ve renk seçimi', 'Özel mobilya ve detay', 'Aydınlatma tasarımı'],
     ['Spatial planning and layout', 'Material and colour selection', 'Bespoke furniture and detailing', 'Lighting design']),
    ('gorsel', '03', '3D Görselleştirme', '3D Visualisation',
     'Fikri inşa edilmeden önce görmenizi sağlayan fotogerçekçi render, diyagram ve animasyonlar.',
     'Photorealistic renders, diagrams and animations that let you see the idea before it is built.',
     ['Dış ve iç mekân render', 'Mavi saat ve gece atmosferi', 'Plan, kesit ve kil model diyagram', 'Sunum ve yarışma paftaları'],
     ['Exterior and interior renders', 'Blue hour and night atmospheres', 'Plan, section and clay-model diagrams', 'Presentation and competition boards']),
    ('uygulama', '04', 'Uygulama', 'Implementation',
     'Çizimden şantiyeye; detayın sahada doğru kurulması için yerinde takip ve koordinasyon.',
     'From drawing to site; on-site supervision and coordination so every detail is built right.',
     ['Şantiye takibi', 'Uygulama detayları', 'Malzeme ve üretici koordinasyonu', 'Anahtar teslim çözümler'],
     ['Site supervision', 'Construction detailing', 'Material and supplier coordination', 'Turnkey solutions']),
]

STEPS = [
    ('Dinlemek', 'Listen', 'İhtiyacı, araziyi ve bütçeyi birlikte okuruz.', 'We read the brief, the site and the budget together.'),
    ('Çizmek', 'Draw', 'Fikri plan, kesit ve konsept diyagramlarla kurarız.', 'We build the idea through plans, sections and concept diagrams.'),
    ('Görselleştirmek', 'Visualise', 'Mekânı inşa edilmeden önce görünür kılarız.', 'We make the space visible before it is built.'),
    ('Uygulamak', 'Build', 'Detayı sahada, çizildiği gibi hayata geçiririz.', 'We bring the detail to life on site, as drawn.'),
]

VISION_TR = 'Mimarlığı yalnızca bina tasarımı olarak görmüyoruz. Vizyonumuz; yenilikçi, çağdaş ve teknik temeli sağlam tasarımlarla kimlik kazandıran, yaşam kalitesini yükselten ve kalıcı değer üreten mekânlar yaratmaktır.'
VISION_EN = 'We see architecture as more than the design of buildings. Our vision is to create spaces that shape identity, improve quality of life, and deliver lasting value through innovative, contemporary, and technically grounded design.'
MISSION_TR = 'YC Architect olarak misyonumuz; estetiği, işlevselliği, sürdürülebilirliği ve uygulanabilirliği bir araya getiren mimari çözümler geliştirmektir. Konseptten uygulamaya kadar fikirleri anlamlı, işlevsel ve inşa edilebilir mekânlara dönüştürüyoruz.'
MISSION_EN = 'At YC Architect, our mission is to develop architectural solutions that unite aesthetics, functionality, sustainability, and buildability. From concept to implementation, we transform ideas into meaningful, functional, and buildable spaces.'

def contact_band():
    return f'''<section class="band dark">
  <div class="wrap band-in">
    <div>
      {label('Yeni bir proje', 'A new project')}
      <h2 class="serif xl">{t('Bir fikriniz mi var?<br>Birlikte çizelim.', 'Have an idea?<br>Let’s draw it together.')}</h2>
    </div>
    <div class="band-cta">
      <a class="btn light" href="iletisim.html">{t('Görüşme planla', 'Schedule a meeting')} {ARROW}</a>
      <a class="plain" href="mailto:{MAIL}">{MAIL}</a>
    </div>
  </div>
</section>'''

def soon_panel():
    return f'''<div class="soon">
  <svg class="soon-draw" viewBox="0 0 400 160" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1"><path d="M10 150H390"/><path d="M40 150V70h120v80M160 110h90v40M250 150V40h110v110"/><path d="M40 70l60-40 60 40"/><path d="M270 60h70M270 80h70M270 100h70" stroke-dasharray="3 4"/><circle cx="205" cy="70" r="18"/></g><path d="M250 40h110" stroke="#B4583A" stroke-width="2"/></svg>
  {label('Portföy', 'Portfolio')}
  <h3 class="serif lg">{t('İlk projelerimiz hazırlanıyor.', 'Our first projects are in the making.')}</h3>
  <p>{t('Yeni projelerimizi çok yakında burada ve Instagram hesabımızda paylaşacağız. Süreci adım adım takip etmek için bizi izleyin.',
        'We will share our new projects here and on Instagram very soon. Follow along to watch the process step by step.')}</p>
  <a class="btn" href="{IG}" target="_blank" rel="noopener">{t('Instagram’da takip et', 'Follow on Instagram')} {ARROW}</a>
</div>'''

def project_grid(items):
    if not items:
        return soon_panel()
    out = '<div class="pgrid">'
    for p in items:
        out += f'''<a class="pcard" href="proje-{p['slug']}.html">
      <figure class="ph"><img loading="lazy" src="{p['kapak']}" alt="{p['ad']}"></figure>
      <p class="label">{t(p['tur'], p['tur_en'])} · {p['yer']} · {p['yil']}</p>
      <h3 class="serif">{t(p['ad'], p['ad_en'])}</h3>
      <p>{t(p['ozet'], p['ozet_en'])}</p>
    </a>'''
    return out + '</div>'

# ---------------- ANA SAYFA ----------------
cards = ''.join(f'''
    <a class="card" href="uzmanlik.html#{k}">
      <figure class="ph"><img loading="lazy" src="{img(IMG[k], 900)}" alt=""></figure>
      <span class="num">{n}</span>
      <h3>{t(a, b)}</h3>
      <p>{t(ta, tb)}</p>
      <span class="more">{t('Daha fazla', 'Read more')} {ARROW}</span>
    </a>''' for k, n, a, b, ta, tb, *_ in SERVICES)

steps = ''.join(f'<li><span class="num">0{i+1}</span><h4>{t(a, b)}</h4><p>{t(c, d)}</p></li>'
                for i, (a, b, c, d) in enumerate(STEPS))

home = f'''
<section class="hero">
  <img class="hero-img" src="{img(IMG['hero'], 2400)}" alt="">
  <div class="hero-shade"></div>
  <div class="wrap hero-txt">
    <p class="label light">ARCHITECTURE • DESIGN • IMPLEMENTATION</p>
    <h1 class="serif">{t('Çizgiden mekâna', 'From line to space')}</h1>
    <p class="lead">{t('Konseptten uygulamaya, kimlik taşıyan ve kalıcı değer üreten mekânlar tasarlıyoruz.',
                       'From concept to construction, we design spaces with identity and lasting value.')}</p>
    {more('uzmanlik.html', 'Neler yapıyoruz', 'What we do', 'more light')}
  </div>
</section>

<section class="sec">
  <div class="wrap intro">
    {label('Stüdyo', 'Studio')}
    <div>
      <p class="statement serif">{t(VISION_TR, VISION_EN)}</p>
      {more('hakkimizda.html', 'Hakkımızda', 'About us')}
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head">
      <div>{label('Uzmanlık', 'Expertise')}<h2 class="serif xl">{t('Dört disiplin, tek bakış.', 'Four disciplines, one view.')}</h2></div>
      {more('uzmanlik.html', 'Tüm hizmetler', 'All services')}
    </div>
    <div class="cards">{cards}
    </div>
  </div>
</section>

<section class="split">
  <figure class="split-img"><img loading="lazy" src="{img(IMG['yaklasim'], 1600)}" alt=""></figure>
  <div class="split-txt">
    {label('Yaklaşım', 'Approach')}
    <h2 class="serif xl">{t('Her mekân bir çizgiyle başlar.', 'Every space begins with a line.')}</h2>
    <p>{t(MISSION_TR, MISSION_EN)}</p>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <div>{label('Seçili projeler', 'Selected projects')}<h2 class="serif xl">{t('Projeler', 'Projects')}</h2></div>
      {more('projeler.html', 'Tüm projeler', 'All projects')}
    </div>
    {project_grid(PROJECTS[:3])}
  </div>
</section>

{contact_band()}
'''
page('index.html', 'Mimarlık · Tasarım · Uygulama', 'Architecture · Design · Implementation', home, dark=True)

# ---------------- PROJELER ----------------
# Proje eklemek icin bu listeye bir sozluk ekle; gorselleri site/projeler/<slug>/ klasorune koy.
# Ornek:
# {'slug': 'kademe-ev', 'ad': 'Kademe Ev', 'ad_en': 'Kademe House', 'tur': 'Konut', 'tur_en': 'Residential',
#  'yer': 'Bodrum', 'yil': '2026', 'durum': 'Konsept', 'durum_en': 'Concept',
#  'ozet': 'Yamaçla konuşan bir ev.', 'ozet_en': 'A house in dialogue with the slope.',
#  'metin': ['Paragraf 1', 'Paragraf 2'], 'metin_en': ['Paragraph 1', 'Paragraph 2'],
#  'kapak': 'projeler/kademe-ev/kapak.jpg', 'gorseller': ['projeler/kademe-ev/01.jpg']}

for p in PROJECTS:
    paras = ''.join(f'<p>{t(a, b)}</p>' for a, b in zip(p['metin'], p['metin_en']))
    gal = ''.join(f'<figure><img loading="lazy" src="{g}" alt="{p["ad"]}"></figure>' for g in p['gorseller'])
    body = f'''
<section class="hero short">
  <img class="hero-img" src="{p['kapak']}" alt="{p['ad']}">
  <div class="hero-shade"></div>
  <div class="wrap hero-txt"><p class="label light">{t(p['tur'], p['tur_en'])}</p><h1 class="serif">{t(p['ad'], p['ad_en'])}</h1></div>
</section>
<section class="sec">
  <div class="wrap intro">
    <dl class="facts">
      <dt>{t('Konum', 'Location')}</dt><dd>{p['yer']}</dd>
      <dt>{t('Yıl', 'Year')}</dt><dd>{p['yil']}</dd>
      <dt>{t('Durum', 'Status')}</dt><dd>{t(p['durum'], p['durum_en'])}</dd>
    </dl>
    <div class="prose"><p class="statement serif">{t(p['ozet'], p['ozet_en'])}</p>{paras}</div>
  </div>
</section>
<section class="gallery">{gal}</section>
<section class="sec tight"><div class="wrap">{more('projeler.html', 'Tüm projeler', 'All projects')}</div></section>
{contact_band()}
'''
    page(f"proje-{p['slug']}.html", p['ad'], p['ad_en'], body, active='projeler.html', dark=True)

proj = f'''
<section class="page-head">
  <div class="wrap">
    {label('Projeler', 'Projects')}
    <h1 class="serif">{t('Seçili projeler', 'Selected projects')}</h1>
    <div class="filters" aria-hidden="true">
      <span class="on">{t('Tümü', 'All')}</span><span>{t('Konut', 'Residential')}</span><span>{t('Ticari', 'Commercial')}</span><span>{t('İç mekân', 'Interior')}</span><span>{t('Görselleştirme', 'Visualisation')}</span>
    </div>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">{project_grid(PROJECTS)}</div>
</section>
{contact_band()}
'''
page('projeler.html', 'Projeler', 'Projects', proj, active='projeler.html')

# ---------------- UZMANLIK ----------------
rows = ''
for i, (k, n, a, b, ta, tb, ltr, len_) in enumerate(SERVICES):
    lis = ''.join(f'<li>{t(x, y)}</li>' for x, y in zip(ltr, len_))
    rows += f'''
<section class="row{' rev' if i % 2 else ''}" id="{k}">
  <figure class="row-img"><img loading="lazy" src="{img(IMG[k], 1600)}" alt=""></figure>
  <div class="row-txt">
    <span class="num">{n}</span>
    <h2 class="serif xl">{t(a, b)}</h2>
    <p class="lead dark">{t(ta, tb)}</p>
    <ul class="ticks">{lis}</ul>
  </div>
</section>'''
uz = f'''
<section class="page-head">
  <div class="wrap">
    {label('Uzmanlık', 'Expertise')}
    <h1 class="serif">{t('Konseptten uygulamaya,<br>tek elden.', 'From concept to construction,<br>under one roof.')}</h1>
    <p class="lead dark narrow">{t('Mimari proje, iç mimari, 3D görselleştirme ve uygulama hizmetlerimizi tek bir tasarım diliyle bir araya getiriyoruz.',
        'We bring architectural design, interiors, 3D visualisation and implementation together in one design language.')}</p>
  </div>
</section>
{rows}
<section class="sec paper">
  <div class="wrap tools">
    {label('Araçlar', 'Tools')}
    <p class="statement serif">Revit · AutoCAD · SketchUp · Photoshop · D5 / V-Ray</p>
  </div>
</section>
{contact_band()}
'''
page('uzmanlik.html', 'Uzmanlık', 'Expertise', uz, active='uzmanlik.html')

# ---------------- HAKKIMIZDA ----------------
VALUES = [('Estetik', 'Aesthetics'), ('İşlevsellik', 'Functionality'), ('Sürdürülebilirlik', 'Sustainability'), ('Uygulanabilirlik', 'Buildability')]
vals = ''.join(f'<li><span class="num">0{i+1}</span>{t(a, b)}</li>' for i, (a, b) in enumerate(VALUES))
ab = f'''
<section class="page-head">
  <div class="wrap">
    {label('Hakkımızda', 'About')}
    <h1 class="serif">YC ARCHITECT</h1>
    <p class="lead dark narrow">{t('Mimarlık, tasarım ve uygulamayı tek çatı altında buluşturan bir tasarım stüdyosu.',
        'A design studio bringing architecture, design and implementation under one roof.')}</p>
  </div>
</section>
<figure class="wide"><img src="{img(IMG['yamac'], 2400)}" alt=""></figure>
<section class="sec">
  <div class="wrap vm">
    <div>
      <p class="label">{t('Vizyonumuz', 'Our vision')}</p>
      <p class="statement serif">{t(VISION_TR, VISION_EN)}</p>
    </div>
    <div>
      <p class="label">{t('Misyonumuz', 'Our mission')}</p>
      <p class="statement serif">{t(MISSION_TR, MISSION_EN)}</p>
    </div>
  </div>
</section>
<section class="sec paper">
  <div class="wrap">
    {label('Değerlerimiz', 'Our values')}
    <ul class="values serif">{vals}</ul>
  </div>
</section>
<section class="split rev">
  <figure class="split-img"><img loading="lazy" src="{img(IMG['koridor'], 1600)}" alt=""></figure>
  <div class="split-txt">
    {label('Süreç', 'Process')}
    <h2 class="serif xl">{t('Dinle, çiz, görselleştir, uygula.', 'Listen, draw, visualise, build.')}</h2>
    <ol class="steps">{steps}</ol>
  </div>
</section>
{contact_band()}
'''
page('hakkimizda.html', 'Hakkımızda', 'About', ab, active='hakkimizda.html')

# ---------------- ILETISIM ----------------
contact = f'''
<section class="page-head">
  <div class="wrap">
    {label('İletişim', 'Contact')}
    <h1 class="serif">{t('Projenizi konuşalım.', 'Let’s talk about your project.')}</h1>
  </div>
</section>
<section class="sec tight">
  <div class="wrap contact">
    <div class="contact-info">
      <div><p class="label">{t('E-posta', 'Email')}</p><p class="big"><a href="mailto:{MAIL}">{MAIL}</a></p></div>
      <div><p class="label">Instagram</p><p class="big"><a href="{IG}" target="_blank" rel="noopener">@ycarchitect</a></p></div>
      <div><p class="label">{t('Çalışma alanı', 'Service area')}</p><p>{t('Türkiye genelinde ve uzaktan projeler', 'Projects across Türkiye and remotely')}</p></div>
    </div>
    <form class="form" id="contact-form" novalidate>
      <label><span>{t('Ad Soyad', 'Full name')}</span><input name="ad" required autocomplete="name"></label>
      <label><span>{t('E-posta', 'Email')}</span><input name="eposta" type="email" required autocomplete="email"></label>
      <label><span>{t('Telefon (isteğe bağlı)', 'Phone (optional)')}</span><input name="telefon" type="tel" autocomplete="tel"></label>
      <label><span>{t('Konu', 'Subject')}</span>
        <select name="konu">
          <option data-en="Architectural Design">Mimari Proje</option>
          <option data-en="Interior Architecture">İç Mimari</option>
          <option data-en="3D Visualisation">3D Görselleştirme</option>
          <option data-en="Implementation">Uygulama</option>
          <option data-en="Other">Diğer</option>
        </select></label>
      <label class="full"><span>{t('Mesajınız', 'Your message')}</span><textarea name="mesaj" rows="6" required></textarea></label>
      <label class="check full"><input type="checkbox" name="kvkk" required> <span>{t('<a href="kvkk.html">KVKK Aydınlatma Metni</a>’ni okudum.', 'I have read the <a href="kvkk.html">Privacy Notice</a>.')}</span></label>
      <input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">
      <button class="btn" type="submit">{t('Gönder', 'Send')} {ARROW}</button>
      <p class="form-note" aria-live="polite"></p>
    </form>
  </div>
</section>
'''
page('iletisim.html', 'İletişim', 'Contact', contact, active='iletisim.html')

# ---------------- KVKK ----------------
kv = f'''
<section class="page-head">
  <div class="wrap">
    {label('Yasal', 'Legal')}
    <h1 class="serif">{t('KVKK Aydınlatma Metni', 'Privacy Notice')}</h1>
  </div>
</section>
<section class="sec tight">
  <div class="wrap prose">
    <div class="tr">
      <p>6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında veri sorumlusu sıfatıyla YC ARCHITECT, iletişim formu veya e-posta yoluyla bize ilettiğiniz ad, soyad, e-posta, telefon ve mesaj içeriğinizi yalnızca talebinize yanıt vermek ve teklif sürecini yürütmek amacıyla işler.</p>
      <p>Bu veriler açık rızanız olmadan üçüncü kişilerle paylaşılmaz; yalnızca yasal yükümlülükler halinde yetkili kurumlara aktarılabilir. Verileriniz, amacın gerektirdiği süre boyunca saklanır.</p>
      <p>Kanunun 11. maddesi kapsamındaki haklarınızı (verilerinize erişme, düzeltme, silme, itiraz) kullanmak için <a href="mailto:{MAIL}">{MAIL}</a> adresine yazabilirsiniz.</p>
      <p>İletişim formu mesajları FormSubmit (formsubmit.co) hizmeti aracılığıyla e-posta adresimize iletilir. Bu site çerez kullanmaz; yazı tipleri Google Fonts, görseller Unsplash üzerinden yüklenir.</p>
    </div>
    <div class="en" lang="en">
      <p>Under Turkish Personal Data Protection Law No. 6698, YC ARCHITECT, as data controller, processes the name, email, phone and message you send us via the contact form or email solely to respond to your request and prepare a proposal.</p>
      <p>Your data is not shared with third parties without your consent, except where required by law, and is kept only as long as necessary for this purpose.</p>
      <p>To exercise your rights (access, correction, deletion, objection), write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
      <p>Contact form messages are delivered to our inbox via the FormSubmit (formsubmit.co) service. This site does not use cookies; fonts load from Google Fonts and images from Unsplash.</p>
    </div>
  </div>
</section>
'''
page('kvkk.html', 'KVKK Aydınlatma Metni', 'Privacy Notice', kv)
print('ok')
