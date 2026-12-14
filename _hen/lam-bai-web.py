# LAM TRANG BAI VIET cho https://inphong.com (anh Phong chot 07/12/2026 ~23:5x qua 📘; quy cach: Drive GOC NHIN IN-PHONG/web-bai-viet/QUY-CACH-BAI-SEO.md)
# DOC : Drive GOC NHIN IN-PHONG/web-bai-viet/bai/*.md   (moi bai 1 file: dau file la "--- khoa: gia tri ---", sau do noi dung kieu Markdown)
#        Drive GOC NHIN IN-PHONG/web-bai-viet/bai/anh/<duong_dan>.(png|jpg|webp)  (anh dau bai tu chon – khong co thi script tu ve anh bia)
# GHI : kho web (WEB_THU_MUC): <chuyen-muc>/<duong-dan>/index.html, 4 trang chuyen muc, /tac-gia/phong/, /bai.css, anh/bai/*.webp,
#        sitemap.xml (chi cac dong bai/chuyen muc/tac gia), index.html CHI GIUA 2 MOC "BAI-VIET:BAT_DAU/KET_THUC" (KHONG dung CLIP / CLIP-O)
#        + so Drive web-bai-viet/so-bai-web.csv (them/sua dong theo duong dan; GIU cot kiem_dat do nguoi kiem dien)
# Dung:  python3 lam-bai-web.py            -> kiem tung bai, co LOI thi DUNG, KHONG ghi gi; khong loi thi sinh trang
#        python3 lam-bai-web.py --kho      -> chi kiem + bao, khong ghi
#        python3 lam-bai-web.py --ra <kho web> --nguon <thu muc bai>
# Bai "dang: khong" -> bo qua (khong len web). Dong cuoi in "BAI WEB: n bai (...)".
# HEN GIO (anh chot 08/12 qua 📘): "dang_luc: 2026-12-09T07:00+07:00" -> bai CHI len (trang, chuyen muc, trang chu, sitemap, Doc them)
#        khi gio dang <= bay gio. Moi lan chay that: chep bai nguon + script vao kho web _hen/ de GitHub Actions
#        (.github/workflows/hen-gio-bai.yml, 15 phut/lan) chay "--may-chu" dua bai toi gio len – KHONG can Drive.
#        python3 lam-bai-web.py --rai 3/ngay --tu 2026-12-09   -> xep gio cho bai CHUA co dang_luc + CHUA len web (07:00 12:00 19:00)
import argparse, csv, datetime as dt, glob, html, json, os, re, shutil, subprocess, sys, tempfile, unicodedata, base64

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import cau_hinh
    CH = cau_hinh.doc()
    GOC_NHIN = os.path.join(os.path.dirname(CH.gt("THU_MUC_BAI_DRIVE")), "GOC NHIN IN-PHONG")
except ImportError:  # may chu GitHub: khong co cau_hinh.py / Drive -> phai dua --ra --nguon
    CH, GOC_NHIN = None, ""
ap = argparse.ArgumentParser()
ap.add_argument("--ra", default=CH.gt("WEB_THU_MUC") if CH else None)
ap.add_argument("--nguon", default=os.path.join(GOC_NHIN, "web-bai-viet", "bai") if CH else None)
ap.add_argument("--so", default=os.path.join(GOC_NHIN, "web-bai-viet", "so-bai-web.csv") if CH else None)
ap.add_argument("--may-chu", action="store_true", help="GitHub Actions: chi dua bai toi gio len, khong ve anh, khong ghi so, khong chep _hen")
ap.add_argument("--gio", help="gia lap 'bay gio' (thu): 2026-12-09T07:00+07:00")
ap.add_argument("--rai", help="xep gio dang, vd 3/ngay")
ap.add_argument("--tu", help="ngay bat dau xep gio, vd 2026-12-09")
ap.add_argument("--khung", default="07:00,12:00,19:00", help="khung gio rai (gio VN)")
ap.add_argument("--kho", action="store_true", help="chi kiem, khong ghi")
ap.add_argument("--ve-lai-anh", action="store_true", help="ve lai anh bia tu dong ke ca khi da co")
A = ap.parse_args()
if not A.ra or not A.nguon: raise SystemExit("LOI – thieu --ra / --nguon (khong co cau_hinh.py)")
KHO = A.ra
VN = dt.timezone(dt.timedelta(hours=7))
WEB = "https://inphong.com"
FB_TRANG = "https://www.facebook.com/gocnhininphong"
TAC_GIA = {"ten": "Phong", "hien": "Phong – In-Phong", "url": WEB + "/tac-gia/phong/"}
DONG_AI = "Bài có AI hỗ trợ soạn, In-Phong kiểm và chịu trách nhiệm nội dung."
CAM = ["tin tức", "bản tin", "tin tổng hợp"]          # ND 147 – co la LOI

CHUYEN_MUC = {  # thu tu = thu tu hien tren trang chu
    "vi-sao": dict(ten="Tí Tin hỏi vì sao", bieu="🔍", mo="Câu hỏi trẻ con hay hỏi, trả lời bằng khoa học dễ hiểu."),
    "meo-cong-nghe": dict(ten="Mẹo công nghệ", bieu="📱", mo="Cách làm từng bước trên điện thoại và máy tính."),
    "tui-tien-thu-tuc": dict(ten="Túi tiền & thủ tục", bieu="💰", mo="Thuế, giấy tờ, hóa đơn: quy định nói gì, mình cần làm gì."),
    "cong-nghe-ai": dict(ten="Công nghệ – AI dễ hiểu", bieu="🤖", mo="AI và công nghệ mới, giải thích không cần biết kỹ thuật."),
}
BAT, KET = "<!-- BAI-VIET:BAT_DAU (lam-bai-web.py tu sinh, khong sua tay) -->", "<!-- BAI-VIET:KET_THUC -->"

e = lambda s: html.escape(str(s), quote=True)

def khong_dau(s):
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn"))).strip()

def ngay_vn(d):
    return f"{d[8:10]}/{d[5:7]}/{d[:4]}"

# ---------- doc file bai ----------
def doc_bai(p):
    t = open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    if not m:
        return None, f"{os.path.basename(p)}: thieu phan dau '---' ... '---'"
    b = {"_file": os.path.basename(p), "_than": m.group(2).strip()}
    for d in m.group(1).split("\n"):
        if ":" in d and not d.lstrip().startswith("#"):
            k, v = d.split(":", 1)
            b[k.strip()] = v.strip()
    return b, ""

# ---------- gio dang (hen gio) ----------
def doc_gio(s):
    """'2026-12-09T07:00+07:00' | '2026-12-09 07:00' (hieu la gio VN) -> datetime co mui gio, hoac None"""
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})(?::(\d{2}))?\s*(Z|[+-]\d{2}:?\d{2})?", (s or "").strip())
    if not m: return None
    y, mo, d, h, mi, se, tz = m.groups()
    if not tz: mu = VN
    elif tz == "Z": mu = dt.timezone.utc
    else:
        tz = tz.replace(":", ""); mu = dt.timezone((1 if tz[0] == "+" else -1) * dt.timedelta(hours=int(tz[1:3]), minutes=int(tz[3:5])))
    try: return dt.datetime(int(y), int(mo), int(d), int(h), int(mi), int(se or 0), tzinfo=mu)
    except ValueError: return None

