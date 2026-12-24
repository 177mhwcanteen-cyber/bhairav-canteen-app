#!/usr/bin/env python3
"""🔁 भैरव ← 177 MH का पूरा चलता कोड (06-12-2026, विक्रम जी: "पुराने कोड पर भरोसा नहीं — 177 वाला ही, बिल्कुल नया")

उपयोग:  python3 scripts/mh-sync.py <177-MH- रिपो का रास्ता>
क्या करता है:
  • web/ (कोड, पन्ने, आवाज़ें, फ़ॉन्ट-लिस्ट), android/, scripts/, tests/, package*.json, CI, firestore.rules, docs (सिर्फ़ ऊपर वाली .txt/.md) — 177 से हू-ब-हू
  • ⛔ डेटा कभी नहीं: 177 का migrate.json, web/data, web/p, docs/खरीद-बही, सामान-इनबॉक्स, किट, फोटो-संग्रह
  • भैरव की पहचान बचाता है: web/config.js (org bhairav + Firebase bhairav-canteen), icon/manifest, android आइकन, capacitor.config.json,
    APK की चाबी (BH_KEYSTORE_B64/BH_KS_PASS), पैकेज in.bhairav.canteen, नाम "भैरव कैंटीन", UPI, साथियों का लॉगिन-डोमेन
  • नाम बदलना NAMES सूची से (क्रम ज़रूरी — लंबा पहले)
आगे भी 177 में कोई सुधार हो तो यही चलाओ → build → टेस्ट → push।
"""
import os, re, shutil, sys, json

MH = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "../177-mh-")
BH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
assert os.path.exists(os.path.join(MH, "web/se-platform.js")), "177 रिपो नहीं मिला: " + MH
assert 'org: "bhairav"' in open(os.path.join(BH, "web/config.js"), encoding="utf8").read(), "यह भैरव रिपो नहीं!"

# --- नाम: 177 → भैरव (लंबे वाक्य पहले) ---
KEEP_PHRASES = ["177 MH से", "177 MH transfer", "MH177_", 'mh177:"177 वेट कैंटीन"']          # भैरव में 177 MH से माल आता है — ये वैसे ही रहें
NAMES = [
    ("177 वेट कैंटीन · बाड़मेर", "भैरव कैंटीन · जसाई"),
    ("177 MH वेट कैंटीन (बाड़मेर", "भैरव कैंटीन (जसाई, बाड़मेर"),
    ("177 MH WET CANTEEN", "BHAIRAV CANTEEN"), ("177 MH CANTEEN", "BHAIRAV CANTEEN"), ("177 WET CANTEEN", "BHAIRAV CANTEEN"),
    ("177 MH Wet Canteen", "Bhairav Canteen"), ("177 Wet Canteen", "Bhairav Canteen"),
    ("177 MH वेट कैंटीन", "भैरव कैंटीन"), ("177 MH कैंटीन", "भैरव कैंटीन"), ("177 वेट कैंटीन", "भैरव कैंटीन"),
    ("177MH-bill-data-", "BHAIRAV-bill-data-"), ("177Canteen_Customers_", "BhairavCanteen_Customers_"),
    ("staff.mh177canteen.in", "staff.bhairavcanteen.in"),
    ('UPI_FIXED={upi:"6367183480@okbizaxis",payee:"177 MH WET CANTEEN"}', 'UPI_FIXED={upi:"8696283600@okbizaxis",payee:"CHARAN KANCHAN NAKHATDAN"}'),
    ('UPI_FIXED={upi:"gpay-12193164231@okbizaxis",payee:"177 MH WET CANTEEN"}', 'UPI_FIXED={upi:"8696283600@okbizaxis",payee:"CHARAN KANCHAN NAKHATDAN"}'),  # 💳 21-12: 177 का नया Google Pay — भैरव में कभी नहीं
    ('UPI_FIXED={upi:"6367183480@okbizaxis",payee:"BHAIRAV CANTEEN"}', 'UPI_FIXED={upi:"8696283600@okbizaxis",payee:"CHARAN KANCHAN NAKHATDAN"}'),
    ('UPI_FIXED={upi:"gpay-12193164231@okbizaxis",payee:"BHAIRAV CANTEEN"}', 'UPI_FIXED={upi:"8696283600@okbizaxis",payee:"CHARAN KANCHAN NAKHATDAN"}'),
    ("gpay-12193164231@okbizaxis", "8696283600@okbizaxis"),  # 💳 21-12: 177 का नया UPI कहीं भी — भैरव में भैरव का
    ("github.com/177mhwcanteen-cyber/177-MH-/releases", "github.com/177mhwcanteen-cyber/bhairav-canteen-app/releases"),
    ("mh-wet-canteen.apk", "bhairav-canteen.apk"),
    ("177mhwcanteen-cyber.github.io/177-MH-/", "177mhwcanteen-cyber.github.io/bhairav-canteen-app/"),
    ("repos/177mhwcanteen-cyber/177-MH-/", "repos/177mhwcanteen-cyber/bhairav-canteen-app/"),
    ("githubusercontent.com/177mhwcanteen-cyber/177-MH-/", "githubusercontent.com/177mhwcanteen-cyber/bhairav-canteen-app/"),
    ("MH177Canteen_", "BhairavCanteen_"),
    ("177 MH", "भैरव"),
]
CODE_ONLY = [  # सिर्फ़ web कोड में (टेस्ट में नहीं)
    ('logger:"mh177"', 'logger:(window.SE_CONFIG||{}).org||"mh177"'),
    ('release:"mh177@"', 'release:((window.SE_CONFIG||{}).org||"mh177")+"@"'),
    ('org:"mh177"', 'org:(window.SE_CONFIG||{}).org||"mh177"'),
    ('src:sv("mh177")', 'src:sv((window.SE_CONFIG||{}).org||"mh177")'),
]
def rename(t, code=False):
    keep = {}
    for i, k in enumerate(KEEP_PHRASES):
        tok = f"\x00K{i}\x00"; keep[tok] = k; t = t.replace(k, tok)
    for a, b in NAMES: t = t.replace(a, b)
    if code:
        for a, b in CODE_ONLY: t = t.replace(a, b)
    for tok, k in keep.items(): t = t.replace(tok, k)
    return t
