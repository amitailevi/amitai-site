from pathlib import Path
import json
from html import escape
from urllib.parse import quote

ROOT = Path(__file__).parent
COPY = json.loads((ROOT / 'content/site-copy.json').read_text())
def p(text, cls=''):
    return f'<p class="{cls}">{escape(text)}</p>'
def paras(items):
    return ''.join(p(t) for t in items)
def wa(text):
    return 'https://wa.me/972523898467?text=' + quote(text)
def cta(label, message, cls='button primary'):
    return f'<a class="{cls}" href="{wa(message)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a>'

generic = 'היי אמיתי, הגעתי דרך לוי בא להכיר. אשמח לדבר על תוכן לעסק שלי. שם העסק: ' 
visit = 'היי אמיתי, אשמח לתאם סרטון היכרות אחד בעסק. שם העסק והמיקום: '
campaign = 'היי אמיתי, אשמח לתכנן קמפיין תוכן לעסק ולקבל הצעת מחיר. שם העסק והמטרה: '
core = COPY['brand']['core_text'].split('\n')
portfolio = []
photos = ['amitai-eden.webp','papaya.webp','avdan.webp']
alts = ['צילום מסך מתוך הסרטון של אמיתי לוי במספרה של עדן לוי', 'צילום מסך של אמיתי לוי מציג את פפאיה בר שייקים', 'צילום מסך מתוך תיק התוכן של חנות אב־דן']
for i, item in enumerate(COPY['portfolio']['items']):
    portfolio.append(f'''<article class="work-story">
      <a class="work-photo photo-{i}" href="assets/{photos[i]}" data-lightbox data-title="{escape(item['title'])}" aria-label="פתיחת צילום מסך: {escape(item['title'])}"><img src="assets/{photos[i]}" alt="{alts[i]}" loading="lazy" width="709" height="1536"><span class="photo-label">צילום מסך מהעבודה</span><span class="photo-open" aria-hidden="true">+</span></a>
      <div class="work-copy"><span class="eyebrow">{escape(item['kind'])}</span><h3>{escape(item['title'])}</h3>{p(item['text'])}<p class="credit">{escape(item['credit'])}</p></div>
    </article>''')
steps = ''.join(f'<li><span class="step-number" aria-hidden="true">0{i+1}</span><div><h3>{escape(s["title"])}</h3>{p(s["text"])}</div></li>' for i,s in enumerate(COPY['process']['steps']))
faqs = ''.join(f'<details><summary>{escape(f["question"])}<span aria-hidden="true">+</span></summary><div>{p(f["answer"])}</div></details>' for f in COPY['faq']['items'])
html = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>לוי בא להכיר | אמיתי לוי — יוצר ומגיש תוכן לעסקים</title>
<meta name="description" content="אמיתי לוי מגיע לעסק, מכיר את האנשים ואת הסיפורים, ומוביל את יצירת התוכן מהרעיון והצילום ועד לתוצר המוכן לפרסום. סרטון היכרות אחד או קמפיין תוכן שלם.">
<meta name="theme-color" content="#10234f">
<meta property="og:title" content="לוי בא להכיר — האנשים והסיפורים שמאחורי העסקים">
<meta property="og:description" content="אמיתי לוי — יוצר ומגיש תוכן לעסקים. סרטון היכרות אחד או קמפיין תוכן שלם.">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css"><script src="app.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">דילוג לתוכן</a>
<header class="site-header"><div class="wrap header-inner">
 <a href="#top" class="wordmark" aria-label="לוי בא להכיר — לראש העמוד"><span>לוי</span><span>בא להכיר</span></a>
 <nav aria-label="ניווט ראשי"><a href="#about">מי אני</a><a href="#work">הסיפורים</a><a href="#ideas">ומה אצלכם?</a><a href="#services">איך עובדים יחד</a></nav>
 {cta('בואו נכיר', generic, 'button small primary')}
