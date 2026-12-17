/* भैरव कैंटीन — सेटिंग
   firebase: Firebase कंसोल → Project settings → Web app से मिला कोड यहाँ आता है।
   (यह गुप्त नहीं है — डेटा की सुरक्षा firestore.rules से होती है) */
window.SE_CONFIG = {
  org: "bhairav", // 🏢 संस्था — कभी न बदलें (177 MH का "mh177")
  firebase: {
    // Firebase प्रोजेक्ट "bhairav-canteen" (marwarrasoimr@gmail.com) — 26-10-2026
    apiKey: "AIzaSyDjDe0x6qL1HNABh9QJs3T4xH1ar07uu3k",
    authDomain: "bhairav-canteen.firebaseapp.com",
    projectId: "bhairav-canteen",
    storageBucket: "bhairav-canteen.firebasestorage.app",
    messagingSenderId: "780214438822",
    appId: "1:780214438822:web:bebe86bf0d883508505d67"
  },
  // मालिक की ईमेल की छाप (SHA-256) — ईमेल यहाँ साफ़ नहीं लिखी जाती
  ownerHash: ["d05c53d3cdca521782c90e21f807a1add61726965096709cb1ae4f3612b96151", "faa61c07b7ccc34cd10502cf475eb852ff0413a045c95108294f12fbe07c2d37"], // भैरव वाली + 177 वाली ईमेल (एक मालिक)
  // 📦 07-12: चालान (177 MH → भैरव) — 177 का सिर्फ़ सार्वजनिक pub/tr_* (चालान) पढ़ने के लिए
  peer: { name: "177 MH", project: "mh177-canteen", key: "AIzaSyBhvxZD72IquK2VFda9IbtWuDd5kh4EpPY" },
  ownerName: "विक्रम जी",
  // Google Apps Script वेब-ऐप का URL (…/exec) — खरीद के बिल की फोटो Drive में भेजने के लिए
  photoUrl: "",
  // 🆕 06-12-2026 (विक्रम जी): पूरा नया कोड (177 MH वाला) — इस समय से पहले के सारे सामान मालिक का फोन एक बार छिपाएगा (मिटते नहीं; SPK.fresh)
  // ♻️ 07-12-2026 (विक्रम जी): "किराना का सामान डिलीट नहीं करना था" — freshTs हटाया (अब कुछ नहीं छिपेगा) और उस नई शुरुआत से छिपा किराना सामान एक बार वापस (SPK.unfresh)
  // ↩️ 07-12-2026 रात (विक्रम जी: "वह गलती से लिखा था — पहले वाला कर दो"): unfresh हटाया; जो वापस खुला था वह फिर छिपे (SPK.rehide)
  rehide: "fresh-1796566317980",
  // 🧹 17-12-2026 (विक्रम जी): सारा स्टॉक एक बार शून्य (SPK.zero) — 18-12-2026 रात 12 बजे (IST) से पुराना हर स्टॉक 0, मालिक के फ़ोन पर एक बार;
  //    पहले की गिनती settings/zero_Z-20261217 + stockLog में। दोबारा करना हो तो नया id + ts (वही id दोबारा नहीं चलता)
  zero: { id: "Z-20261217", ts: 1797530580936 },  // ⏱ 17-12 रात: समय "अभी" किया — नया स्टॉक (खेप S-20261217-01) शून्य से कभी न छुए
  // 💬 ग्राहक-पेज का WhatsApp बटन · 🛍️ ऑर्डर-पेज (177 जैसा, विक्रम जी 06-12: "सब कुछ 177 जैसा")
  wa: "6367183480",
  // 🚫🥬 07-12-2026 (विक्रम जी): भैरव में सब्ज़ी-फल बिल्कुल नहीं — sabji हटाया (se-sabji/ऑर्डर-पेज अपने-आप बंद)। वापस कभी न जोड़ें।
  stores: { rasoi: { pid: "marwar-rasoi-24d56", key: "AIzaSyBRBI02RqhoNztujaI46xajEOu7ETguE4U" } },
  // 🛰️ Sentry: गलतियाँ vbe-46/bhairav-canteen में (06-12-2026) — 177 वाला project अलग
  sentry: "https://f841c87e4e202623c009fc7ce0277f64@o4512552656044032.ingest.us.sentry.io/4512555606736896",
  updateUrl: "https://177mhwcanteen-cyber.github.io/bhairav-canteen-app/",
  // 📲 13-12-2026 (विक्रम जी): ऐप के अंदर से नया APK — सिर्फ़ इसी संस्था का पक्का releases/latest (भैरव का अलग; कभी न मिलें)
  apk: { repo: "177mhwcanteen-cyber/bhairav-canteen-app", name: "bhairav-canteen.apk", pkg: "in.bhairav.canteen" },
  // 🔐 रुके बिलों का ताले वाला बैकअप: हिसाब-रिपो bhairav-hisab की सार्वजनिक चाबी (chabi/pub.json; निजी हिस्सा सिर्फ़ उसके Action में, Secret CX_PASS)
  bkp: { kid: "k1796985441", pub: "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA91ZjZGhe5+fan7+Q2w0+iS9saIjPaqV2JKOUDaBgGRVajzp9ljII7jZdoI1snfBq7UY0GNkzH2B3HNw1Cv/SjzY1W1ncexsY+fTYdCQ2eLjtEi45pswxd58Ol4c2LNglsPoNU8YxiYNFVRPRjusnoE7p4ZU5jXHTI9kgnHM179Ol52VDI1Lc0kMlpy5dmto/1jZhMl7U3F30TTrKatyB3gpf4t7S0zWWkN50NWQ4J+hngPldIzZ6w+GV+wg7NWQBU+Z/gT4UKrWQboIgqparucqpSkuQorKy/Xb6f8vC0R2+JMJZY8nVhNG9UVaSMB3yotoMjzlrQQsNcU6Xcqm2IQIDAQAB" },
  bkpWa: "9509553600", // 📤 रुके बिल की फ़ाइल WhatsApp पर इसी नंबर (मालिक) को
};