TEXT = (".js", ".html", ".css", ".py", ".mjs", ".txt", ".md", ".yml", ".xml", ".gradle", ".java", ".webmanifest")

def copytree(src, dst, skip=lambda rel: False, code=False):
    for root, dirs, files in os.walk(src):
        rel_root = os.path.relpath(root, src)
        dirs[:] = [d for d in dirs if not skip(os.path.normpath(os.path.join(rel_root, d)))]
        for f in files:
            rel = os.path.normpath(os.path.join(rel_root, f))
            if skip(rel): continue
            s, d = os.path.join(root, f), os.path.join(dst, rel)
            os.makedirs(os.path.dirname(d), exist_ok=True)
            if f.endswith(TEXT):
                t = open(s, encoding="utf8", errors="surrogateescape").read()
                open(d, "w", encoding="utf8", errors="surrogateescape").write(rename(t, code))
            else: shutil.copy2(s, d)

def wipe(path, keep=()):
    for f in os.listdir(path):
        if f in keep: continue
        p = os.path.join(path, f)
        shutil.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else os.remove(p)

# ---------- web ----------
W, MW = os.path.join(BH, "web"), os.path.join(MH, "web")
WEB_KEEP = {"config.js", "icon.png", "manifest.webmanifest"}
_RK = os.path.join(W, "order", "rank.json"); _rk_old = open(_RK, encoding="utf-8").read() if os.path.exists(_RK) else None  # भैरव का अपना क्रम बचाओ
wipe(W, keep=WEB_KEEP | {"data", "p", "migrate.json"})  # ⛔ भैरव का डेटा/पहचान-सूची/फोटो कभी नहीं मिटे
def web_skip(rel):
    top = rel.split(os.sep)[0]
    # 🔥 14-12: order/rank.json = 177 की बिक्री का क्रम (177 का डेटा) — भैरव में कभी नहीं; भैरव का अपना क्रम उसका order-rank.yml बनाता है
    return top in WEB_KEEP or top in ("data", "p", "migrate.json") or rel in (os.path.join("order", "qr.png"), os.path.join("order", "rank.json"), os.path.join("order", "icon-192.png"),
        os.path.join("order", "rates.json"))  # 🏢 17-12 (विक्रम जी: हाँ): rates.json = 177 के भाव + 177 का UPI — भैरव के ग्राहक-पेज पर नेट/सीमा में दिख जाती; भैरव के भाव उसके अपने pub/rates से