def gan_gio(b):
    """dat b['_luc'] (datetime) + b['_luc_iso']; co dang_luc thi ngay_dang = ngay cua dang_luc. Tra ve loi (chuoi) hoac ''."""
    if b.get("dang_luc"):
        g = doc_gio(b["dang_luc"])
        if not g: return "'dang_luc' phai dang 2026-12-09T07:00+07:00"
        g = g.astimezone(VN)
        b["_luc"], b["_luc_iso"], b["ngay_dang"] = g, g.isoformat(), g.strftime("%Y-%m-%d")
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", b.get("ngay_dang", "")):
        b["_luc"] = dt.datetime.strptime(b["ngay_dang"], "%Y-%m-%d").replace(tzinfo=VN)
        b["_luc_iso"] = b["ngay_dang"]
    return ""

def ghi_dang_luc(p, g):
    """ghi/sua dong 'dang_luc:' + 'ngay_dang:' trong phan dau file bai"""
    t = open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
    m = re.match(r"(---\n)(.*?)(\n---\n.*)", t, re.S)
    dau = [d for d in m.group(2).split("\n") if not re.match(r"\s*dang_luc\s*:", d)]
    dau = [f"ngay_dang: {g:%Y-%m-%d}" if re.match(r"\s*ngay_dang\s*:", d) else d for d in dau]
    if not any(re.match(r"\s*ngay_dang\s*:", d) for d in dau): dau.append(f"ngay_dang: {g:%Y-%m-%d}")
    i = next(k for k, d in enumerate(dau) if re.match(r"\s*ngay_dang\s*:", d))
    dau.insert(i + 1, f"dang_luc: {g:%Y-%m-%dT%H:%M}+07:00")
    with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(m.group(1) + "\n".join(dau) + m.group(3))

def rai_gio(cac, bay):
    """--rai N/ngay --tu YYYY-MM-DD: xep gio cho bai CHUA co dang_luc va CHUA co trang tren web; xen ke chuyen muc"""
    m = re.fullmatch(r"(\d+)/ngay", A.rai or "")
    khung = [k.strip() for k in A.khung.split(",") if k.strip()]
    if not m or not A.tu or not 1 <= int(m.group(1)) <= len(khung):
        raise SystemExit(f"LOI – dung: --rai 3/ngay --tu 2026-12-09 (toi da {len(khung)}/ngay theo --khung {A.khung})")
    khung = khung[:int(m.group(1))]
    can = [b for b in cac if not b.get("dang_luc") and not os.path.isfile(os.path.join(KHO, b["_duong"].strip("/"), "index.html"))]
    if not can: print("RAI: khong co bai nao can xep gio"); return
    nhom = {}
    for b in sorted(can, key=lambda c: c["_file"]): nhom.setdefault(b["chuyen_muc"], []).append(b)
    thu_tu = []
    while any(nhom.values()):
        for k in list(CHUYEN_MUC):
            if nhom.get(k): thu_tu.append(nhom[k].pop(0))
    da_co = {b["_luc"] for b in cac if b.get("dang_luc")}
    ngay = dt.datetime.strptime(A.tu, "%Y-%m-%d").replace(tzinfo=VN)
    o = []
    while len(o) < len(thu_tu):
        for k in khung:
            h, mi = map(int, k.split(":"))
            g = ngay.replace(hour=h, minute=mi)
            if g > bay and g not in da_co and len(o) < len(thu_tu): o.append(g)
        ngay += dt.timedelta(days=1)
    for b, g in zip(thu_tu, o):
        if not A.kho: ghi_dang_luc(os.path.join(A.nguon, b["_file"]), g)   # --kho: chi in lich, khong ghi file
        b["dang_luc"] = f"{g:%Y-%m-%dT%H:%M}+07:00"; gan_gio(b)
        print(f"RAI: {g:%d/%m %H:%M}  {b['chuyen_muc']:<17} {b['_file']}")
    print(f"RAI: {'(chay kho – CHUA ghi) se' if A.kho else 'da'} xep gio {len(o)} bai ({A.rai} tu {A.tu}, khung {', '.join(khung)})")

# ---------- Markdown toi gian ----------
def dong_chu(s):
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    def lk(m):
        chu, url = m.group(1), m.group(2)
        ngoai = url.startswith("http") and not url.startswith(WEB)
        return f'<a href="{url}"' + (' target="_blank" rel="noopener"' if ngoai else "") + f">{chu}</a>"
    return re.sub(r"\[(.+?)\]\((\S+?)\)", lk, s)

ANH_DONG = re.compile(r"^[ \t]*(!\[[^\]\n]*\]\(\S+?\))[ \t]*$", re.M)

def md(than):
    than = ANH_DONG.sub(lambda m: "\n\n" + m.group(1) + "\n\n", than)  # dong anh dinh lien buoc -> tach thanh khoi rieng
    ra, h2, khoi = [], [], [k for k in re.split(r"\n\s*\n", than) if k.strip()]
    for k in khoi:
        dong = k.split("\n")
        if dong[0].startswith("## "):
            t = dong[0][3:].strip(); h2.append(t)
            ra.append(f'<h2 id="{khong_dau(t).replace(" ", "-")[:60]}">{dong_chu(t)}</h2>')
            if len(dong) > 1: ra.append(md("\n".join(dong[1:]))[0])
        elif dong[0].startswith("### "):
            ra.append(f"<h3>{dong_chu(dong[0][4:])}</h3>")
            if len(dong) > 1: ra.append(md("\n".join(dong[1:]))[0])
        elif all(re.match(r"\s*[-*] ", d) for d in dong):
            ra.append("<ul>" + "".join("<li>" + dong_chu(re.sub(r"^\s*[-*] ", "", d)) + "</li>" for d in dong) + "</ul>")
        elif all(re.match(r"\s*\d+[.)] ", d) for d in dong):
            so = int(re.match(r"\s*(\d+)", dong[0]).group(1))  # danh sach bi anh chen giua -> giu so buoc
            ra.append((f'<ol start="{so}">' if so != 1 else "<ol>") + "".join("<li>" + dong_chu(re.sub(r"^\s*\d+[.)] ", "", d)) + "</li>" for d in dong) + "</ol>")
        elif all(d.strip().startswith("|") for d in dong) and len(dong) >= 2:
            o = lambda d: [x.strip() for x in d.strip().strip("|").split("|")]
            dau, than_b = o(dong[0]), [o(d) for d in dong[2:]]
            ra.append('<div class="bang"><table><thead><tr>' + "".join(f"<th>{dong_chu(x)}</th>" for x in dau) + "</tr></thead><tbody>"
                      + "".join("<tr>" + "".join(f"<td>{dong_chu(x)}</td>" for x in r) + "</tr>" for r in than_b) + "</tbody></table></div>")
        elif len(dong) == 1 and re.fullmatch(r"!\[(.*?)\]\((\S+?)\)", dong[0].strip()):
            alt, src = re.fullmatch(r"!\[(.*?)\]\((\S+?)\)", dong[0].strip()).groups()
            w, h = ANH_TRONG.get(src, (760, 428))
            ra.append(f'<figure class="anh-trong"><img src="{e(src)}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{dong_chu(alt)}</figcaption></figure>')
        elif all(d.startswith("> ") for d in dong):
            ra.append("<blockquote>" + "<br>".join(dong_chu(d[2:]) for d in dong) + "</blockquote>")
        else:
            ra.append("<p>" + "<br>".join(dong_chu(d) for d in dong) + "</p>")
    return "\n".join(ra), h2

ANH_TRONG = {}  # duong dan web -> (rong, cao) cua anh trong than bai

