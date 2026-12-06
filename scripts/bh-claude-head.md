# भैरव कैंटीन ऐप (15 भैरव बटालियन, जसाई, बाड़मेर) — किसी भी Claude के लिए पहले यह पढ़ें

> 📘 **सबसे पहले `docs/हैंडओवर-भैरव-पूरी-जानकारी.md`** — विक्रम जी की सोच, 06-12 का पूरा बदलाव, अभी की हालत, Firebase नियम, आगे का तरीका। फिर `docs/SHURU-YAHAN-SE.md`।

> **06-12-2026 (विक्रम जी): पुराना भैरव कोड पूरा हटाया — अब यह ऐप 177 MH का चलता कोड हू-ब-हू है** ("पुराने कोड पर भरोसा नहीं, बिल्कुल नया; सब कुछ 177 जैसा")।
> कोड कभी यहाँ हाथ से न बदलो — पहले 177 रिपो (`177mhwcanteen-cyber/177-MH-`) में बदलो, फिर यहाँ:
> `python3 scripts/mh-sync.py <177 रिपो का रास्ता>` → `node scripts/build.mjs` → पूरे टेस्ट (www की नकल पर) → push।
> स्क्रिप्ट 177 का web/android/scripts/tests/CI/rules/docs लाती है, नाम "भैरव कैंटीन" करती है और **डेटा कभी नहीं** लाती।

## भैरव का अपना (स्क्रिप्ट इन्हें कभी नहीं छूती)
- `web/config.js`: `org:"bhairav"`, Firebase `bhairav-canteen` (वही पुराना — लॉगिन, पुराने बिल, उधार सुरक्षित), मालिक की दोनों ईमेल-छाप,
  `freshTs` (🆕 नई शुरुआत: इस समय से पहले के सारे सामान मालिक का फोन एक बार छिपाता है — `active:false, hiddenBy:"fresh-…"`, मिटते नहीं; SPK.fresh),
  `wa`, `stores` (ऑर्डर-पेज 177 जैसा), updateUrl (भैरव का Pages)।
- UPI `8696283600@okbizaxis` · CHARAN KANCHAN NAKHATDAN · साथियों का लॉगिन-डोमेन `staff.bhairavcanteen.in` · अपना बारकोड `2900000…` (SE.OWNPFX)।
- `web/icon.png`, `web/manifest.webmanifest`, `capacitor.config.json` (in.bhairav.canteen), android आइकन/strings, APK चाबी `BH_KEYSTORE_B64/BH_KS_PASS`।
- `web/migrate.json` = `{"_org":"bhairav","items":{}}` · `web/data/items/` = भैरव की खेपें (`org:"bhairav"`), `web/p/` = भैरव की फोटो।

## सामान कैसे चढ़ता है
- विक्रम जी सामान की फोटो भेजते हैं → Claude पढ़कर भैरव की खेप बनाता है (`python3 scripts/pack.py add <खेप.json>`, हर खेप में `"org":"bhairav"`),
  फोटो ≤20 KB `web/p/<id>.jpg` → push → मालिक के फोन पर "ऐप अपडेट करें" से अपने-आप। तरीका docs/सामान-चढ़ाना-प्रॉम्प्ट.txt (177 वाला ही)।
- ⛔ 177 MH का कोई भी डेटा (सामान-सूची, भाव, खरीद, सप्लायर, सिगरेट-कोड, रैक-नक्शा, फोटो) यहाँ कभी नहीं — `scripts/org-guard.mjs` build रोकता है।

## 🔥 Firebase नियम
`firestore.rules` 177 वाले ही (मालिक = दोनों ईमेल)। बदलने के बाद विक्रम जी Firebase कंसोल (bhairav-canteen) → Firestore → Rules में चिपकाकर Publish करते हैं।

---
नीचे 177 MH की पूरी निर्देश-फ़ाइल है (नाम भैरव किए गए) — सारे नियम, ढाँचा, टेस्ट यहाँ भी वैसे ही लागू।
⚠ उसमें जहाँ org "mh177", Firebase "mh177-canteen", पता "आकाशवाणी रोड / मिलिट्री हॉस्पिटल", 177 की बही/रैक-नक्शा/सामान-इनबॉक्स लिखा है — वह 177 MH की बात है; भैरव के लिए ऊपर वाला हिस्सा और हैंडओवर फ़ाइल सही है।

