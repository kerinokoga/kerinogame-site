# -*- coding: utf-8 -*-
# kerinogame.com に載せる絵の選択ページを作る（2026-12-03）
#   python -X utf8 _tools/build_pick_page.py <出力フォルダ>
#   キャラ欄: 50 人 ×（開始時 _0／30% _30）／きせかえ: えっちゲーム研究所で公開済みの動画 52 本／ふれあい: L2D の元絵
#   db: kerinopick/chars・kisekae・fureai
import os, re, sys, json, glob, shutil
from PIL import Image, ImageOps
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
G = r"C:\Users\ym14y\block claude\GachaBlockBreaker"; LAB = r"C:\Users\ym14y\block claude\ecchi-game-lab-site"
def jp(s):
    s = s.strip().strip('"')
    return s.encode("ascii").decode("unicode_escape") if "\\u" in s else s
name = {}
for a in glob.glob(G + r"\Assets\Resources\Characters\*.asset"):
    m = re.search(r"characterName: (.+)", open(a, encoding="utf-8").read()); name[jp(m.group(1))] = os.path.basename(a)[:-6]
files = []; chars = []
for st in range(1, 51):
    s = open(G + r"\Assets\Resources\Stages\Stage%02d.asset" % st, encoding="utf-8").read()
    n = jp(re.search(r"characterName: (.+)", s).group(1)); r = name[n]; opts = []
    for k, lab in (("0", "開始時"), ("30", "30%")):
        src = G + r"\Assets\Art\Illustrations\%s_%s.png" % (r, k)
        if not os.path.exists(src): continue
        fn = "c_%s_%s.jpg" % (r, k)
        if not os.path.exists(os.path.join(OUT, fn)):
            ImageOps.fit(Image.open(src).convert("RGB"), (300, 400), Image.LANCZOS, centering=(0.5, 0.0)).save(os.path.join(OUT, fn), quality=80)
        files.append(fn); opts.append([k, lab, fn])
    chars.append({"k": r, "name": n, "opts": opts})
kis = []; seen = set()
for h in sorted(glob.glob(LAB + r"\*.html")):
    for f, c in re.findall(r'data-video="assets/sensitive/([^"]+)" data-cap="([^"]+)"', open(h, encoding="utf-8").read()):
        if f in seen: continue
        seen.add(f); shutil.copy2(os.path.join(LAB, "assets", "sensitive", f), os.path.join(OUT, f)); files.append(f); kis.append({"k": f[:-4], "name": c, "f": f})
kis.sort(key=lambda x: x["name"])
fur = []
for d in sorted(glob.glob(G + r"\Assets\Resources\L2D\*")):
    b = os.path.join(d, "base.jpg"); r = os.path.basename(d)
    if not os.path.exists(b) or r not in name.values(): continue
    fn = "f_%s.jpg" % r; ImageOps.fit(Image.open(b).convert("RGB"), (360, 630), Image.LANCZOS).save(os.path.join(OUT, fn), quality=80)
    files.append(fn); fur.append({"k": r, "name": [a for a, b2 in name.items() if b2 == r][0], "f": fn})
DATA = {"chars": chars, "kisekae": kis, "fureai": fur}
tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pick_page_tpl.html"), encoding="utf-8").read()
open(os.path.join(OUT, "page.html"), "w", encoding="utf-8").write(tpl.replace("/*DATA*/", json.dumps(DATA, ensure_ascii=False)))
json.dump(files, open(os.path.join(OUT, "_files.json"), "w"))
print(len(chars), "chars", len(kis), "kisekae", len(fur), "fureai", len(files), "files", sum(os.path.getsize(os.path.join(OUT, f)) for f in files) // 1024, "KB")