def anh_trong_bai(b, ghi):
    """![chu thich](ten-file.png) trong than bai: file nam o bai/anh/. Doi sang /anh/bai/<duong-dan>-<ten>.webp, rong toi da 760."""
    for d in b["_than"].split("\n"):
        if "![" in d and not ANH_DONG.fullmatch(d):
            raise SystemExit(f"LOI {b['_file']}: anh phai nam 1 dong rieng, khong chen giua chu: {d.strip()[:70]}")
    def doi(m):
        alt, ten = m.group(1), m.group(2)
        if ten.startswith("/") or ten.startswith("http"): return m.group(0)
        nguon = os.path.join(A.nguon, "anh", ten)
        if not os.path.isfile(nguon): raise SystemExit(f"LOI {b['_file']}: khong thay anh bai/anh/{ten}")
        goc = re.sub(r"[^a-z0-9-]", "-", os.path.splitext(ten)[0].lower())
        web = f"/anh/bai/{b['duong_dan']}-{goc}.webp"
        from PIL import Image
        im = Image.open(nguon).convert("RGB")
        if im.width > 760: im = im.resize((760, round(im.height * 760 / im.width)), Image.LANCZOS)
        ANH_TRONG[web] = im.size
        if ghi: im.save(os.path.join(KHO, web.lstrip("/")), "WEBP", quality=80, method=6)
        return f"![{alt}]({web})"
    b["_than"] = re.sub(r"!\[(.*?)\]\((\S+?)\)", doi, b["_than"])

def tach_nguon(than):
    """tach muc '## Nguồn' (cuoi bai) ra rieng -> (than chinh, khoi nguon)"""
    m = re.search(r"^## Nguồn\s*$", than, re.M)
    return (than[:m.start()].strip(), than[m.end():].strip()) if m else (than, "")

def dem_chu(s):
    s = re.sub(r"\[(.+?)\]\(\S+?\)", r"\1", s)
    return len(re.findall(r"[^\s|#*>\-]+", s))

# ---------- kiem 1 bai ----------
BAT_BUOC = ["loai", "chuyen_muc", "tieu_de", "duong_dan", "tu_khoa", "mo_ta", "sapo", "ngay_dang", "anh_alt"]

def kiem(b):
    loi, cb = [], []
    for k in BAT_BUOC:
        if not b.get(k): loi.append(f"thieu '{k}'")
    if loi: return loi, cb
    if b["loai"] not in ("bai", "clip"): loi.append("loai phai la 'bai' hoac 'clip'")
    if b["chuyen_muc"] not in CHUYEN_MUC: loi.append(f"chuyen_muc '{b['chuyen_muc']}' khong co (chi: {', '.join(CHUYEN_MUC)})")
    if b["loai"] == "clip" and not b.get("youtube"): loi.append("trang clip phai co 'youtube' (ID video)")
    for k in ("ngay_dang", "ngay_cap_nhat"):
        if b.get(k) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", b[k]): loi.append(f"'{k}' phai dang YYYY-MM-DD")
    if b.get("ngay_cap_nhat", "") and b["ngay_cap_nhat"] < b["ngay_dang"]: cb.append("ngay_cap_nhat truoc ngay dang")
    if b.get("youtube_ngay") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2})?", b["youtube_ngay"]):
        loi.append("'youtube_ngay' phai dang YYYY-MM-DD hoac YYYY-MM-DDTHH:MM:SS+07:00")
    if b.get("youtube") and len(b.get("youtube_ngay", "")) <= 10: cb.append("youtube_ngay chua co gio (nen co, vd 2026-12-07T11:04:36+07:00)")
    toan = " ".join(str(v) for k, v in b.items() if not k.startswith("_")) + " " + b["_than"]
    for c in CAM:
        if c in toan.lower(): loi.append(f"co chu cam '{c}' (ND 147)")
    if len(b["tieu_de"]) > 60: loi.append(f"tieu de {len(b['tieu_de'])} ky tu (> 60)")
    if not 120 <= len(b["mo_ta"]) <= 155: loi.append(f"mo_ta {len(b['mo_ta'])} ky tu (can 120–155)")
    n_sapo = len(b["sapo"].split())
    if n_sapo > 50: loi.append(f"sapo {n_sapo} chu (> 50)")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", b["duong_dan"]): loi.append("duong_dan chi chu thuong khong dau, so, gach ngang")
    elif len(b["duong_dan"].split("-")) > 6: loi.append("duong_dan > 6 tu")
    tk = khong_dau(b["tu_khoa"])
    o_dau = {"tieu_de": b["tieu_de"], "sapo": b["sapo"], "mo_ta": b["mo_ta"], "anh_alt": b["anh_alt"]}
    for k, v in o_dau.items():
        if tk not in khong_dau(v): loi.append(f"tu khoa '{b['tu_khoa']}' khong co trong {k}")
    if not set(b["duong_dan"].split("-")) <= set(tk.split()): loi.append("duong_dan phai lay chu tu tu khoa (khong dau)")
    than, nguon = tach_nguon(b["_than"])
    _, h2 = md(than)
    if not any(tk in khong_dau(h) for h in h2): loi.append("tu khoa khong co trong tieu de muc (## ...) nao")
    if len(h2) < 3: cb.append(f"chi {len(h2)} muc ## (quy cach 3–6)")
    if not any("liên quan gì tới bạn" in h.lower() for h in h2): loi.append("thieu muc '## Liên quan gì tới bạn'")
    if not re.search(r"\]\(https?://", nguon): loi.append("thieu muc '## Nguồn' co link (cuoi bai)")
    n = dem_chu(than) + n_sapo
    tu, den = (400, 800) if b["chuyen_muc"] == "meo-cong-nghe" else (600, 1200)
    if b["loai"] == "clip": tu = 300
    if not tu <= n <= den: cb.append(f"{n} chu (quy cach {tu}–{den})")
    return loi, cb

# ---------- anh bia ----------
def tim_chrome():
    for p in [CH.gt("CHROME") if CH else "", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""]:
        if p and os.path.isfile(p): return p
    return ""

def du_lieu(p, mime):
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()

LOGO_SVG = ('<svg viewBox="194 234 694 612" width="72" height="64"><g fill="#fff"><path transform="matrix(0.6 0 0 -0.6 269 750)" d="M35 12V688Q35 693 38.5 696.5Q42 700 47 700H189Q194 700 197.5 696.5Q201 693 201 688V12Q201 7 197.5 3.5Q194 0 189 0H47Q42 0 38.5 3.5Q35 7 35 12Z"/>'
            '<path transform="matrix(0.6 0 0 -0.6 400 750)" d="M458 481Q458 418 434.5 370.5Q411 323 368.0 297.0Q325 271 269 271H204Q199 271 199 266V12Q199 7 195.5 3.5Q192 0 187 0H45Q40 0 36.5 3.5Q33 7 33 12V688Q33 693 36.5 696.5Q40 700 45 700H261Q319 700 363.5 672.5Q408 645 433.0 595.0Q458 545 458 481ZM292 477Q292 516 275.5 537.0Q259 558 232 558H204Q199 558 199 553V404Q199 399 204 399H232Q259 399 275.5 419.5Q292 440 292 477Z"/></g>'
            '<rect x="696" y="654" width="96" height="96" fill="#E5252A"/></svg>')

