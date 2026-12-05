# -*- coding: utf-8 -*-
# スマホでの改行ずれ対策（2026-12-05）: 文節で折り返す・スマホでは手動改行を消す・ボタンとリンクは途中で折らない
import os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMON = '''
  /* ===== スマホの改行（2026-12-05）===== */
  body { line-break: strict; overflow-wrap: anywhere; }
  h1, h2, h3, h4, .hero p, .desc, .sub-desc, #contact p, .platform { word-break: auto-phrase; text-wrap: balance; }
  .btn, footer .links a { white-space: nowrap; }
  footer .links { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 22px; }
  footer .links a { margin: 0; }
'''
INDEX = '''  .hero h1 span { display: inline-block; }
  @media (max-width: 640px) {
    .hero p br, #contact p br { display: none; }
    .hero h1 { font-size: clamp(2rem, 10vw, 2.6rem); }
    .btn { font-size: 0.95rem; padding-left: 22px; padding-right: 22px; }
    .company-table { padding: 6px 18px; }
    .company-table th, .company-table td { font-size: 0.88rem; }
    .company-table th { white-space: nowrap; padding-right: 14px; }
  }
'''
for f, extra in (("index.html", INDEX), ("press/index.html", ""), ("legal.html", ""), ("delete-account.html", "")):
    p = os.path.join(R, f); s = open(p, encoding="utf-8").read()
    assert "スマホの改行" not in s and s.count("</style>") >= 1, f
    i = s.index("</style>")
    open(p, "w", encoding="utf-8", newline="").write(s[:i] + COMMON.lstrip("\n") + extra + s[i:]); print("ok", f)
