# NHIP WEB – luoi an toan cho hen gio bai inphong.com (anh chot 08/12/2026 qua 📘: "A + B2").
# Day 1 commit nho (chi file _hen/nhip.txt) vao main -> su kien push -> workflow "Phat trang inphong.com" dung lai trang
# -> bai toi gio thi len web, du lich 15 phut cua GitHub co chay hay khong. _hen/ bi loai khoi _site -> nhip.txt khong len web.
# Lich: Windows 07:01 · 12:01 · 19:01 (ngay sau 3 khung gio bai 07:00/12:00/19:00). Mac chi chay thu khi can.
# Dung:  python nhip-web.py                 -> pull --rebase + ghi gio + commit + push (dong cuoi: "NHIP WEB: DA DAY|LOI ...")
#        python nhip-web.py --kho           -> chi kiem kho (nhanh, file do), KHONG ghi/commit/push
#        ma ra: 0 DA DAY · 2 LOI · 3 BO QUA (kho co file do – xem ai dang sua kho web)
#        --kho-web <duong dan>              -> kho inphongnews (mac dinh: thu muc cha cua _hen/)
# KHONG --force, KHONG dung .github/workflows, KHONG dung file nao khac ngoai _hen/nhip.txt.
# Nhat ky: <kho>/.git/nhip-web.log (khong vao git).
import argparse, datetime as dt, os, platform, subprocess, sys

VN = dt.timezone(dt.timedelta(hours=7))
def khoa_vpn(cho=10):  # 14/12/2026 anh dặn: MỌI lượt tải lên trên Windows phải kiểm VPN, bật thì tắt rồi mới tải (GOI WIN/KHOA VPN/kiem_vpn.py)
    import os as _o, subprocess as _s, sys as _y
    if _o.name != "nt": return True  # Mac không chạy lịch tải lên
    k = r"G:\My Drive\00 HE THONG TU DONG\GOI WIN\KHOA VPN\kiem_vpn.py"
    if not _o.path.exists(k): print("KHOA VPN: thieu " + k + " -> KHONG tai len"); return False
    return _s.run([_y.executable, "-X", "utf8", k, "--cho", str(cho)]).returncode == 0

ap = argparse.ArgumentParser()
ap.add_argument("--kho", action="store_true")
ap.add_argument("--kho-web", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = ap.parse_args()
KHO = os.path.abspath(A.kho_web)
TEP = os.path.join("_hen", "nhip.txt")
LOG = os.path.join(KHO, ".git", "nhip-web.log")
MAY = {"Windows": "Windows", "Darwin": "Mac"}.get(platform.system(), platform.system())   # khong ghi ten may that len kho cong khai (✅ 08/12)

def ghi_log(dong):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{dt.datetime.now(VN):%Y-%m-%d %H:%M:%S} {dong}\n")
    except OSError:
        pass

def ket(trang_thai, ma=0):
    ghi_log(trang_thai)
    print(f"NHIP WEB: {trang_thai}")
    sys.exit(ma)

def git(*lenh):
    return subprocess.run(["git", "-C", KHO, *lenh], capture_output=True, text=True, encoding="utf-8", errors="replace")

def loi_cuoi(r):
    return ((r.stderr or r.stdout).strip().splitlines() or ["?"])[-1]

if not os.path.isdir(os.path.join(KHO, ".git")):
    print(f"NHIP WEB: LOI – khong thay kho git o '{KHO}'"); sys.exit(2)
nhanh = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
if nhanh != "main":
    ket(f"LOI – kho dang o nhanh '{nhanh}', khong phai main – KHONG day", 2)
# Kho co file DA THEO DOI bi sua (ngoai nhip.txt; file rac chua theo doi nhu __pycache__ khong tinh – ✅ 08/12) -> BO QUA luot nay, khong pull (✅ 08/12: autostash trung file vua doi tren GitHub
# -> kho ket xung dot UU, cac luot sau deu loi). Luot sau (5 tieng nua) hoac push khac se phat lai trang.
do = [d for d in git("status", "--porcelain", "--untracked-files=no").stdout.splitlines() if d.strip() and not d[3:].strip().strip('"').endswith("_hen/nhip.txt")]
if do:
    ket(f"BO QUA – kho web co {len(do)} file do (vd {do[0][3:].strip()}), khong pull/day de khoi ket kho", 3)
if A.kho:
    ket("CHAY KHO – kho main sach, se pull + ghi nhip.txt + day; lan nay khong ghi/day")

bay = dt.datetime.now(VN)
da_commit = False   # commit nhip cua luot nay da tao chua (KHONG doan theo ten commit – origin co the co nhip cu)
for lan in (1, 2):   # loi thi thu lai 1 lan
    r = git("pull", "--rebase", "-q", "origin", "main")
    if r.returncode != 0 or git("diff", "--name-only", "--diff-filter=U").stdout.strip():
        git("rebase", "--abort")
        if lan == 2: ket(f"LOI pull: {loi_cuoi(r)} – KHONG day", 2)
        ghi_log(f"pull loi lan 1: {loi_cuoi(r)} – thu lai"); continue
    if not da_commit:
        with open(os.path.join(KHO, TEP), "w", encoding="utf-8", newline="\n") as f:
            f.write(f"{bay:%Y-%m-%d %H:%M:%S} +07:00 {MAY}\n")
        git("add", "--", TEP)
        r = git("-c", f"user.name=In-Phong ({MAY})", "-c", "user.email=jamesphongho@users.noreply.github.com",
                "commit", "-q", "-m", f"Nhip web {bay:%d/%m %H:%M} ({MAY}) – phat lai trang cho bai toi gio", "--", TEP)
        if r.returncode != 0 and "nothing" not in (r.stdout + r.stderr):
            ket(f"LOI commit: {loi_cuoi(r)}", 2)
        da_commit = r.returncode == 0
        if not da_commit: ket("LOI – khong tao duoc commit nhip (nhip.txt khong doi?) – KHONG day", 2)
    if not khoa_vpn(): ket("DUNG – VPN con bat, KHONG day nhip web (luot sau lam lai)", 2)
    r = git("push", "-q", "origin", "main")
    if r.returncode == 0:
        ket(f"DA DAY – {git('rev-parse', '--short', 'HEAD').stdout.strip()} ({bay:%d/%m %H:%M}, lan {lan})")
    ghi_log(f"push loi lan {lan}: {loi_cuoi(r)}")
# 2 lan deu loi: bo commit nhip chua day (chi la dong gio, luot sau ghi lai), dua kho ve dung origin/main.
if da_commit and git("log", "-1", "--format=%s").stdout.startswith(f"Nhip web {bay:%d/%m %H:%M}"):
    git("reset", "-q", "--soft", "HEAD~1"); git("restore", "--staged", "--", TEP); git("checkout", "--", TEP)
ket(f"LOI – 2 lan day deu bi tu choi: {loi_cuoi(r)} – KHONG --force, luot sau lam lai", 2)