def ve_bia(b, dich):
    """Anh bia 1200x675 webp: nen xanh In-Phong + ten chuyen muc + tieu de (+ dai Ti Tin cho muc vi-sao). Chi dung font/logo cua web."""
    from PIL import Image
    chrome = tim_chrome()
    if not chrome: raise SystemExit("LOI – khong thay Google Chrome de ve anh bia (dat khoa CHROME trong cau-hinh.txt hoac de anh tay vao bai/anh/)")
    f = lambda t: du_lieu(os.path.join(KHO, "font", t), "font/woff2")
    cm = CHUYEN_MUC[b["chuyen_muc"]]
    co_tt = b["chuyen_muc"] == "vi-sao" or b.get("ti_tin")
    tt = f'<img class="tt" src="{du_lieu(os.path.join(KHO, "anh", "ti-tin.webp"), "image/webp")}">' if co_tt else ""
    trang = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:B;font-weight:800;src:url({f('be-vietnam-pro-vietnamese-800-normal.woff2')});unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}}
@font-face{{font-family:B;font-weight:800;src:url({f('be-vietnam-pro-latin-800-normal.woff2')});unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}}
@font-face{{font-family:B;font-weight:500;src:url({f('be-vietnam-pro-vietnamese-500-normal.woff2')});unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}}
@font-face{{font-family:B;font-weight:500;src:url({f('be-vietnam-pro-latin-500-normal.woff2')});unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}}
html,body{{margin:0;width:1200px;height:675px;overflow:hidden}}
body{{background:linear-gradient(150deg,#1E6BFF,#0a3fb0);color:#fff;font-family:B,sans-serif;position:relative}}
.cm{{position:absolute;left:80px;top:72px;font-weight:500;font-size:26px;letter-spacing:.06em;text-transform:uppercase;opacity:.92}}
h1{{position:absolute;left:80px;right:150px;top:{130 if co_tt else 150}px;margin:0;font-weight:800;font-size:{(60 if len(b['tieu_de']) <= 44 else 52) if co_tt else (76 if len(b['tieu_de']) <= 44 else 66)}px;line-height:1.25;letter-spacing:-.02em;text-wrap:balance}}
.logo{{position:absolute;right:80px;top:66px}}
.web{{position:absolute;left:80px;bottom:{290 if co_tt else 64}px;font-weight:500;font-size:22px;opacity:.85}}
.tt{{position:absolute;left:0;right:0;bottom:0;width:1200px;height:263px;object-fit:cover;background:#e9e2cf}}
</style></head><body><div class="cm">{cm['bieu']} {e(cm['ten'])}</div><div class="logo">{LOGO_SVG}</div>
<h1>{e(b['tieu_de'])}</h1><div class="web">inphong.com</div>{tt}</body></html>"""
    with tempfile.TemporaryDirectory() as tmp:
        hp, pp = os.path.join(tmp, "bia.html"), os.path.join(tmp, "bia.png")
        open(hp, "w", encoding="utf-8").write(trang)
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1200,675", f"--user-data-dir={os.path.join(tmp, 'ud')}", "--virtual-time-budget=3000",
                        f"--screenshot={pp}", "file:///" + hp.replace(os.sep, "/").lstrip("/")], capture_output=True, timeout=90)
        if not os.path.isfile(pp): raise SystemExit("LOI – Chrome khong ve duoc anh bia")
        im = Image.open(pp).convert("RGB").crop((0, 0, 1200, 675))
        luu_webp(im, dich)

def luu_webp(im, dich):
    from PIL import Image
    if im.size != (1200, 675):
        r = max(1200 / im.width, 675 / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        x, y = (im.width - 1200) // 2, (im.height - 675) // 2
        im = im.crop((x, y, x + 1200, y + 675))
    for q in (84, 76, 68, 60):
        im.save(dich, "WEBP", quality=q, method=6)
        if os.path.getsize(dich) <= 200_000: return
    raise SystemExit(f"LOI – anh {dich} van > 200 KB")

# ---------- khung trang ----------
FONT_CSS = "".join(
    f'@font-face{{font-family:"Be Vietnam Pro";font-style:normal;font-weight:{w};font-display:swap;src:url(/font/be-vietnam-pro-{bo}-{s}-normal.woff2) format("woff2");unicode-range:{u}}}\n'
    for w, s in (("400 600", "500"), ("700 900", "800"))
    for bo, u in (("vietnamese", "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB"),
                  ("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD")))

CSS = FONT_CSS + """/* bai.css – lam-bai-web.py tu sinh, khong sua tay. Mau + font giong trang chu inphong.com */
:root{--xanh:#1E6BFF;--xanh-dam:#0a3fb0;--do:#E5252A;--nen:#f3f4f7;--o:#fff;--chu:#12141a;--chu2:#545b69;--ke:#e2e5ec;color-scheme:light}
html[data-toi]{--xanh:#5b93ff;--nen:#0a0b0e;--o:#14161b;--chu:#eef0f5;--chu2:#a9b0bc;--ke:#262a33;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--nen);color:var(--chu);font:17.5px/1.75 "Be Vietnam Pro",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--xanh)}
.khung{max-width:760px;margin:0 auto;padding:0 22px}
.dau{background:var(--o);border-bottom:1px solid var(--ke)}
.dau .khung{display:flex;align-items:center;justify-content:space-between;gap:16px;max-width:1100px;padding:12px 22px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--xanh);font-weight:800;font-size:20px}
.logo svg{width:40px;height:40px;border-radius:9px;background:var(--xanh);padding:6px}
.logo span{white-space:nowrap}.logo .chu-logo{display:block;height:28px;width:auto}.nav-nho{display:none}
.dau nav{display:flex;gap:18px;font-size:15px;font-weight:600}.dau nav a{color:var(--chu);text-decoration:none}.dau nav a:hover{color:var(--xanh)}
.vet{font-size:14px;color:var(--chu2);margin:26px 0 0}.vet a{color:var(--chu2)}.vet a:hover{color:var(--xanh)}
h1{font-size:clamp(30px,5vw,44px);line-height:1.25;letter-spacing:-.025em;font-weight:800;margin:12px 0 14px}
h2{font-size:24px;line-height:1.25;letter-spacing:-.015em;margin:40px 0 10px;font-weight:800}
h3{font-size:19px;line-height:1.3;margin:28px 0 8px}
.dong-tg{font-size:14.5px;color:var(--chu2);margin:0 0 20px}.dong-tg a{color:var(--chu2)}
.sapo{font-size:19.5px;line-height:1.65;font-weight:600;margin:0 0 22px}
.sapo,.noi p,.noi li,.noi td,.ti-tin p,code{overflow-wrap:anywhere}
td code{overflow-wrap:normal;white-space:nowrap}
.anh-trong{margin:0 0 18px}.anh-trong img{max-width:100%;height:auto;border-radius:12px;border:1px solid var(--ke);display:block;margin:0 auto}
.anh-trong figcaption{font-size:13.5px;color:var(--chu2);margin-top:6px;text-align:center}
.bia{margin:0 0 24px}.bia img{width:100%;height:auto;border-radius:16px;display:block;background:var(--ke)}
.bia figcaption{font-size:13px;color:var(--chu2);margin-top:6px}
.ti-tin{display:flex;gap:14px;align-items:flex-start;background:var(--o);border:1px solid var(--ke);border-left:4px solid var(--do);border-radius:14px;padding:14px 16px;margin:0 0 24px}
.ti-tin b{display:block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--do)}
.ti-tin p{margin:2px 0 0;font-size:18px;font-weight:600;line-height:1.5}
.clip{margin:0 0 26px}
.clip-yt{position:relative;max-width:340px;aspect-ratio:9/16;border-radius:16px;overflow:hidden;background:#000;margin:0 auto}
.clip-yt button,.clip-yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0;padding:0;cursor:pointer;background:#000}
.clip-yt img{width:100%;height:100%;object-fit:cover;opacity:.92}
.clip-yt .phat{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:var(--do);box-shadow:0 6px 24px rgb(0 0 0/.35)}
.clip-yt .phat::after{content:"";position:absolute;left:30px;top:22px;border:16px solid transparent;border-left:24px solid #fff;border-right:0}
.nut3{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:12px 0 0}
.nut3 a{font-size:14px;font-weight:700;text-decoration:none;border:1px solid var(--ke);background:var(--o);color:var(--chu);border-radius:999px;padding:7px 16px}
.nut3 a:hover{border-color:var(--xanh);color:var(--xanh)}
.noi p,.noi li{margin:0 0 14px}.noi ul,.noi ol{padding-left:22px;margin:0 0 14px}.noi li{margin:0 0 8px}
.noi blockquote{margin:0 0 16px;padding:10px 16px;border-left:4px solid var(--xanh);background:var(--o);border-radius:0 12px 12px 0}
.bang{overflow-x:auto;margin:0 0 18px}.bang table{border-collapse:collapse;width:100%;font-size:15.5px;background:var(--o)}
.bang th,.bang td{border:1px solid var(--ke);padding:8px 12px;text-align:left;vertical-align:top}.bang th{background:var(--nen)}
code{font-size:.9em;background:var(--o);border:1px solid var(--ke);border-radius:6px;padding:1px 6px;word-break:break-all}
.nguon{background:var(--o);border:1px solid var(--ke);border-radius:16px;padding:6px 20px 4px;margin:36px 0 0;font-size:15px}
.nguon h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:var(--xanh);margin:14px 0 8px}
.doc-them{margin:30px 0 0}.doc-them h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:var(--xanh);margin:0 0 12px}
.luoi-bai{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin:0;padding:0;list-style:none}
.the-bai{display:flex;flex-direction:column;background:var(--o);border:1px solid var(--ke);border-radius:16px;overflow:hidden;text-decoration:none;color:var(--chu);height:100%;transition:transform .25s,border-color .25s}
.the-bai:hover{transform:translateY(-3px);border-color:var(--xanh)}
.the-bai img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block;background:var(--ke)}
.the-bai span{display:block;padding:12px 14px 14px}.the-bai small{display:block;font-size:12.5px;color:var(--chu2)}
.the-bai b{display:block;font-size:16.5px;line-height:1.35;margin-top:4px}
.cuoi{margin:30px 0 0;padding:18px 20px;border-radius:16px;background:var(--o);border:1px solid var(--ke);font-size:15px;color:var(--chu2)}
.cuoi p{margin:0 0 6px}.cuoi .moi{margin:10px 0 0;font-weight:700;color:var(--chu)}
.mo-cm{font-size:18px;color:var(--chu2);margin:0 0 26px}
.chan{border-top:1px solid var(--ke);margin-top:56px;padding:22px 0 40px;font-size:13.5px;color:var(--chu2)}.chan .khung{max-width:1100px}
.chan a{color:var(--xanh)}
@media (max-width:600px){body{font-size:17px}.sapo{font-size:18px}h2{font-size:21px}.dau nav{gap:12px;font-size:14px}.nav-cm{display:none}.nav-nho{display:inline}}
@media (min-width:601px) and (max-width:900px){.dau nav{gap:12px;font-size:13.5px}}
"""

NAV = "".join('<a class="nav-cm" href="/%s/">%s</a>' % (k, e(v["ten"])) for k, v in CHUYEN_MUC.items()) + '<a class="nav-nho" href="/#bai-viet">Chuyên mục</a>'

def dau_trang(tieu, mo_ta, url, anh, loai_og="article", them="", cho_index=True):
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tieu)}</title>
<meta name="description" content="{e(mo_ta)}">
<meta name="robots" content="{'max-image-preview:large' if cho_index else 'noindex'}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(tieu)}">
<meta property="og:description" content="{e(mo_ta)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{loai_og}">
<meta property="og:image" content="{anh}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="{675 if '/anh/bai/' in anh else 630}">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="In-Phong">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1E6BFF">
<link rel="icon" href="/favicon.svg">
<link rel="preload" href="/font/be-vietnam-pro-vietnamese-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/bai.css">
<script>(function(){{var h=document.documentElement,l=null;try{{l=localStorage.getItem('nen')}}catch(e){{}}if(l==='toi'||(!l&&matchMedia('(prefers-color-scheme:dark)').matches))h.dataset.toi=''}})()</script>
{them}</head>
<body>
<header class="dau"><div class="khung"><a class="logo" href="/" aria-label="In-Phong – trang chủ">{LOGO_SVG.replace('width="72" height="64"', 'aria-hidden="true"')}<img class="chu-logo" src="/anh/logo-chu.svg" alt="" width="140" height="28"></a>
<nav aria-label="Chuyên mục">{NAV}</nav></div></header>
"""

CHAN = f"""<footer class="chan"><div class="khung">In-Phong là kênh nội dung cá nhân trên mạng xã hội, không phải cơ quan báo chí hay trang thông tin điện tử tổng hợp. · <a href="/tac-gia/phong/">Tác giả</a> · <a href="/mien-tru-trach-nhiem/">Miễn trừ trách nhiệm</a> · <a href="/chinh-sach-quyen-rieng-tu/">Quyền riêng tư</a> · <a href="/xoa-du-lieu/">Xóa dữ liệu</a> · © 2026 In-Phong</div></footer>
"""

JS_CLIP = """<script>document.querySelectorAll('.clip-yt button').forEach(function(b){b.addEventListener('click',function(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.parentNode.dataset.id+'?autoplay=1&rel=0';f.title=b.getAttribute('aria-label');f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;b.replaceWith(f)})})</script>
"""

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"

def vet_ld(cac):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": u} for i, (t, u) in enumerate(cac)]}

TO_CHUC = {"@type": "Organization", "@id": WEB + "/#org", "name": "In-Phong", "url": WEB + "/", "logo": {"@type": "ImageObject", "url": WEB + "/anh/logo-512.png", "width": 512, "height": 512}}

def the_bai(b):
    cm = CHUYEN_MUC[b["chuyen_muc"]]
    return (f'<li><a class="the-bai" href="{b["_duong"]}"><img src="{b["_anh"]}" alt="" width="1200" height="675" loading="lazy" decoding="async">'
            f'<span><small>{cm["bieu"]} {e(cm["ten"])} · {ngay_vn(b["ngay_dang"])}</small><b>{e(b["tieu_de"])}</b></span></a></li>')

def khoi_clip(b):
    ten = b.get("youtube_tieu_de") or b["tieu_de"]
    poster = b.get("anh_clip") or b["_anh"]
    nut = "".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in (
        ("YouTube", f"https://www.youtube.com/shorts/{b['youtube']}"), ("Facebook", b.get("facebook", "")), ("TikTok", b.get("tiktok", ""))) if u)
    return (f'<div class="clip"><div class="clip-yt" data-id="{e(b["youtube"])}"><button type="button" aria-label="Phát video: {e(ten)}">'
            f'<img src="{e(poster)}" alt="" loading="lazy" decoding="async"><span class="phat"></span></button></div>'
            f'<noscript><p><a href="https://www.youtube.com/shorts/{e(b["youtube"])}">Xem clip trên YouTube</a></p></noscript>'
            f'<div class="nut3">Xem trên: {nut}</div></div>\n')

def video_ld(b):
    return {"@type": "VideoObject", "name": b.get("youtube_tieu_de") or b["tieu_de"], "description": b.get("youtube_mo_ta") or b["mo_ta"],
            "thumbnailUrl": [WEB + b["_anh"]], "uploadDate": b.get("youtube_ngay") or b["ngay_dang"],
            "embedUrl": f"https://www.youtube.com/embed/{b['youtube']}", "url": f"https://www.youtube.com/shorts/{b['youtube']}",
            "creator": {"@type": "Person", "name": TAC_GIA["ten"], "url": TAC_GIA["url"]}, "publisher": {"@id": WEB + "/#org"}}

def trang_bai(b, cac):
    cm = CHUYEN_MUC[b["chuyen_muc"]]
    url = WEB + b["_duong"]
    capnhat = b.get("ngay_cap_nhat") or b["ngay_dang"]
    than, nguon = tach_nguon(b["_than"])
    than_html, _ = md(than)
    # doc them: tu chon (doc_them: duong-dan, ...) truoc; roi cung chuyen muc moi nhat; roi 1 bai khac chuyen muc
    chon = [x.strip().strip("/") for x in b.get("doc_them", "").split(",") if x.strip()]
    ds = [c for c in cac if c["duong_dan"] in [s.split("/")[-1] for s in chon] and c is not b]
    ds += [c for c in cac if c is not b and c not in ds and c["chuyen_muc"] == b["chuyen_muc"]][:max(0, 3 - len(ds))]
    khac = [c for c in cac if c is not b and c not in ds and c["chuyen_muc"] != b["chuyen_muc"]]
    ds += khac[:1 if len(ds) >= 2 else 3 - len(ds) + 1]
    vet = [("Trang chủ", WEB + "/"), (cm["ten"], f"{WEB}/{b['chuyen_muc']}/"), (b["tieu_de"], url)]
    g = [vet_ld(vet)]
    if b["loai"] == "bai":
        g.insert(0, {"@type": "Article", "headline": b["tieu_de"], "description": b["mo_ta"], "image": [WEB + b["_anh"]],
                     "datePublished": b["_luc_iso"], "dateModified": capnhat if capnhat != b["ngay_dang"] else b["_luc_iso"], "inLanguage": "vi", "mainEntityOfPage": url,
                     "articleSection": cm["ten"], "keywords": b["tu_khoa"],
                     "author": {"@type": "Person", "name": TAC_GIA["ten"], "url": TAC_GIA["url"]}, "publisher": TO_CHUC})
    if b.get("youtube"):
        g.insert(0 if b["loai"] == "clip" else 1, video_ld(b))
    o = [dau_trang(f'{b["tieu_de"]} | In-Phong', b["mo_ta"], url, WEB + b["_anh"], "article" if b["loai"] == "bai" else "video.other",
                   ld({"@context": "https://schema.org", "@graph": g}), b.get("an", "").lower() not in ("co", "có")),
         '<main class="khung">\n',
         f'<p class="vet"><a href="/">Trang chủ</a> › <a href="/{b["chuyen_muc"]}/">{cm["bieu"]} {e(cm["ten"])}</a></p>\n',
         f'<h1>{e(b["tieu_de"])}</h1>\n',
         f'<p class="dong-tg">Viết bởi <a href="/tac-gia/phong/" rel="author">{e(TAC_GIA["hien"])}</a> · Đăng {ngay_vn(b["ngay_dang"])}'
         + (f" · Cập nhật {ngay_vn(capnhat)}" if capnhat != b["ngay_dang"] else "") + "</p>\n"]
    if b["loai"] == "clip":
        o.append(khoi_clip(b))
    else:
        minh_hoa = b.get("anh_minh_hoa", "").lower() in ("co", "có") or b["chuyen_muc"] == "vi-sao" or b.get("ti_tin")
        o.append(f'<figure class="bia"><img src="{b["_anh"]}" alt="{e(b["anh_alt"])}" width="1200" height="675" fetchpriority="high" decoding="async">'
                 + ('<figcaption>Ảnh minh họa</figcaption>' if minh_hoa else "") + "</figure>\n")
    if b.get("ti_tin"):
        o.append(f'<aside class="ti-tin"><div><b>Tí Tin hỏi</b><p>{dong_chu(b["ti_tin"])}</p></div></aside>\n')
    o.append(f'<p class="sapo">{dong_chu(b["sapo"])}</p>\n')
    if b["loai"] == "bai" and b.get("youtube"):
        o.append(khoi_clip(b))
    o.append(f'<div class="noi">\n{than_html}\n</div>\n')
    if nguon:
        o.append(f'<section class="nguon noi"><h2>Nguồn</h2>\n{md(nguon)[0]}\n</section>\n')
    if ds:
        o.append('<section class="doc-them"><h2>Đọc thêm</h2><ul class="luoi-bai">' + "".join(the_bai(c) for c in ds) + "</ul></section>\n")
    o.append(f'<div class="cuoi"><p>{DONG_AI}</p><p>Đăng ngày {ngay_vn(b["ngay_dang"])} · Cập nhật ngày {ngay_vn(capnhat)}</p>'
             f'<p class="moi">Bàn thêm trên Facebook <a href="{FB_TRANG}" target="_blank" rel="noopener">Góc Nhìn In-Phong</a></p></div>\n</main>\n')
    o += [CHAN, JS_CLIP if b.get("youtube") else "", "</body>\n</html>\n"]
    return "".join(o)

def trang_cm(k, cac):
    cm = CHUYEN_MUC[k]
    ds = [c for c in cac if c["chuyen_muc"] == k]
    url = f"{WEB}/{k}/"
    tieu = f'{cm["ten"]} | In-Phong'
    g = [{"@type": "CollectionPage", "name": cm["ten"], "url": url, "description": cm["mo"], "inLanguage": "vi", "isPartOf": {"@id": WEB + "/#web"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": WEB + c["_duong"]} for i, c in enumerate(ds)]}},
         vet_ld([("Trang chủ", WEB + "/"), (cm["ten"], url)])]
    them = ld({"@context": "https://schema.org", "@graph": g})
    than = ('<ul class="luoi-bai">' + "".join(the_bai(c) for c in ds) + "</ul>") if ds else "<p>Bài đầu tiên của chuyên mục này sắp lên.</p>"
    khac = " · ".join(f'<a href="/{x}/">{v["bieu"]} {e(v["ten"])}</a>' for x, v in CHUYEN_MUC.items() if x != k)
    return (dau_trang(tieu, f'{cm["ten"]}: {cm["mo"]} Bài viết của In-Phong, có nguồn rõ ràng.', url, WEB + "/anh/og.jpg", "website", them, ds)
            + f'<main class="khung">\n<p class="vet"><a href="/">Trang chủ</a></p>\n<h1>{cm["bieu"]} {e(cm["ten"])}</h1>\n<p class="mo-cm">{e(cm["mo"])}</p>\n{than}\n'
            + f'<p class="vet" style="margin-top:34px">Chuyên mục khác: {khac}</p>\n</main>\n' + CHAN + "</body>\n</html>\n")

def trang_tac_gia(cac):
    url = TAC_GIA["url"]
    g = [{"@type": "ProfilePage", "url": url, "inLanguage": "vi", "mainEntity": {"@type": "Person", "@id": url + "#nguoi", "name": TAC_GIA["ten"], "url": url,
          "worksFor": {"@id": WEB + "/#org"}, "sameAs": ["https://www.youtube.com/@inphongvn", FB_TRANG, "https://www.tiktok.com/@phongmuagiare"]}},
         vet_ld([("Trang chủ", WEB + "/"), (TAC_GIA["hien"], url)])]
    ds = sorted(cac, key=lambda c: c["ngay_dang"], reverse=True)
    return (dau_trang(f'{TAC_GIA["hien"]} | In-Phong', "Phong làm kênh video ngắn In-Phong và viết các bài trên inphong.com. Cách Phong chọn đề, kiểm nguồn và sửa khi sai.",
                      url, WEB + "/anh/og.jpg", "profile", ld({"@context": "https://schema.org", "@graph": g}))
            + f"""<main class="khung noi">
<p class="vet"><a href="/">Trang chủ</a></p>
<h1>{e(TAC_GIA["hien"])}</h1>
<p class="sapo">Phong làm kênh video ngắn cá nhân In-Phong trên TikTok, Facebook (Góc Nhìn In-Phong) và YouTube, và viết các bài trên trang này.</p>
<h2>Phong viết bài thế nào</h2>
<ul>
<li>Chọn câu hỏi người Việt hay tìm: vì sao, cách làm, thủ tục, công nghệ mới.</li>
<li>Mọi con số, mốc thời gian và quy định đều lấy từ nguồn gốc (văn bản pháp luật, trang chính thức của cơ quan, nhà sản xuất, tổ chức khoa học) và ghi link ở cuối bài.</li>
<li>Bài có AI hỗ trợ soạn; Phong kiểm lại từng ý và chịu trách nhiệm nội dung.</li>
<li>Thấy sai: gửi thư tới <a href="mailto:contact@inphong.com">contact@inphong.com</a>. Cách xử lý sai sót ghi ở trang <a href="/mien-tru-trach-nhiem/">Miễn trừ trách nhiệm</a>.</li>
</ul>
<h2>Bài đã viết</h2>
{('<ul class="luoi-bai">' + "".join(the_bai(c) for c in ds) + "</ul>") if ds else "<p>Bài đầu tiên sắp lên.</p>"}
</main>
""" + CHAN + "</body>\n</html>\n")

def khoi_trang_chu(cac):
    o = []
    for k, v in CHUYEN_MUC.items():
        ds = [c for c in cac if c["chuyen_muc"] == k][:2]
        li = "".join(f'<li><a href="{c["_duong"]}">{e(c["tieu_de"])}</a></li>' for c in ds) or "<li>Bài đầu tiên sắp lên</li>"
        o.append(f'<div class="o o-cm"><a class="o-cm-dau" href="/{k}/"><span class="bieu" aria-hidden="true">{v["bieu"]}</span><b>{e(v["ten"])}</b>'
                 f'<p>{e(v["mo"])}</p></a><ul>{li}</ul><a class="mui" href="/{k}/">Xem chuyên mục →</a></div>')
    return (f'{BAT}\n<div class="loc-dau"><h2 id="bai-viet">Bài viết</h2></div>\n<div class="luoi-cm">' + "".join(o) + f"</div>\n{KET}")

# ---------- chay ----------
def main():
    if not A.may_chu and not os.path.isdir(os.path.join(KHO, ".git")): raise SystemExit(f"LOI – khong thay kho web '{KHO}'")
    tep = sorted(glob.glob(os.path.join(A.nguon, "*.md")))
    cac, loi_tong = [], []
    for p in tep:
        b, l = doc_bai(p)
        if not b: loi_tong.append(l); continue
        if b.get("dang", "co").lower() in ("khong", "không"): print(f"(bo qua – dang: khong) {b['_file']}"); continue
        lg = gan_gio(b)
        loi, cb = kiem(b)
        if lg: loi.append(lg)
        for x in cb: print(f"CANH BAO {b['_file']}: {x}")
        loi_tong += [f"{b['_file']}: {x}" for x in loi]
        b["_duong"] = f"/{b.get('chuyen_muc')}/{b.get('duong_dan')}/"
        cac.append(b)
    tk = {}
    for b in cac:
        k = khong_dau(b.get("tu_khoa", ""))
        if k in tk: loi_tong.append(f"{b['_file']}: trung tu khoa chinh voi {tk[k]}")
        tk[k] = b["_file"]
        dd = [c for c in cac if c is not b and c["_duong"] == b["_duong"]]
        if dd: loi_tong.append(f"{b['_file']}: trung duong dan voi {dd[0]['_file']}")
    if loi_tong:
        for x in sorted(set(loi_tong)): print("LOI " + x)
        raise SystemExit(f"DUNG – {len(set(loi_tong))} loi, KHONG ghi gi. Sua file bai roi chay lai.")
    bay = doc_gio(A.gio) if A.gio else dt.datetime.now(dt.timezone.utc)
    if not bay: raise SystemExit("LOI – --gio phai dang 2026-12-09T07:00+07:00")
    if A.rai and not A.may_chu: rai_gio(cac, bay)
    cac.sort(key=lambda c: (c["_luc"], c["_file"]), reverse=True)
    for b in cac:
        b["_anh"] = f"/anh/bai/{b['duong_dan']}.webp"
    chu = {}   # 2 bai khong duoc dung chung 1 file anh (vd duong dan "a-b" + anh trong bai "c" = anh bia cua bai "a-b-c")
    for b in cac:
        for w in anh_cua(b):
            if w in chu and chu[w] is not b: loi_tong.append(f"{b['_file']}: anh {w} trung voi anh cua {chu[w]['_file']} – doi ten anh trong bai")
            chu[w] = b
    if loi_tong:
        for x in sorted(set(loi_tong)): print("LOI " + x)
        raise SystemExit(f"DUNG – {len(set(loi_tong))} loi, KHONG ghi gi. Sua file bai roi chay lai.")
    if not A.may_chu:
        for b in cac:  # kiem anh trong bai (thieu file, chen giua chu) TRUOC khi ghi bat cu gi
            t = b["_than"]; anh_trong_bai(b, False); b["_than"] = t
    tat_ca, cac = cac, [b for b in cac if b["_luc"] <= bay]   # HEN GIO: chi bai toi gio moi len web
    cho = [b for b in tat_ca if b not in cac]
    for b in cho:
        if not A.may_chu and os.path.isfile(os.path.join(KHO, b["_duong"].strip("/"), "index.html")):
            print(f"CANH BAO {b['_file']}: chua toi gio ({b['_luc']:%d/%m %H:%M}) nhung trang da co tren web – script KHONG xoa, bao 🌐 Web")
    if A.kho:
        print(f"CHAY KHO – {len(tat_ca)} bai hop le ({len(cac)} da toi gio, {len(cho)} cho gio), khong ghi."); return
    os.makedirs(os.path.join(KHO, "anh", "bai"), exist_ok=True)
    if A.may_chu:  # GitHub: --ra = THU MUC PHAT (ban sao kho, khong .git, khong _hen) – anh da lam san trong anh/bai/
        for b in cac: anh_may_chu(b)
        dang_dung = {w for b in cac for w in anh_cua(b)}   # anh bai DA toi gio dang dung -> khong bao gio xoa
        for b in cho:  # bai chua toi gio: xoa khoi ban phat DUNG trang + anh cua chinh bai do (khong glob – ✅ 08/12)
            d = os.path.join(KHO, b["_duong"].strip("/"))
            if os.path.isdir(d) and not any(c["_duong"] == b["_duong"] for c in cac): shutil.rmtree(d)
            for w in anh_cua(b):
                f = os.path.join(KHO, w.lstrip("/"))
                if w not in dang_dung and os.path.isfile(f): os.remove(f)
        if os.path.isdir(os.path.join(KHO, "_hen")): raise SystemExit("LOI – thu muc phat con _hen/ (ban nhap khong duoc phat)")
    for b in ([] if A.may_chu else tat_ca):  # anh bia + anh trong bai lam cho CA bai cho gio (de may chu khong can ve)
        dich = os.path.join(KHO, b["_anh"].lstrip("/"))
        tay = [x for x in glob.glob(os.path.join(A.nguon, "anh", b["duong_dan"] + ".*")) if x.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
        if tay:
            from PIL import Image
            luu_webp(Image.open(tay[0]).convert("RGB"), dich)
        elif A.ve_lai_anh or not os.path.isfile(dich):
            ve_bia(b, dich)
    if not A.may_chu:
        for b in tat_ca: anh_trong_bai(b, True)
    an = [b for b in cac if b.get("an", "").lower() in ("co", "có")]   # "an: co" = trang an (bai thu): co trang, noindex, khong vao danh sach nao
    cac = [b for b in cac if b not in an]
    viet = {"bai.css": CSS, "tac-gia/phong/index.html": trang_tac_gia(cac)}
    for k in CHUYEN_MUC: viet[f"{k}/index.html"] = trang_cm(k, cac)
    for b in cac + an: viet[b["_duong"].strip("/") + "/index.html"] = trang_bai(b, cac)
    # trang chu: chi giua 2 moc BAI-VIET
    ip = os.path.join(KHO, "index.html")
    s = open(ip, encoding="utf-8").read()
    if BAT not in s or KET not in s: raise SystemExit("LOI – index.html chua co 2 moc BAI-VIET (Mac them 1 lan)")
    s = s[:s.index(BAT)] + khoi_trang_chu(cac) + s[s.index(KET) + len(KET):]
    viet["index.html"] = s
    # sitemap: giu dong ngoai phan bai, thay phan bai
    sp = os.path.join(KHO, "sitemap.xml")
    cu = re.findall(r"<url><loc>(.*?)</loc><lastmod>(.*?)</lastmod></url>", open(sp, encoding="utf-8").read())
    tien = tuple(f"{WEB}/{k}/" for k in list(CHUYEN_MUC) + ["tac-gia"])
    moi_nhat = max([b.get("ngay_cap_nhat") or b["ngay_dang"] for b in cac] or [""])
    dong = [(u, max(m, moi_nhat) if u == WEB + "/" else m) for u, m in cu if not u.startswith(tien)]
    dong += [(f"{WEB}/{k}/", max([b.get("ngay_cap_nhat") or b["ngay_dang"] for b in cac if b["chuyen_muc"] == k] or [moi_nhat])) for k in CHUYEN_MUC if any(b["chuyen_muc"] == k for b in cac)]
    dong += [(WEB + b["_duong"], b.get("ngay_cap_nhat") or b["ngay_dang"]) for b in cac]
    if cac: dong.append((TAC_GIA["url"], moi_nhat))
    viet["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                           + "".join(f"<url><loc>{u}</loc><lastmod>{m}</lastmod></url>\n" for u, m in dong) + "</urlset>\n")
    for rel, nd in viet.items():
        p = os.path.join(KHO, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(nd)
    dem = {k: sum(1 for b in cac if b["chuyen_muc"] == k) for k in CHUYEN_MUC}
    ket = "BAI WEB: %d bai (%s)" % (len(cac), ", ".join(f"{k}={v}" for k, v in dem.items()))
    if cho: ket += f" + {len(cho)} bai cho gio (som nhat {min(b['_luc'] for b in cho):%d/%m %H:%M})"
    if A.may_chu: print(ket); return
    chep_hen(tep)
    # so bai (Drive): them/sua theo duong dan, giu kiem_dat
    cac = tat_ca
    COT = ["ngay", "dang_luc", "chuyen_muc", "tieu_de", "tu_khoa", "duong_dan", "kiem_dat"]
    so = list(csv.DictReader(open(A.so, encoding="utf-8-sig"))) if os.path.isfile(A.so) else []
    cu_so = {r["duong_dan"]: r for r in so}
    for b in cac:
        r = cu_so.get(b["_duong"]) or {}
        cu_so[b["_duong"]] = dict(ngay=b["ngay_dang"], dang_luc=b.get("dang_luc", ""), chuyen_muc=b["chuyen_muc"], tieu_de=b["tieu_de"], tu_khoa=b["tu_khoa"], duong_dan=b["_duong"], kiem_dat=r.get("kiem_dat", ""))
    os.makedirs(os.path.dirname(A.so), exist_ok=True)
    with open(A.so, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, COT); w.writeheader()
        for r in sorted(cu_so.values(), key=lambda r: (r["ngay"], r["duong_dan"])): w.writerow({k: r.get(k, "") for k in COT})
    print(ket)

def chep_hen(tep):
    """chep bai nguon (.md) + script nay vao kho web _hen/ cho GitHub Actions dua bai toi gio len. Bai bo khoi nguon thi bo khoi _hen."""
    d = os.path.join(KHO, "_hen", "bai")
    os.makedirs(d, exist_ok=True)
    co = {os.path.basename(p) for p in tep}
    for p in tep:
        nd = open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
        dich = os.path.join(d, os.path.basename(p))
        if not os.path.isfile(dich) or open(dich, encoding="utf-8").read() != nd:
            with open(dich, "w", encoding="utf-8", newline="\n") as f: f.write(nd)
    for p in glob.glob(os.path.join(d, "*.md")):
        if os.path.basename(p) not in co: os.remove(p)
    nd = open(os.path.abspath(__file__), encoding="utf-8").read().replace("\r\n", "\n")
    with open(os.path.join(KHO, "_hen", "lam-bai-web.py"), "w", encoding="utf-8", newline="\n") as f: f.write(nd)

def anh_cua(b):
    """moi file anh (duong dan web) cua 1 bai: anh bia + anh trong bai tinh tu dong ![..](ten) – cung cach dat ten voi anh_trong_bai"""
    o = [f"/anh/bai/{b['duong_dan']}.webp"]
    for ten in re.findall(r"!\[.*?\]\((\S+?)\)", b["_than"]):
        if ten.startswith("http"): continue
        o.append(ten if ten.startswith("/") else f"/anh/bai/{b['duong_dan']}-{re.sub(r'[^a-z0-9-]', '-', os.path.splitext(ten)[0].lower())}.webp")
    return o

def anh_may_chu(b):
    """may chu GitHub: doi duong dan anh trong bai sang /anh/bai/... (anh da co san), lay co anh tu file webp"""
    def doi(m):
        alt, ten = m.group(1), m.group(2)
        if ten.startswith("http"): return m.group(0)
        goc = re.sub(r"[^a-z0-9-]", "-", os.path.splitext(ten)[0].lower())
        web = ten if ten.startswith("/") else f"/anh/bai/{b['duong_dan']}-{goc}.webp"
        f = os.path.join(KHO, web.lstrip("/"))
        if not os.path.isfile(f): raise SystemExit(f"LOI {b['_file']}: may chu khong thay anh {web} (may Windows/Mac chua day anh)")
        from PIL import Image
        with Image.open(f) as im: ANH_TRONG[web] = im.size
        return f"![{alt}]({web})"
    b["_than"] = re.sub(r"!\[(.*?)\]\((\S+?)\)", doi, b["_than"])
    if not os.path.isfile(os.path.join(KHO, b["_anh"].lstrip("/"))): print(f"CANH BAO {b['_file']}: may chu khong thay anh bia {b['_anh']}")

main()
