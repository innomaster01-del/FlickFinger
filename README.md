<p align="center"><img src="www/icon-512.png" width="160" alt="FlickFinger"></p>

<h1 align="center">FlickFinger</h1>

<p align="center">פארק אקסטרים בתלת־ממד שמשחקים בו עם האצבעות: סקייטבורד, רולר, קורקינט ו-BMX.</p>

## הורדה לאנדרואיד

1. נכנסים ל-**Releases** בצד ימין של דף הריפו, ובוחרים את הגרסה האחרונה.
2. מורידים בטלפון את הקובץ `FlickFinger-1.0.X.apk`.
3. פותחים אותו ומאשרים "התקנה ממקור לא ידוע" (פעם אחת).

כל `push` לענף `main` בונה APK חדש ומפרסם אותו שם באופן אוטומטי (‏GitHub Actions, הקובץ `.github/workflows/android.yml`). הבנייה לוקחת בערך 6–8 דקות.

## איך משחקים (בטלפון)

| תנועה | מה קורה |
|---|---|
| אגודל שמאל | נסיעה, בלימה, פנייה, איזון על מעקה |
| הקשה על הזנב / האף | ‏OLLIE / NOLLIE |
| זנב + הצלפה ↗ / ↖ | ‏KICKFLIP / HEELFLIP |
| זנב + הצלפה ↑ | ‏FRONT FLIP |
| זנב + הצלפה → / ← (ארוכה: 360) | ‏SHOVE-IT |
| זנב + הצלפה ↘ / ↙ | ‏360 FLIP / LASER FLIP |
| זנב + הצלפה ↓ | ‏IMPOSSIBLE |
| שתי אצבעות: אחת למטה, אחת למעלה | ‏SCISSOR FLIP |
| שתי אצבעות נפתחות לצדדים | ‏SPLIT SHOVE-IT |
| שתי אצבעות זו לעבר זו | ‏PINCH FLIP |
| הקשה על הצד / + החלקה למטה / למעלה | פליפ / וריאל / הארדפליפ |
| עיגול באוויר | ספין 180 / 360 |
| להחזיק באמצע באוויר | גראב |

בכל ענף אותן תנועות עושות את הטריקים של אותו ענף. במחשב: ‏WASD, ‏SPACE, מקשי ‎1–0, ‏Q/E, ‏F.

## מבנה

- `www/` – המשחק עצמו (‏three.js r170), הלוגו והאייקונים. ‏three.js והגופנים מועתקים פנימה ב-`npm run vendor`, כך שהאפליקציה עובדת בלי אינטרנט.
- `assets/` – אייקון, אייקון אדפטיבי ומסך פתיחה (נוצרים מ-`www/logo.svg` עם `python3 tools/make_art.py`).
- `capacitor.config.json` – שם האפליקציה (`FlickFinger`) ומזהה החבילה `com.innomaster.flickfinger` (לא משנים אחרי העלאה לחנות).
- תיקיית `android/` לא נשמרת בריפו: היא נוצרת מחדש בכל בנייה.

## הרצה מקומית

```bash
npm install
npm run serve          # המשחק בדפדפן: http://localhost:8080
npm run android:apk    # APK מקומי (צריך Android Studio / Android SDK ו-Java 21)
```

## חתימה קבועה (מומלץ לפני שמפיצים)

בלי הגדרה, ה-APK נחתם במפתח דיבאג ששמור במטמון של GitHub Actions. אם המטמון נמחק (אחרי 7 ימים בלי בנייה), גרסה חדשה לא תותקן מעל הישנה וצריך להסיר ולהתקין מחדש. כדי שזה לא יקרה, יוצרים מפתח משלכם פעם אחת:

```bash
keytool -genkeypair -v -keystore flickfinger.jks -alias flickfinger -keyalg RSA -keysize 2048 -validity 10000
base64 -w0 flickfinger.jks    # ב-Mac: base64 -i flickfinger.jks
```

ומוסיפים ב-**Settings → Secrets and variables → Actions** שלושה סודות: `ANDROID_KEYSTORE_BASE64` (הפלט של base64), `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS` (‏`flickfinger`). שומרים את קובץ ה-`.jks` במקום בטוח ולא מעלים אותו לריפו.

## לשחק מהדפדפן

פעם אחת: **Settings → Pages → Source: GitHub Actions**, ואז **Actions → Play in the browser → Run workflow**. המשחק יהיה זמין בכתובת `https://innomaster01-del.github.io/FlickFinger/`.