</div></header>
<main id="main">
<section class="hero wrap" id="top" aria-labelledby="hero-title">
 <div class="hero-copy"><div class="local-note"><span aria-hidden="true"></span>מתחילים בראש העין. מגיעים עד לסיפור.</div>
 <h1 id="hero-title"><span class="big-levi">ל<span>ו</span>י</span><span class="brand-pill">בא להכיר</span></h1>
 <h2>{escape(COPY['brand']['tagline'])}</h2>
 <div class="brand-core"><p class="core-role">{escape(core[0])}</p>{p(core[1])}</div>
 <div class="hero-actions">{cta('בואו נדבר על העסק שלכם',generic)}<a class="text-link" href="#work">להכיר את העבודה שלי</a></div>
 </div>
 <div class="hero-art"><img src="assets/hero.svg" alt="לוי עם מצלמה ומיקרופון מגיע להכיר בית קפה" width="400" height="330" fetchpriority="high"><div class="field-note"><span class="record-dot" aria-hidden="true"></span><span>אנשים אמיתיים. סיפורים מהשטח.</span></div></div>
</section>

<section class="street-section section-pad" aria-labelledby="street-title"><div class="wrap two-col">
 <div><span class="eyebrow">הסיפור מתחיל ברחוב</span><h2 id="street-title">מאחורי כל דלת<br>יש מישהו שכדאי להכיר.</h2><p class="lead">אנשים עוברים ליד העסק שלכם. אני רוצה שיכירו גם את האדם שפותח אותו בבוקר.</p>{p(COPY['stories']['paragraphs'][0])}{p(COPY['stories']['paragraphs'][1])}</div>
 <div class="street-art"><img src="assets/street.svg" alt="אדם בדלת פתוחה בין חנויות ברחוב" width="400" height="270" loading="lazy"><blockquote>״איך הכול התחיל?״<span>לפעמים שאלה אחת פותחת סיפור שלם.</span></blockquote></div>
</div></section>

<section id="about" class="about section-pad" aria-labelledby="about-title"><div class="wrap about-grid">
 <div class="about-visual"><div class="portrait"><img src="assets/amitai-eden.webp" alt="אמיתי לוי במהלך צילום מתוך המספרה של עדן לוי" loading="lazy" width="709" height="1536"></div><div class="name-tag"><strong>נעים להכיר, אמיתי.</strong><span>מאחורי המצלמה. וגם לפניה.</span></div><p class="image-note">מתוך עבודה במספרה של עדן לוי</p></div>
 <div class="about-copy"><span class="eyebrow">האדם שמגיע אליכם</span><h2 id="about-title">אני אמיתי.<br>היצירה שלי מתחילה<br>במפגש עם אנשים.</h2>{paras(COPY['about']['paragraphs'])}<p class="signature-line">הסיפור, הכתיבה, ההגשה, הנחיית המצולמים, הצילום והעריכה — אני מוביל את הדרך כולה.</p></div>
</div><div class="wrap craft-line" aria-label="תחומי העבודה"><span>סיפור</span><span>כתיבה</span><span>הגשה</span><span>הנחיה</span><span>צילום</span><span>עריכה</span></div></section>

<section id="work" class="work section-pad" aria-labelledby="work-title"><div class="wrap">
 <div class="section-heading"><span class="eyebrow">מהעבודה שלי</span><h2 id="work-title">שלושה עסקים.<br>שלוש דרכים לספר סיפור.</h2>{p(COPY['portfolio']['intro'],'section-intro')}</div>
 <div class="work-grid">{''.join(portfolio)}</div>
 <p class="portfolio-note">התמונות הן צילומי מסך מעבודות קודמות. לחיצה פותחת את צילום המסך המלא.</p>
</div></section>

<section class="case-study section-pad" aria-labelledby="case-title"><div class="wrap">
 <div class="case-heading"><div><span class="eyebrow">מקרוב: אב־דן</span><h2 id="case-title">כשהחנות הופכת<br>למקום שמתרחש בו סיפור.</h2></div><div><p class="lead">בחזרה ללימודים יש מחברות, תיקים וצבעים. יש גם שאלות, התרגשות, בחירות ואנשים.</p><p>בקריאייטיב שכתבתי לאב־דן חיברתי בין הדברים האלה: היכרות עם החנות לצד פורמטים שמביאים את האנשים אל מרכז הסרטון. כל רעיון נותן סיבה אחרת להסתכל על אותו עסק.</p></div></div>
 <div class="case-formats"><article><h3>חידון בין המדפים</h3><p>שאלות על החנות ועל החזרה ללימודים, מיקרופון ביד ומפגש עם המשתתפים. התשובות והרגעים שביניהן הם החומר של הסרטון.</p></article><article><h3>משימה של 60 שניות</h3><p>למצוא מוצר אחד בחנות בזמן קצוב. תוך כדי החיפוש פוגשים את המעברים, את המבחר ואת התגובות של המשתתפים.</p></article><article><h3>מה נכנס לסל?</h3><p>קנייה בתקציב מוגדר מאפשרת להראות מוצרים דרך בחירה ושיחה. לכל פריט יש תפקיד בסיפור של הקנייה.</p></article><article><h3>אני מטייל בחנות</h3><p>הגשה שלי מול המצלמה, מעבר בין המחלקות והיכרות עם מה שיש במקום — בשפה של מי שנכנס לחנות ורוצה להבין.</p></article></div>
 <div class="case-bottom"><p>העבודה מתחילה לפני יום הצילום: במסר, ברעיונות, בשאלות, במשתתפים ובתכנון של מה צריך להראות. בעריכה כל אלה מתחברים לסדרה.</p><a class="text-link" href="#campaign">ככה בונים קמפיין תוכן</a></div>