copytree(MW, W, web_skip, code=True)
os.makedirs(os.path.join(W, "data", "items"), exist_ok=True)
if not os.path.exists(os.path.join(W, "data/items/index.json")):
    json.dump({"org": "bhairav", "packs": []}, open(os.path.join(W, "data/items/index.json"), "w"), ensure_ascii=False)
os.makedirs(os.path.join(W, "order"), exist_ok=True)
if _rk_old is not None: open(_RK, "w", encoding="utf-8").write(_rk_old)
elif not os.path.exists(_RK): json.dump({"v": 1, "d": "", "note": "Bhairav: order of items, filled daily by order-rank.yml", "r": {}}, open(_RK, "w"), ensure_ascii=False)
if not os.path.exists(os.path.join(W, "migrate.json")):
    json.dump({"_org": "bhairav", "items": {}}, open(os.path.join(W, "migrate.json"), "w"), ensure_ascii=False, indent=1)

# ---------- android (भैरव पहचान बचाकर) ----------
A, MA = os.path.join(BH, "android"), os.path.join(MH, "android")
keep_res = {}
for root, _, files in os.walk(os.path.join(A, "app/src/main/res")):
    for f in files:
        p = os.path.join(root, f); rel = os.path.relpath(p, A)
        if "mipmap" in rel or rel.endswith("ic_launcher_background.xml") or "drawable" in rel or rel.endswith("values/strings.xml"):
            keep_res[rel] = open(p, "rb").read()
wipe(A)
def and_skip(rel): return "/build/" in "/" + rel.replace(os.sep, "/") + "/" or rel.endswith(".jks") or rel.startswith(".gradle")
copytree(MA, A, and_skip)
jdir_m, jdir_b = os.path.join(A, "app/src/main/java/in/mh177"), os.path.join(A, "app/src/main/java/in/bhairav")
if os.path.exists(jdir_m): shutil.move(jdir_m, jdir_b)
for rel, data in keep_res.items():
    p = os.path.join(A, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(data)
# MH की strings.xml में नए शब्द हों (जैसे सुलभता) तो भैरव वाली में जोड़ो
ms = open(os.path.join(MA, "app/src/main/res/values/strings.xml"), encoding="utf8").read()
bp = os.path.join(A, "app/src/main/res/values/strings.xml"); bs = open(bp, encoding="utf8").read()
for m in re.finditer(r'<string name="([^"]+)">.*?</string>', ms, re.S):
    if f'name="{m.group(1)}"' not in bs: bs = bs.replace("</resources>", "    " + rename(m.group(0)).replace("177 ", "भैरव ") + "\n</resources>")
open(bp, "w", encoding="utf8").write(bs)
for root, _, files in os.walk(A):
    for f in files:
        if not f.endswith((".java", ".gradle", ".xml", ".json", ".properties")): continue
        p = os.path.join(root, f); t = open(p, encoding="utf8", errors="surrogateescape").read()
        t2 = (t.replace("in.mh177.canteen", "in.bhairav.canteen").replace("MH_KEYSTORE_B64", "BH_KEYSTORE_B64").replace("MH_KS_PASS", "BH_KS_PASS")
                .replace('storeFile file("mh177-release.jks")', 'storeFile file("bhairav-release.jks")').replace('keyAlias "mh177"', 'keyAlias "bhairav"')
                .replace("signingConfigs.mh177", "signingConfigs.bhairav").replace("        mh177 {", "        bhairav {"))
        if t2 != t: open(p, "w", encoding="utf8", errors="surrogateescape").write(t2)

# ---------- scripts, tests, CI, package, rules ----------
for d in ("scripts", "tests"):
    keep = {"mh-sync.py", "bh-claude-head.md"} if d == "scripts" else set()
    wipe(os.path.join(BH, d), keep=keep)
    copytree(os.path.join(MH, d), os.path.join(BH, d), lambda rel: rel in ("mh-sync.py", "bh-claude-head.md") or rel.startswith("__pycache__"))
for root, _, files in os.walk(os.path.join(BH, "tests")):   # टेस्ट का नमूना-डेटा (सिर्फ़ टेस्ट में) — नाम वही बदलें जो कोड में बदले
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f); t = open(p, encoding="utf8").read(); open(p, "w", encoding="utf8").write(rename(t))
for f in ("package.json", "package-lock.json", "firestore.rules"):
    t = open(os.path.join(MH, f), encoding="utf8").read()
    if f == "package.json": t = t.replace('"name": "177-mh', '"name": "bhairav')
    open(os.path.join(BH, f), "w", encoding="utf8").write(rename(t))
