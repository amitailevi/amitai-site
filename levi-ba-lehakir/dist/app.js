/* Interaction only: no analytics, lead collection, or background requests. */
const businessIdeas = {
  barber: {
    opener: 'אני אמיתי לוי, והיום באתי להכיר את האדם שמאחורי המספרה הזאת.',
    questions: ['איך התחלת לספר, ומה גרם לך לפתוח את המקום שלך?', 'מה חשוב לך לברר לפני שאתה מתאים תספורת למי שיושב בכיסא?', 'מה היית רוצה שמי שמגיע אליך בפעם הראשונה יידע על דרך העבודה שלך?'],
    shot: 'שיחה ליד הכיסא, סידור עמדת העבודה ורגע שממחיש את הגישה של הספר. משתתפים בצילום מי שמסכימים לכך.'
  },
  cafe: {
    opener: 'אני אמיתי לוי, והיום באתי להכיר את האדם ואת הסיפור שמאחורי המקום הזה.',
    questions: ['מה רצית שאנשים ירגישו כשהם נכנסים לכאן?', 'איזה פריט מהתפריט היית בוחר להציג, ומה הסיפור שלו?', 'איך תעזור למישהו שמגיע בפעם הראשונה ומתלבט מה להזמין?'],
    shot: 'פריט אחד מהתפריט, שלב בהכנה וההגשה שלו, יחד עם הסיפור שבעל המקום מספר עליו.'
  },
  garage: {
    opener: 'אני אמיתי לוי, והיום באתי להכיר את בעל המוסך ולשמוע איך הוא ניגש לרכב שמגיע אליו.',
    questions: ['איך הגעת לתחום, ומה חשוב לך במפגש עם מי שמביא אליך את הרכב?', 'איזו שאלה כדאי לבעל הרכב לשאול כדי להבין מה הטיפול כולל?', 'תוכל להראות בדיקה אחת ולהסביר מה היא מלמדת אותך?'],
    shot: 'שיחה עם בעל המקצוע, תקריב של בדיקה והסבר קצר בשפה פשוטה על מה רואים ולמה בודקים אותו.'
  },
  shop: {
    opener: 'אני אמיתי לוי, והיום באתי להכיר את האדם שמאחורי החנות הזאת ולגלות מה יש בין המדפים.',
    questions: ['איך נולדה החנות, ואיך אתה בוחר אילו מוצרים להכניס אליה?', 'מה לקוח צריך לספר לך כדי שתוכל לעזור לו לבחור?', 'תוכל להראות פרט אחד שכדאי לבדוק לפני שקונים מוצר כזה?'],
    shot: 'מוצר בידיים, הדגמה קצרה ושאלה אמיתית של לקוחות. אפשר לבנות סרטון סביב עצה אחת לבחירה שמתאימה לצורך.'
  },
  bakery: {
    opener: 'אני אמיתי לוי, והיום באתי להכיר את מה שקורה מאחורי הדלפק של המאפייה הזאת.',
    questions: ['איך התחיל הקשר שלך לאפייה, ואיך הגעת לפתוח את המקום?', 'מה קורה כאן לפני שהלקוחות הראשונים מגיעים?', 'באיזה פרט בהכנת המאפה הזה חשוב לך במיוחד לדייק?'],
    shot: 'מאפה אחד, שלב בהכנה, תקריב של העבודה והצגת התוצאה. בעל המקצוע מספר על הפרט שבחר להראות.'
  },
  carpentry: {
    opener: 'אני אמיתי לוי, והיום באתי להכיר את בעל הנגרייה ולראות איך רעיון מקבל צורה בעץ.',
    questions: ['מה משך אותך לעבודה בעץ?', 'מה אתה שואל לקוח לפני שאתה מתחיל לתכנן עבורו רהיט?', 'איזה פרט בעבודה שלך היית רוצה להראות מקרוב, ולמה הוא חשוב?'],
    shot: 'שרטוט, חומר הגלם ופרט ברהיט המוגמר. בעל הנגרייה מספר על בחירה אחת שעשה בדרך ועל מה שהנחה אותו.'
  }
};

const tabs = [...document.querySelectorAll('[data-business]')];
const panel = document.getElementById('idea-panel');
function chooseBusiness(button, moveFocus = false) {
  const idea = businessIdeas[button.dataset.business];
  if (!idea) return;
  tabs.forEach(tab => {
    const selected = tab === button;
    tab.setAttribute('aria-selected', String(selected));
    tab.tabIndex = selected ? 0 : -1;
  });
  panel.setAttribute('aria-labelledby', button.id);
  document.getElementById('idea-opener').textContent = idea.opener;
  document.getElementById('idea-shot').textContent = idea.shot;
  const questions = document.getElementById('idea-questions');
  questions.replaceChildren(...idea.questions.map(text => {
    const item = document.createElement('li');
    item.textContent = text;
    return item;
  }));
  if (moveFocus) button.focus();
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => chooseBusiness(tab));
  tab.addEventListener('keydown', event => {
    let next;
    if (event.key === 'ArrowLeft') next = (index + 1) % tabs.length;
    if (event.key === 'ArrowRight') next = (index - 1 + tabs.length) % tabs.length;
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = tabs.length - 1;
    if (next !== undefined) {
      event.preventDefault();
      chooseBusiness(tabs[next], true);
    }
  });
});

const dialog = document.getElementById('photo-dialog');
let returnFocus;
if (dialog && typeof dialog.showModal === 'function') {
  document.querySelectorAll('[data-lightbox]').forEach(link => {
    link.addEventListener('click', event => {
      event.preventDefault();
      returnFocus = link;
      document.getElementById('photo-title').textContent = link.dataset.title;
      const photo = document.getElementById('dialog-image');
      photo.src = link.getAttribute('href');
      photo.alt = link.querySelector('img').alt;
      dialog.showModal();
    });
  });
  dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => returnFocus?.focus());
}