</div></section>

<section id="ideas" class="ideas section-pad" aria-labelledby="ideas-title"><div class="wrap">
 <div class="section-heading centered"><span class="eyebrow">בואו נדמיין את הביקור</span><h2 id="ideas-title">ומה אשאל אצלכם?</h2><p class="section-intro">בחרו סוג עסק. הנה כיוון לשיחה, לפתיח ולרגעים שאפשר לצלם.</p></div>
 <div class="ideas-layout"><div class="business-tabs" role="tablist" aria-label="בחירת סוג עסק"><button role="tab" id="tab-barber" aria-controls="idea-panel" aria-selected="true" data-business="barber">מספרה</button><button role="tab" id="tab-bakery" aria-controls="idea-panel" aria-selected="false" tabindex="-1" data-business="bakery">מאפייה</button><button role="tab" id="tab-cafe" aria-controls="idea-panel" aria-selected="false" tabindex="-1" data-business="cafe">בית קפה</button><button role="tab" id="tab-garage" aria-controls="idea-panel" aria-selected="false" tabindex="-1" data-business="garage">מוסך</button><button role="tab" id="tab-shop" aria-controls="idea-panel" aria-selected="false" tabindex="-1" data-business="shop">חנות</button><button role="tab" id="tab-carpentry" aria-controls="idea-panel" aria-selected="false" tabindex="-1" data-business="carpentry">נגרייה</button></div>
 <div id="idea-panel" class="idea-panel" role="tabpanel" aria-labelledby="tab-barber" tabindex="0"><div class="idea-topline"><span class="record-dot" aria-hidden="true"></span><span>כיוון אפשרי לסרטון שלכם</span></div><blockquote id="idea-opener">אני אמיתי לוי, והיום באתי להכיר את האדם שמאחורי המספרה הזאת.</blockquote><div class="idea-body"><div><h3>מתחילים בשיחה</h3><ul id="idea-questions"><li>איך התחלת לספר, ומה גרם לך לפתוח את המקום שלך?</li><li>מה חשוב לך לברר לפני שאתה מתאים תספורת למי שיושב בכיסא?</li><li>מה היית רוצה שמי שמגיע אליך בפעם הראשונה יידע על דרך העבודה שלך?</li></ul></div><div class="shot-note"><span>ומה רואים?</span><p id="idea-shot">שיחה ליד הכיסא, סידור עמדת העבודה ורגע שממחיש את הגישה של הספר. משתתפים בצילום מי שמסכימים לכך.</p></div></div><p class="idea-disclaimer">דוגמה לכיוון יצירתי. את הסיפור המדויק נבנה יחד, מתוך העסק שלכם.</p></div></div>
</div></section>