G, MG = os.path.join(BH, ".github/workflows"), os.path.join(MH, ".github/workflows")
for f in ("build.yml", "check.yml", "design-check.yml", "pehchan.yml", "claude-in.yml", "kharid.yml"):  # 06-12: design-check · 11-12: claude-in (🧑‍💼 Claude-डिब्बा, claude_box.py अब संस्था-वार) + kharid (📒 भैरव का अपना खरीद-रजिस्टर)
    t = open(os.path.join(MG, f), encoding="utf8").read()
    t = (t.replace("MH_KEYSTORE_B64", "BH_KEYSTORE_B64").replace("MH_KS_PASS", "BH_KS_PASS").replace("mh177-release.jks", "bhairav-release.jks")
          .replace("mh-wet-canteen", "bhairav-canteen"))
    open(os.path.join(G, f), "w", encoding="utf8").write(rename(t))
# 11-12: claude-in.yml अब नहीं हटती — claude_box.py भैरव के config.js से bhairav-canteen पढ़ता है
# ---------- docs (सिर्फ़ ऊपर वाली कोड की फ़ाइलें; डेटा वाले फ़ोल्डर नहीं) ----------
D, MD = os.path.join(BH, "docs"), os.path.join(MH, "docs")
wipe(D, keep={"SHURU-YAHAN-SE.md", "हैंडओवर-भैरव-पूरी-जानकारी.md", "बड़ा-काम-07-12.txt"})  # 07-12: भैरव की अपनी फ़ाइलें
for f in os.listdir(MD):
    p = os.path.join(MD, f)
    if os.path.isfile(p) and f.endswith((".txt", ".md")) and f not in ("SHURU-YAHAN-SE.md", "sentry-log.md", "khep-jaanch.md") and not f.startswith("SHURU-"):  # 24-12: 177 का पुराना SHURU भी नहीं
        shutil.copy2(p, os.path.join(D, f))
# ---------- CLAUDE.md = भैरव का ऊपरी हिस्सा + 177 की निर्देश-फ़ाइल (नाम बदलकर) ----------
head = open(os.path.join(BH, "scripts/bh-claude-head.md"), encoding="utf8").read()
body = open(os.path.join(MH, "CLAUDE.md"), encoding="utf8").read()
if body.startswith("## 📊 डेटा ही ताक़त है"): body = body.split("\n\n", 1)[1]   # 14-12: यह नियम भैरव के ऊपरी हिस्से (bh-claude-head.md) में है
body = body.replace("`177mhwcanteen-cyber/mh177-hisab` की `kharid-bahi/`", "`177mhwcanteen-cyber/bhairav-hisab` की `kharid-bahi/`").replace("kharid_lock.py <mh177-hisab>", "kharid_lock.py <bhairav-hisab>")
body = rename(body)
# 24-12: 177 की फ़ाइल का "यह रिपो 177 है" वाला वाक्य भैरव में उल्टा पढ़ा जाता था
body = re.sub(r"- यह रिपो \*\*भैरव\*\* \(.*?यहाँ से लाती है;", "- यह रिपो **भैरव** (`web/config.js` `org:\"bhairav\"`, Firebase `bhairav-canteen`)। कोड यहाँ हाथ से कभी नहीं — पहले 177 रिपो में बदलो, फिर `python3 scripts/mh-sync.py <177 का रास्ता>`;", body)
body = body.replace("- Firebase `mh177-canteen` (Firestore", "- Firebase `bhairav-canteen` (Firestore").replace("org `vbe-46`, project `mh177-canteen`", "org `vbe-46`, project `bhairav-canteen`")
open(os.path.join(BH, "CLAUDE.md"), "w", encoding="utf8").write(head + body)
print("✅ 177 MH का कोड भैरव में आ गया (डेटा नहीं) — अब: node scripts/build.mjs && टेस्ट")
