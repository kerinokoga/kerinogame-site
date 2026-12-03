# -*- coding: utf-8 -*-
# 選択ページ（EzoHkr35p4JyZzNduXhGfU・db kerinopick・2026-12-03 ユーザー選定）の結果をトップページに反映
#   python -X utf8 _tools/apply_picks.py
import os, re, sys, glob, shutil
from PIL import Image, ImageOps
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = r"C:\Users\ym14y\block claude\GachaBlockBreaker"; LAB = r"C:\Users\ym14y\block claude\ecchi-game-lab-site"
CH = {"Ai":"30","Akari":"0","Aoi":"0","Aria":"0","Asagi":"30","Azusa":"30","Elena":"30","Giselle":"30","Hana":"30","Haruka":"30","Kana":"30","Lulu":"0","Luna":"0","Mao":"30","Marina":"30","Mei":"30","Meru":"0","Mika":"30","Miyabi":"30","Momo":"30","Nana":"30","Noa":"30","Rei":"30","Riko":"30","Rin":"30","Ruka":"30","Saki":"30","Sera":"0","Sora":"30","Stella":"30","Teresa":"0","Tomo":"30","Yomi":"30","Yuki":"30","Yuna":"30"}
KIS = ["k02", "k03", "k05", "k06", "k12", "m_v030", "m_v076", "m_v098", "m_v102", "m_v114"]
FUR = ["Sera"]
def jp(s):
    s = s.strip().strip('"'); return s.encode("ascii").decode("unicode_escape") if "\\u" in s else s
name = {}
for a in glob.glob(G + r"\Assets\Resources\Characters\*.asset"):
    name[os.path.basename(a)[:-6]] = jp(re.search(r"characterName: (.+)", open(a, encoding="utf-8").read()).group(1))
order = []
for st in range(1, 51):
    n = jp(re.search(r"characterName: (.+)", open(G + r"\Assets\Resources\Stages\Stage%02d.asset" % st, encoding="utf-8").read()).group(1))
    order.append([k for k, v in name.items() if v == n][0])
A = os.path.join(R, "assets")
for f in glob.glob(os.path.join(A, "char_*.jpg")): os.remove(f)
cards = []
for r in order[::-1]:   # 新しいキャラを先に
    if r not in CH: continue
    fn = "char_%s.jpg" % r.lower()
    ImageOps.fit(Image.open(G + r"\Assets\Art\Illustrations\%s_%s.png" % (r, CH[r])).convert("RGB"), (542, 720), Image.LANCZOS, centering=(0.5, 0.0)).save(os.path.join(A, fn), quality=84)
    cards.append('            <div class="char"><img src="./assets/%s" alt="%s" loading="lazy"><div class="name">%s</div></div>' % (fn, name[r], name[r]))
cap = {}
for h in glob.glob(LAB + r"\*.html"):
    for f, c in re.findall(r'data-video="assets/sensitive/([^"]+)\.mp4" data-cap="([^"]+)"', open(h, encoding="utf-8").read()): cap[f] = c
os.makedirs(os.path.join(A, "kisekae"), exist_ok=True); vids = []
for k in KIS:
    shutil.copy2(os.path.join(LAB, "assets", "sensitive", k + ".mp4"), os.path.join(A, "kisekae", k + ".mp4"))
    vids.append('            <div class="char kv"><video src="./assets/kisekae/%s.mp4" muted loop playsinline preload="metadata" controls></video><div class="name">%s</div></div>' % (k, cap[k]))
furs = []
for r in FUR:
    fn = "fureai_%s.jpg" % r.lower(); ImageOps.fit(Image.open(G + r"\Assets\Resources\L2D\%s\base.jpg" % r).convert("RGB"), (540, 945), Image.LANCZOS).save(os.path.join(A, fn), quality=84)
    furs.append('<img src="./assets/%s" alt="%s（ふれあい）" loading="lazy">' % (fn, name[r]))

p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read()
a = s.index('        <div class="chars-wrap">'); b = s.index('      </div>\n    </div>\n  </div>\n</section>', a)
block = '''        <div class="chars-wrap">
          <h4 class="sub-title">キャラクター</h4>
          <div class="chars-hint">→ スクロールでもっと見る</div>
          <div class="chars">
%s
          </div>
        </div>
        <div class="chars-wrap">
          <h4 class="sub-title">きせかえ</h4>
          <p class="sub-desc">衣装を変えると、ホーム画面のキャラが動いて出迎えてくれます。再生ボタンで動きます（音は出ません）。</p>
          <div class="chars-hint">→ スクロールでもっと見る</div>
          <div class="chars">
%s
          </div>
        </div>
        <div class="chars-wrap">
          <h4 class="sub-title">ふれあい</h4>
          <div class="fureai">
            %s
            <p class="sub-desc">ホーム画面のキャラにタッチすると、ゆれたり、表情を変えたりして反応してくれます。さわり方で反応が変わります。</p>
          </div>
        </div>
''' % ("\n".join(cards), "\n".join(vids), "\n            ".join(furs))
s = s[:a] + block + s[b:]
css = '''  .sub-title { font-size: 1.05rem; font-weight: 700; margin-bottom: 6px; }
  .sub-desc { color: var(--sub); font-size: 0.9rem; line-height: 1.8; margin-bottom: 8px; }
  .char.kv { aspect-ratio: 9 / 16; }
  .char.kv video { width: 100%; height: 100%; object-fit: cover; display: block; }
  .char.kv .name { top: 0; bottom: auto; padding: 10px 12px 22px; background: linear-gradient(0deg, transparent, rgba(10, 6, 20, 0.85)); font-size: 0.85rem; pointer-events: none; }
  .fureai { display: flex; gap: 20px; align-items: center; flex-wrap: wrap; }
  .fureai img { width: 210px; max-width: 60vw; border-radius: var(--radius); border: 1px solid var(--border); }
  .fureai .sub-desc { flex: 1 1 220px; min-width: 0; margin: 0; }
'''
k = "\n  /* ===== COMPANY ===== */"
assert s.count(k) == 1 and ".sub-title" not in s; s = s.replace(k, "\n" + css + k[1:] if False else "\n" + css.rstrip("\n") + "\n" + k)
open(p, "w", encoding="utf-8", newline="").write(s)
print(len(cards), "chars", len(vids), "kisekae", len(furs), "fureai", sum(os.path.getsize(f) for f in glob.glob(A + "/**/*", recursive=True) if os.path.isfile(f)) // 1024, "KB assets")