<section id="services" class="services section-pad" aria-labelledby="services-title"><div class="wrap">
 <div class="section-heading centered"><span class="eyebrow">שתי דרכים לעבוד יחד</span><h2 id="services-title">סרטון אחד שמכיר אתכם.<br>או קמפיין שלם סביבכם.</h2><p class="section-intro">מתחילים במה שתרצו שאנשים יכירו. משם בוחרים את היקף העבודה.</p></div>
 <div class="offers"><article class="offer visit"><span class="eyebrow">מפגש אחד, סיפור אחד</span><h3>סרטון היכרות בעסק</h3><div class="offer-scope"><strong>1</strong><span>סרטון מוכן לפרסום</span></div>{p(COPY['services']['items'][0]['lead'],'lead')}{p(COPY['services']['items'][0]['paragraphs'][0])}<ul class="included"><li>בחירת הסיפור והמסר</li><li>הגשה שלי או הנחיה שלכם מול המצלמה</li><li>צילום בתוך העסק</li><li>עריכה, כתוביות ופרטי העסק</li></ul><div class="price-block"><span>מחיר היכרות לסרטון אחד</span><strong><bdi>490 ₪</bdi></strong></div>{cta('לתיאום סרטון היכרות',visit)}<p class="offer-note">אורך הסרטון, פרטי הביקור, המחיר הסופי ותנאי העבודה מסוכמים מראש.</p></article>
 <article class="offer campaign" id="campaign"><span class="eyebrow">סדרה שלמה סביב העסק</span><h3>קמפיין תוכן לעסק</h3><div class="campaign-scope"><div><strong>2</strong><span>ימי צילום</span></div><span class="scope-divider" aria-hidden="true"></span><div><strong>כ־10</strong><span>סרטונים</span></div></div>{p(COPY['services']['items'][1]['lead'],'lead')}{p(COPY['services']['items'][1]['paragraphs'][0])}<ul class="included"><li>פיתוח רעיונות ותסריטים לסדרה</li><li>תכנון שני ימי הצילום והמשתתפים</li><li>הגשה, הנחיה והובלת ההפקה</li><li>צילום ועריכה של סדרת הסרטונים</li></ul><div class="price-block campaign-price"><span>מותאם למטרות ולהיקף ההפקה</span><strong>הצעת מחיר אישית</strong></div>{cta('לתכנון קמפיין תוכן',campaign,'button pink')}<p class="offer-note">המספר המדויק של הסרטונים, המשתתפים, ההתאמות והשימושים נקבע בהצעה מסודרת.</p></article></div>
 <p class="offers-caption">בכל מסלול אני מוביל את יצירת התוכן — מהסיפור והצילום ועד לתוצר המוכן לפרסום.</p>
</div></section>

<section id="process" class="process section-pad" aria-labelledby="process-title"><div class="wrap process-layout"><div class="process-intro"><span class="eyebrow">ככה עובדים יחד</span><h2 id="process-title">מכירים.<br>מוצאים את הסיפור.<br>מצלמים.</h2>{p(COPY['process']['intro'])}<p class="process-pullquote">אתם מכירים את העסק.<br>אני עוזר להביא אותו למסך.</p></div><ol class="steps">{steps}</ol></div></section>

<section id="questions" class="faq section-pad" aria-labelledby="faq-title"><div class="wrap faq-layout"><div><span class="eyebrow">לפני שמתחילים</span><h2 id="faq-title">נעים לשאול.</h2><p>כמה תשובות שיעזרו לכם להבין איך ייראה המפגש ומה מקבלים בסיום.</p></div><div class="faq-list">{faqs}</div></div></section>

<section id="contact" class="closing section-pad" aria-labelledby="closing-title"><div class="wrap closing-layout"><div class="closing-title"><span class="eyebrow">הסיפור הבא</span><h2 id="closing-title">״אני אמיתי לוי,<br>והיום באתי<br>להכיר את…״</h2><span class="closing-signature">אמיתי</span></div><div class="closing-copy">{p(COPY['closing']['text'])}<div class="closing-actions">{cta('בואו נדבר על העסק שלכם',generic,'button primary')}<p>שלחו את שם העסק, המיקום וכמה מילים על הסיפור שלכם.</p></div><div class="contact-alternatives"><a href="tel:+972523898467"><bdi>052-389-8467</bdi></a><a href="mailto:amitai3386@gmail.com"><bdi>amitai3386@gmail.com</bdi></a></div></div></div></section>
</main>
<footer><div class="wrap footer-inner"><div class="wordmark"><span>לוי</span><span>בא להכיר</span></div><p>האנשים והסיפורים שמאחורי העסקים</p><p>אמיתי לוי · ראש העין</p></div></footer>
<div class="sticky-contact">{cta('בואו נכיר את העסק שלכם',generic,'button primary')}</div>
<dialog id="photo-dialog" aria-labelledby="photo-title"><button class="dialog-close" type="button" aria-label="סגירת צילום המסך">×</button><h2 id="photo-title"></h2><img id="dialog-image" alt=""><p>צילום מסך מעבודה קודמת</p></dialog>
</body></html>'''
(ROOT/'dist/index.html').write_text(html)
print('Built dist/index.html')
