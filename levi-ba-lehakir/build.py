"""Rebuild the complete Hebrew static site: python3 build.py (no dependencies)."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import shutil

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
COPY = json.loads((ROOT / 'content/site-copy.json').read_text())
BIO = json.loads((ROOT / 'content/biography.json').read_text())
IDEAS = json.loads((ROOT / 'content/business-questions.json').read_text())
OFFERS = json.loads((ROOT / 'content/offers.json').read_text())
FACEBOOK = json.loads((ROOT / 'content/facebook-designs.json').read_text())
BRAND = COPY['brand']
PHONE = '972523898467'
EMAIL = 'amitai3386@gmail.com'
GENERIC = 'היי אמיתי, הגעתי דרך לוי בא להכיר. אשמח לדבר על תוכן לעסק שלי. שם העסק והמיקום: '
NAV = [('', 'בית'), ('about/', 'הסיפור שלי'), ('stories/', 'הסיפורים'), ('work-together/', 'עובדים יחד'), ('ideas/', 'רעיון לעסק שלכם')]
PHOTOS = {'eden-levi': 'amitai-eden.webp', 'papaya': 'papaya.webp', 'avdan': 'avdan.webp'}

def e(text):
    return escape(str(text), quote=True)

def p(text, cls=''):
    return f'<p class="{e(cls)}">{e(text)}</p>'

def paras(items, cls=''):
    return ''.join(p(item, cls) for item in items)

def wa(text=GENERIC):
    return f'https://wa.me/{PHONE}?text={quote(text)}'

def cta(label='בואו נכיר', message=GENERIC, cls='button button-pink'):
    return f'<a class="{cls}" href="{wa(message)}" target="_blank" rel="noopener noreferrer">{e(label)}</a>'

def link(base, route, label, cls='text-link'):
    return f'<a class="{cls}" href="{base}{route}">{e(label)}</a>'

def base_for(route):
    return '../' * len([x for x in route.split('/') if x]) or './'

def portrait(base, cls='portrait', secondary=False, eager=False):
    filename = 'amitai-profile-suit.jpg' if secondary else 'amitai-profile-hero.webp'
    dimensions = 'width="1080" height="1080"' if secondary else 'width="675" height="900"'
    loading = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="{base}assets/{filename}" alt="אמיתי לוי בחליפה כחולה ובחיוך" {dimensions} {loading}>'

def thumb(base, item, cls='proof-thumb'):
    return f'''<a class="{cls}" href="{base}assets/{PHOTOS[item['id']]}" data-lightbox data-title="{e(item['title'])}" aria-label="הגדלת צילום המסך: {e(item['title'])}"><img src="{base}assets/{PHOTOS[item['id']]}" alt="צילום מסך מהתוכן של {e(item['title'])}" loading="lazy" width="709" height="1536"><span class="thumb-zoom" aria-hidden="true">+</span></a>'''

def price(offer):
    if offer.get('price_base') is not None:
        return f'''<div class="price"><strong><bdi>{offer['price_total']}</bdi><span>₪</span></strong><span class="price-tax">כולל מע״מ</span></div><p class="price-base"><bdi>{offer['price_base']} ₪</bdi> + מע״מ</p>'''
    return '<div class="campaign-number"><strong>10</strong><span>סרטונים<br>ב־3 ימי צילום</span></div><p class="price-base">הצעת מחיר אישית</p>'

def heading(kicker, title, intro='', cls=''):
    return f'<div class="section-heading {cls}"><span class="eyebrow">{e(kicker)}</span><h2>{title}</h2>{p(intro) if intro else ""}</div>'

def close_band(base):
    return f'''<section class="contact-band" aria-labelledby="contact-title"><div class="wrap contact-grid"><div><span class="eyebrow">נעים להכיר</span><h2 id="contact-title">הסיפור הבא<br>יכול להיות שלכם.</h2></div><div class="contact-action">{p('ספרו לי איפה העסק ומה תרצו שנכיר.')}{cta('כותבים לי בוואטסאפ', cls='button button-navy')}<a class="contact-phone" href="tel:+{PHONE}"><bdi>052-389-8467</bdi></a></div></div></section>'''

def shell(route, title, description, body, body_class=''):
    base = base_for(route)
    nav=[]
    for r,label in NAV:
        current='aria-current="page"' if r==route else ''
        nav.append(f'<a href="{base}{r}" {current}>{e(label)}</a>')
    nav=''.join(nav)
    footer_nav = ''.join(link(base, r, label, '') for r,label in NAV[1:])
    robots = '<meta name="robots" content="noindex,follow">' if route == 'materials/' else ''
    return f'''<!doctype html>
<html lang="he" dir="rtl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | לוי בא להכיר</title><meta name="description" content="{e(description)}">
{robots}
<meta name="theme-color" content="#101638"><meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:title" content="{e(title)} | לוי בא להכיר"><meta property="og:description" content="{e(description)}">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}styles.css"><script src="{base}app.js" defer></script></head>
<body class="{body_class}"><a class="skip-link" href="#main">דילוג לתוכן</a>
<header class="site-header"><div class="wrap header-inner"><a class="wordmark" href="{base}" aria-label="לוי בא להכיר — בית"><span class="wordmark-main">לוי</span><span class="wordmark-rest">בא<br>להכיר<span class="brand-dot">.</span></span></a><nav class="desktop-nav" aria-label="ניווט ראשי">{nav}</nav><div class="header-actions">{cta('בואו נכיר', cls='button button-pink header-cta')}<button class="menu-button" aria-controls="mobile-menu" aria-expanded="false"><span>תפריט</span><span class="menu-icon" aria-hidden="true"></span></button></div></div><nav class="mobile-menu" id="mobile-menu" aria-label="ניווט בטלפון" hidden>{nav}{cta('בואו נדבר על העסק')}</nav></header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="wrap footer-top"><div><a class="footer-brand" href="{base}">לוי בא להכיר<span>.</span></a><p>{e(BRAND['tagline'])}</p></div><nav aria-label="ניווט תחתון">{footer_nav}</nav></div><div class="wrap footer-bottom"><div class="footer-contact"><a href="tel:+{PHONE}"><bdi>052-389-8467</bdi></a><a href="mailto:{EMAIL}"><bdi>{EMAIL}</bdi></a></div><button class="motion-toggle" type="button" aria-pressed="false"><span class="motion-icon" aria-hidden="true">Ⅱ</span><span class="motion-label">עצירת תנועה</span></button></div><div class="wrap footer-credit">אמיתי לוי — יוצר ומגיש תוכן לעסקים.</div></footer>
<dialog class="lightbox" id="image-dialog" aria-labelledby="lightbox-title"><div class="lightbox-toolbar"><h2 id="lightbox-title">צילום מהעבודה</h2><button type="button" class="lightbox-close" aria-label="סגירת התמונה">סגירה <span aria-hidden="true">×</span></button></div><img id="lightbox-image" alt=""><p id="lightbox-caption">צילום מסך מתוך העבודה המקורית.</p></dialog></body></html>'''

def home():
    base='./'
    offers=''.join(f'''<a class="offer-teaser offer-{o['id']}" href="{base}work-together/#{o['id']}"><span class="offer-tag">{e(o['short_tag'])}</span><h3>{e(o['title'])}</h3>{price(o)}<span class="offer-link">מה מקבלים</span></a>''' for o in OFFERS['items'])
    proof=''.join(f'''<article class="proof-tile">{thumb(base,item)}<div><span class="eyebrow">{e(['מפגש','מקום','סדרה'][i])}</span><h3>{e(item['title'])}</h3>{link(base,'stories/avdan/' if item['id']=='avdan' else 'stories/#'+item['id'],'להכיר את הסיפור')}</div></article>''' for i,item in enumerate(COPY['portfolio']['items']))
    body=f'''
<section class="home-hero"><div class="wrap hero-layout"><div class="hero-copy"><p class="hero-role">אמיתי לוי — יוצר ומגיש תוכן לעסקים.</p><h1>לוי בא<br><span class="kinetic-word">להכיר<span class="hero-dot">.</span></span></h1><p class="hero-tagline">{e(BRAND['tagline'])}</p><div class="hero-buttons">{cta('בואו נכיר את העסק שלכם')}{link(base,'stories/','לסיפורים שכבר צילמתי','button button-outline')}</div></div><div class="hero-art"><div class="portrait-frame">{portrait(base,eager=True)}</div><span class="hero-sticker">נעים<br>להכיר!</span><div class="photo-caption"><span class="live-dot" aria-hidden="true"></span>אמיתי לוי. בשטח. איתכם.</div><span class="hero-orbit" aria-hidden="true"></span></div></div></section>
<div class="ticker" aria-hidden="true"><div class="ticker-track"><span>אנשים. עסקים. סיפורים. <i>✳</i> אנשים. עסקים. סיפורים. <i>✳</i> </span><span>אנשים. עסקים. סיפורים. <i>✳</i> אנשים. עסקים. סיפורים. <i>✳</i> </span></div></div>
<section class="section home-how"><div class="wrap"><div class="home-how-head">{heading('פשוט מתחילים','מהסיפור שלכם.<br><span class="blue-text">למסך.</span>')}</div><div class="short-steps"><div><span class="step-symbol" aria-hidden="true">✳</span><h3>מכירים.</h3><p>את האנשים ואת העסק.</p></div><div><span class="step-symbol camera-symbol" aria-hidden="true"></span><h3>מצלמים.</h3><p>אני שואל, מנחה ומצלם.</p></div><div><span class="step-symbol play-symbol" aria-hidden="true"></span><h3>מפרסמים.</h3><p>סרטון ערוך, מוכן אצלכם.</p></div></div></div></section>
<section class="section offers-section"><div class="wrap">{heading('עובדים יחד','ביקור קטן.<br>או סיפור גדול.')}<div class="offers-grid">{offers}</div></div></section>
<section class="section home-stories"><div class="wrap"><div class="section-topline">{heading('מהשטח','כבר נפגשנו.')}{link(base,'stories/','כל הסיפורים')}</div><div class="proof-grid">{proof}</div></div></section>
<section class="about-teaser section"><div class="wrap about-teaser-grid"><div class="about-teaser-photo">{portrait(base,secondary=True)}<span class="small-star" aria-hidden="true">✳</span></div><div>{heading('הסיפור שלי','לפני המצלמה,<br>תמיד אנשים.')}<p>חינוך, שליחות במלבורן, הקמת חברות ויצירה בשטח. את כל הדרך הזאת אני מביא למפגש עם העסק שלכם.</p>{link(base,'about/','להכיר גם אותי','button button-navy')}</div></div></section>
{close_band(base)}'''
    return shell('', 'אמיתי לוי — יוצר ומגיש תוכן לעסקים', BRAND['tagline'], body, 'home-page')

def about():
    base='../'
    sections=[]
    for section in BIO['about']['sections']:
        paragraphs=section['paragraphs'][1:] if section['id']=='today' else section['paragraphs']
        sections.append(f'''<section class="story-chapter" id="{section['id']}"><span class="chapter-mark" aria-hidden="true">✳</span><div><h2>{e(section['title'])}</h2>{paras(paragraphs)}</div></section>''')
    timeline=''.join(f'''<li><span class="timeline-date">{e(t['period'])}</span><div><h3>{e(t['organization'])}</h3><p class="timeline-role">{e(t['role'])}</p>{p(t['summary'])}</div></li>''' for t in BIO['timeline'])
    digital=''.join(f'''<article><span class="eyebrow">{e(x['period'])}</span><h3>{e(x['label'])}</h3>{p(x['description'])}</article>''' for x in BIO['additional_digital_experience'])
    core=''.join(p(t) for t in BRAND['core_text'].split('\n'))
    body=f'''
<section class="inner-hero about-hero"><div class="wrap inner-hero-grid"><div><a class="back-link" href="{base}">לוי בא להכיר / הסיפור שלי</a><span class="eyebrow">נעים להכיר, אמיתי.</span><h1>הסיפור<br>שמאחורי<br><span class="pink-text">המצלמה.</span></h1>{p(BIO['about']['lead'],'hero-lead')}</div><div class="about-hero-photo">{portrait(base,eager=True)}<span class="photo-note">אנשים. יצירה. דרך.</span></div></div></section>
<section class="core-section"><div class="wrap core-layout"><span class="core-quote" aria-hidden="true">״</span><div class="protected-copy">{core}</div></div></section>
<div class="wrap about-narrative">{''.join(sections)}</div>
<section class="section timeline-section"><div class="wrap timeline-layout"><div class="timeline-intro">{heading('הדרך המקצועית','התחנות<br>שבנו אותי.')}<p>חינוך, ניהול, יזמות ודיגיטל — ניסיון של מפגש עם אנשים ועשייה בשטח.</p></div><ol class="timeline">{timeline}</ol></div></section>
<section class="section digital-section"><div class="wrap">{heading('עוד מהדרך','תוכן, קהילה ודיגיטל.')}<div class="digital-grid">{digital}</div></div></section>
<section class="section personal-note"><div class="wrap prose"><h2>מהדרך שלי,<br>לסיפור שלכם.</h2>{p(COPY['about']['paragraphs'][1])}{p(COPY['hero']['extended_intro'])}{link(base,'stories/','לסיפורים מהשטח','button button-blue')}</div></section>
{close_band(base)}'''
    return shell('about/','הסיפור של אמיתי לוי','חינוך, שליחות במלבורן, נבון, כפיר, יזמות ויצירת תוכן — הסיפור המקצועי של אמיתי לוי.',body,'inner-page about-page')

def stories():
    base='../'
    cards=[]
    labels=['מהכיסא במספרה','היכרות עם מקום חדש','סדרה בין המדפים']
    for i,item in enumerate(COPY['portfolio']['items']):
        more=link(base,'stories/avdan/','להיכרות עם הקמפיין','button button-blue') if item['id']=='avdan' else ''
        cards.append(f'''<article class="case-row" id="{item['id']}"><div class="case-visual"><span class="case-word" aria-hidden="true">{['אנשים.','מקום.','סדרה.'][i]}</span>{thumb(base,item,'proof-thumb case-thumb')}<span class="case-screen-label">הגדילו את צילום המסך</span></div><div class="case-copy"><span class="eyebrow">{labels[i]}</span><h2>{e(item['title'])}</h2>{p(item['text'])}<p class="credit">{e(item['credit'])}</p>{more}</div></article>''')
    storyparas=''.join(f'<section class="editorial-block"><h3>{title}</h3>{p(text)}</section>' for title,text in zip(['האדם שמאחורי השלט','השאלה שמתחילה שיחה','מסיפור אחד לסדרה'],COPY['stories']['paragraphs']))
    body=f'''
<section class="inner-hero compact-hero"><div class="wrap"><a class="back-link" href="{base}">לוי בא להכיר / הסיפורים</a><span class="eyebrow">אנשים אמיתיים. עסקים אמיתיים.</span><h1>פותחים דלת.<br><span class="pink-text">מגלים סיפור.</span></h1><p class="hero-lead">מספרה, בר שייקים וחנות. בכל מקום פגשתי אנשים, אופי וסיפור אחר.</p></div><span class="outline-star" aria-hidden="true">✳</span></section>
<section class="section"><div class="wrap cases">{''.join(cards)}</div></section>
<section class="section stories-editorial"><div class="wrap editorial-grid">{heading('ומה אצלכם?','מאחורי העסק<br>יש הרבה להכיר.')}<div>{storyparas}</div></div></section>
<section class="section idea-invite"><div class="wrap idea-invite-layout"><h2>איך ייראה<br>הסיפור שלכם?</h2><div><p>בחרו סוג עסק וגלו שאלה, פתיחה ורעיון לצילום.</p>{link(base,'ideas/','בואו ננסה רעיון','button button-navy')}</div></div></section>
{close_band(base)}'''
    return shell('stories/','סיפורים מהשטח','עדן לוי, פפאיה ואב־דן — דוגמאות לכתיבה, הגשה, צילום, הנחיה ועריכה של אמיתי לוי.',body,'inner-page stories-page')

def avdan():
    base='../../'
    item=next(x for x in COPY['portfolio']['items'] if x['id']=='avdan')
    formats=[('חידון בין המדפים','שאלות על מוצרים ועל חזרה ללימודים, מפגש עם משתתפים ותגובות שקורות בחנות. המוצרים מקבלים מקום בתוך השיחה.'),('מוצאים מוצר ב־60 שניות','אתגר חיפוש שמכניס את המעברים והמדפים לסיפור. המצלמה הולכת עם המשתתף, והדרך למוצר הופכת לחלק מהתוכן.'),('קונים עם תקציב מוגדר','בחירת מוצרים מתוך צורך ותקציב. התוכן נבנה סביב ההתלבטות, ההצעות והדברים שכדאי לשים אליהם לב.'),('אמיתי עושה סיבוב','סיור בתוך החנות, היכרות עם המחלקות והצגה של מוצרים. אני מוביל מול המצלמה ומחבר את הפרטים לסיפור שאפשר לעקוב אחריו.')]
    formats_html=''.join(f'<article class="format-card"><span class="format-symbol" aria-hidden="true">{symbol}</span><h3>{title}</h3>{p(text)}</article>' for symbol,(title,text) in zip(['?','60','₪','✳'],formats))
    body=f'''
<section class="inner-hero avdan-hero"><div class="wrap"><a class="back-link" href="{base}stories/">הסיפורים / אב־דן</a><span class="eyebrow">תוכן כסדרה. מתוך החנות.</span><h1>אב־דן.<br><span class="pink-text">כל מדף,<br>עוד רעיון.</span></h1><p class="hero-lead">אנשים, שאלות, מוצרים ורגעים חיים. חנות אחת יכולה לפתוח עולם של סיפורים.</p></div><span class="avdan-stamp" aria-hidden="true">נפגשים<br>בשטח.</span></section>
<section class="section"><div class="wrap case-intro-grid"><div class="avdan-proof">{thumb(base,item,'proof-thumb case-thumb')}<span>צילום מסך מהתוכן המקורי</span></div><div class="prose"><h2>החנות הופכת<br>למקום של מפגש.</h2>{p(item['text'])}<p class="credit">{e(item['credit'])}</p></div></div></section>
<section class="section formats-section"><div class="wrap">{heading('הרעיונות שמרכיבים סדרה','כמה כיוונים.<br>סיפור משותף.','כיווני תוכן מתוך תכנית היצירה של אב־דן: שאלות, אתגרים, סיורים ומפגשים בחנות.')}<div class="format-grid">{formats_html}</div></div></section>
<section class="section"><div class="wrap editorial-grid">{heading('מהרעיון לתוצר','אני מוביל<br>את הדרך.')}<div class="prose"><h3>לפני שמצלמים</h3><p>בוחרים מה חשוב שהצופה יכיר, מפתחים את הרעיון ואת השאלות, מתכננים את המשתתפים ואת המקומות בחנות. לכל סרטון יש תפקיד בסדרה.</p><h3>בתוך החנות</h3><p>אני מצלם ומנחה, מוביל את השיחה ומשאיר מקום לתגובות ולמפגשים. לצד האנשים נכנסים לפריים גם המוצרים, העבודה והאווירה.</p><h3>בחדר העריכה</h3><p>החומרים הופכים לסרטונים עם קצב, סדר, כתוביות ופרטים ברורים. כל סרטון עומד בפני עצמו, וביחד הם מציגים עוד פנים של העסק.</p></div></div></section>
<section class="section avdan-offer"><div class="wrap idea-invite-layout"><div><span class="eyebrow">הקמפיין הבא</span><h2>10 סרטונים.<br>3 ימי צילום.<br>העסק שלכם.</h2></div><div><p>בונים סדרה סביב האנשים, המוצרים והסיפורים שלכם. התכנון והמחיר מותאמים לעסק בהצעה אישית.</p>{link(base,'work-together/#campaign','למסלול הקמפיין','button button-navy')}</div></div></section>
{close_band(base)}'''
    return shell('stories/avdan/','אב־דן — סיפור של קמפיין תוכן','הכתיבה, הרעיונות, הנחיית המשתתפים, הצילום והעריכה מאחורי סדרת התוכן של אב־דן.',body,'inner-page avdan-page')

def work():
    base='../'
    offers=[]
    for o in OFFERS['items']:
        features=''.join(f'<li>{e(x)}</li>' for x in o['includes'])
        offers.append(f'''<article class="full-offer full-offer-{o['id']}" id="{o['id']}"><div class="full-offer-head"><span class="offer-tag">{e(o['short_tag'])}</span><h2>{e(o['title'])}</h2>{price(o)}</div><div class="full-offer-body">{p(o['description'],'offer-description')}<ul class="feature-list">{features}</ul>{p(o['scope_note'],'scope-note')}{cta(o['cta'],o['message'],'button '+('button-navy' if o['id']=='duo' else 'button-blue'))}</div></article>''')
    steps=''.join(f'''<li><span class="process-number" aria-hidden="true">{i+1}</span><div><h3>{e(step['title'])}</h3>{p(step['text'])}</div></li>''' for i,step in enumerate(COPY['process']['steps']))
    faqs=''.join(f'''<details><summary>{e(x['question'])}<span aria-hidden="true">+</span></summary><div>{p(x['answer'])}</div></details>''' for x in COPY['faq']['items'])
    jumps=''.join(f'<a href="#{o["id"]}">{e(o["title"])}</a>' for o in OFFERS['items'])
    body=f'''
<section class="inner-hero work-hero"><div class="wrap"><a class="back-link" href="{base}">לוי בא להכיר / עובדים יחד</a><span class="eyebrow">שלוש דרכים להתחיל</span><h1>העסק שלכם.<br><span class="pink-text">הסיפור שלנו.</span></h1><p class="hero-lead">סרטון היכרות, זוג סרטונים או קמפיין שלם. אני מוביל את הרעיון, ההנחיה, הצילום והעריכה.</p><div class="offer-jumps">{jumps}</div></div></section>
<section class="section"><div class="wrap full-offers">{''.join(offers)}<p class="offer-footnote">מחירי ההיכרות לסרטון ולזוג סרטונים מפורטים כולל מע״מ בשיעור 18%. פרטי העבודה, ההתאמות, השימושים ומועד המסירה מסוכמים לפני שמתחילים.</p></div></section>
<section class="section process-section"><div class="wrap editorial-grid">{heading('עובדים יחד','מהמפגש<br>לסרטון.','אני מלווה את התוכן מול המצלמה ומאחוריה.')}<ol class="process-list">{steps}</ol></div></section>
<section class="section"><div class="wrap editorial-grid">{heading('לפני שמתחילים','שאלות טובות.')}<div class="faq-list">{faqs}</div></div></section>
<section class="section idea-invite"><div class="wrap idea-invite-layout"><h2>ומה נצלם<br>אצלכם?</h2><div><p>רעיון ראשון מתחיל בשאלה טובה. בחרו עסק וראו לאן השיחה יכולה ללכת.</p>{link(base,'ideas/','לרעיונות ולשאלות','button button-navy')}</div></div></section>
{close_band(base)}'''
    return shell('work-together/','סרטון לעסק וקמפיין תוכן','סרטון אחד: 350 ₪ + מע״מ. שני סרטונים: 500 ₪ + מע״מ. קמפיין: 10 סרטונים ב־3 ימי צילום בהצעת מחיר אישית.',body,'inner-page work-page')

def ideas():
    base='../'
    tabs=''.join(f'<button type="button" id="idea-tab-{i}" role="tab" aria-selected="{str(i==0).lower()}" aria-controls="idea-panel-{i}" tabindex="{0 if i==0 else -1}">{e(item["עסק"])}</button>' for i,item in enumerate(IDEAS['עסקים']))
    openers=['אני אמיתי לוי, והיום באתי להכיר את האדם שמאחורי המספרה.','אני אמיתי לוי, והיום באתי להכיר את הסיפור שמאחורי המקום.','אני אמיתי לוי, והיום באתי להכיר את בעל המוסך ואת הדרך שבה הוא ניגש לעבודה.','אני אמיתי לוי, והיום באתי להכיר את האנשים ואת המוצרים שבין המדפים.','אני אמיתי לוי, והיום באתי להכיר את מה שקורה מאחורי הדלפק של המאפייה.','אני אמיתי לוי, והיום באתי להכיר את האדם שהופך רעיון לרהיט.']
    panels=[]
    for i,item in enumerate(IDEAS['עסקים']):
        questions=''.join(f'<li>{e(q.replace("[סוג המוצר]","המוצר").replace("[שם המאפה]","המאפה"))}</li>' for q in item['שאלות'])
        hidden='hidden' if i else ''
        panels.append(f'''<section id="idea-panel-{i}" role="tabpanel" aria-labelledby="idea-tab-{i}" tabindex="0" {hidden}><div class="idea-panel-top"><span class="eyebrow">דוגמה לפתיחה</span><h2>{e(openers[i])}</h2></div><div class="idea-panel-bottom"><div><h3>פותחים שיחה</h3><ul class="idea-questions">{questions}</ul></div><div class="idea-shoot"><span class="eyebrow">רעיון לצילום</span>{p(item['רעיון לצילום'])}{cta('נפתח רעיון לעסק שלי','היי אמיתי, הסתכלתי על הרעיונות באתר. אשמח לחשוב על סרטון לעסק שלי. שם העסק והתחום: ','button button-navy')}</div></div></section>''')
    body=f'''
<section class="inner-hero compact-hero ideas-hero"><div class="wrap"><a class="back-link" href="{base}">לוי בא להכיר / רעיון לעסק שלכם</a><span class="eyebrow">הסיפור יכול להתחיל כאן</span><h1>כל עסק,<br><span class="pink-text">שאלה אחרת.</span></h1><p class="hero-lead">בחרו את סוג העסק. נתחיל בשאלה, נפתח שיחה ונמצא משהו ששווה לצלם.</p></div><span class="outline-star" aria-hidden="true">?</span></section>
<section class="section ideas-section"><div class="wrap"><div class="idea-tabs" role="tablist" aria-label="סוג העסק">{tabs}</div><div class="idea-panels">{''.join(panels)}</div><p class="ideas-note">אלה כיוונים ראשונים להיכרות. את האנשים, השאלות והצילומים נתאים יחד לעסק שלכם.</p></div></section>
{close_band(base)}'''
    return shell('ideas/','רעיון לסרטון בעסק שלכם','שאלות, פתיחות ורעיונות לצילום במספרה, בית קפה, מוסך, חנות, מאפייה ונגרייה.',body,'inner-page ideas-page')

def materials():
    base='../'
    website_pages=[('', 'האתר המעודכן'), ('about/', 'הסיפור של אמיתי'), ('stories/', 'הסיפורים מהשטח'), ('stories/avdan/', 'קמפיין אב־דן'), ('work-together/', 'המסלולים והמחירים'), ('ideas/', 'רעיונות לעסקים')]
    website_links=''.join(link(base,route,label,'material-site-link') for route,label in website_pages)
    designs=sorted(FACEBOOK['designs'],key=lambda item:item['id'])
    jumps=''.join(f'<a href="#design-{e(item["id"])}"><span>{e(item["id"])}</span>{e(item["name"])}</a>' for item in designs)
    cards=[]
    for item in designs:
        cover=f'{base}{item["cover"]}'
        profile=f'{base}{item["profile"]}'
        cover_title=f'כיוון {item["id"]}: {item["name"]} — קאבר'
        profile_title=f'כיוון {item["id"]}: {item["name"]} — תמונת פרופיל'
        cover_filename=Path(item['cover']).name
        profile_filename=Path(item['profile']).name
        cards.append(f'''<article class="material-design" id="design-{e(item['id'])}"><div class="material-design-heading"><span class="design-number">{e(item['id'])}</span><div><span class="eyebrow">כיוון עיצוב לפייסבוק</span><h2>{e(item['name'])}</h2></div></div><a class="material-cover" href="{cover}" data-lightbox data-title="{e(cover_title)}" data-caption="קאבר לפייסבוק — {e(item['name'])}" aria-label="הגדלת הקאבר: {e(item['name'])}"><img src="{cover}" alt="{e(cover_title)}" loading="lazy" width="2034" height="773"><span>הגדלת הקאבר</span></a><div class="material-design-bottom"><div class="material-profile-group"><a class="material-profile" href="{profile}" data-lightbox data-title="{e(profile_title)}" data-caption="תמונת פרופיל לפייסבוק — {e(item['name'])}" aria-label="הגדלת תמונת הפרופיל: {e(item['name'])}"><img src="{profile}" alt="{e(profile_title)}" loading="lazy" width="1254" height="1254"></a><div><span class="eyebrow">התמונה המשלימה</span><h3>לוגו / פרופיל</h3><p>לחצו על התמונה להגדלה.</p></div></div><div class="material-downloads"><a class="button button-blue" href="{cover}" download="{e(cover_filename)}">הורדת הקאבר</a><a class="button button-navy" href="{profile}" download="{e(profile_filename)}">הורדת תמונת הפרופיל</a></div></div></article>''')
    body=f'''<section class="inner-hero materials-hero"><div class="wrap"><a class="back-link" href="{base}">לוי בא להכיר / החומרים של אמיתי</a><span class="eyebrow">האתר, העיצובים והקבצים</span><h1>כל החומרים של<br><span class="pink-text">לוי בא להכיר</span></h1><p class="hero-lead">האתר המעודכן, כיווני העיצוב לפייסבוק וקובצי התמונות — במקום אחד, לבחירה ולהורדה.</p>{link(base,'','האתר המעודכן','button button-pink')}</div></section><section class="section material-sites"><div class="wrap">{heading('כל עמודי האתר','הקישורים שלכם.')}<nav class="material-site-links" aria-label="כל עמודי האתר">{website_links}</nav></div></section><section class="section materials-gallery" id="designs"><div class="wrap">{heading('קאבר + לוגו / תמונת פרופיל',f'{len(designs)} כיוונים.<br>הבחירה שלכם.','בכל כיוון מחכים קאבר ותמונת פרופיל תואמת. אפשר להגדיל את התמונות ולהוריד כל קובץ בנפרד.')}<nav class="material-jumps" aria-label="בחירת כיוון עיצוב">{jumps}</nav><div class="material-designs">{''.join(cards)}</div></div></section>'''
    return shell('materials/','כל החומרים של לוי בא להכיר','עמודי האתר המעודכן וכיווני העיצוב לפייסבוק: קאברים ותמונות פרופיל להגדלה ולהורדה.',body,'inner-page materials-page')

def build():
    DIST.mkdir(exist_ok=True)
    for name in ['styles.css','app.js']:
        shutil.copyfile(ROOT/'src'/name,DIST/name)
    (DIST/'assets').mkdir(exist_ok=True)
    for asset in (ROOT/'src/assets').rglob('*'):
        if asset.is_file():
            target=DIST/'assets'/asset.relative_to(ROOT/'src/assets')
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(asset,target)
    pages={'':home,'about/':about,'stories/':stories,'stories/avdan/':avdan,'work-together/':work,'ideas/':ideas,'materials/':materials}
    for route,render in pages.items():
        directory=DIST/route
        directory.mkdir(parents=True,exist_ok=True)
        (directory/'index.html').write_text(render(),encoding='utf-8')
    print(f'Built {len(pages)} pages in dist/.')

if __name__ == '__main__':
    build()
