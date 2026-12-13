#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build.py — 生成 VPN 設定教學靜態網站

用法：python3 tools/build.py
輸出：專案根目錄的 .html（GitHub Pages 直接服務，無需 Jekyll 建置）

所有伺服器參數集中在 SITE 常數，改一處全站同步。
"""
import os
import re
import html as htmllib
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = {
    "name": "VPN 設定指南",
    "tag": "HK3707",
    "host": "nicklam.duckdns.org",
    # 各協議參數（改這裡，全站同步）
    "ovpn_udp_port": "1194",
    "ovpn_tcp_port": "8443",
    "ovpn_net": "10.20.0.0/24",
    "ovpn_tcp_net": "10.21.0.0/24",
    "ipsec_pool": "10.30.0.10 – 10.30.0.250",
    "wg_port": "51820",
    "wg_net": "10.10.0.0/24",
    "dns": "192.168.167.3",
}

NAV = [
    ("index.html", "首頁"),
    ("prereq.html", "事前準備"),
    ("openvpn/android.html", "OpenVPN · Android"),
    ("openvpn/ios.html", "OpenVPN · iOS"),
    ("openvpn/windows.html", "OpenVPN · Windows"),
    ("ipsec/android.html", "IPsec · Android"),
    ("ipsec/ios.html", "IPsec · iOS"),
    ("ipsec/windows.html", "IPsec · Windows"),
    ("wireguard/android.html", "WireGuard · Android"),
    ("wireguard/ios.html", "WireGuard · iOS"),
    ("wireguard/windows.html", "WireGuard · Windows"),
    ("faq.html", "常見問題"),
]

CSS = r"""
:root{
  --bg:#0b1220; --bg2:#111b2e; --card:#16223a; --line:#243250;
  --fg:#e6edf7; --fg2:#9fb0c9; --accent:#4da3ff; --accent2:#22d3a6;
  --warn:#f5b544; --danger:#ff6b6b; --code:#0a1020;
  --radius:14px;
}
@media (prefers-color-scheme: light){
  :root{
    --bg:#f6f8fc; --bg2:#ffffff; --card:#ffffff; --line:#e3e9f5;
    --fg:#0f172a; --fg2:#5a6a85; --accent:#0b72e7; --accent2:#0f9e73;
    --warn:#b45309; --danger:#c62828; --code:#f1f5fb;
  }
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:var(--bg);color:var(--fg);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans TC","PingFang TC",
    "Microsoft JhengHei",sans-serif;
  line-height:1.75;font-size:16px;
}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}

/* ── header ── */
header{
  position:sticky;top:0;z-index:50;background:color-mix(in srgb,var(--bg) 88%,transparent);
  backdrop-filter:blur(12px);border-bottom:1px solid var(--line);
}
.hwrap{max-width:1080px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;gap:18px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;color:var(--fg)}
.brand .dot{width:9px;height:9px;border-radius:50%;background:var(--accent2);
  box-shadow:0 0 0 4px color-mix(in srgb,var(--accent2) 22%,transparent)}
.brand small{font-weight:500;color:var(--fg2);font-size:12px}
nav.main{margin-left:auto;display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end}
nav.main a{padding:6px 10px;border-radius:8px;font-size:13.5px;color:var(--fg2)}
nav.main a:hover{background:var(--bg2);color:var(--fg);text-decoration:none}
nav.main a.on{background:color-mix(in srgb,var(--accent) 18%,transparent);color:var(--accent)}

/* ── layout ── */
main{max-width:1080px;margin:0 auto;padding:34px 20px 90px}
.crumb{font-size:13px;color:var(--fg2);margin-bottom:10px}
h1{font-size:30px;line-height:1.3;margin:0 0 8px;letter-spacing:-.3px}
h2{font-size:21px;margin:38px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--line)}
h3{font-size:17px;margin:26px 0 8px}
p{margin:10px 0}
.lead{color:var(--fg2);font-size:16.5px;margin-bottom:26px}

/* ── cards ── */
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:18px 20px;margin:16px 0}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.pick{display:block;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:18px;transition:.15s}
.pick:hover{border-color:var(--accent);transform:translateY(-2px);text-decoration:none}
.pick b{display:block;font-size:16px;margin-bottom:4px;color:var(--fg)}
.pick span{font-size:13px;color:var(--fg2)}

/* ── callouts ── */
.note,.warn,.danger,.ok{border-radius:12px;padding:14px 16px;margin:16px 0;font-size:14.5px;
  border-left:3px solid}
.note{background:color-mix(in srgb,var(--accent) 10%,transparent);border-color:var(--accent)}
.warn{background:color-mix(in srgb,var(--warn) 12%,transparent);border-color:var(--warn)}
.danger{background:color-mix(in srgb,var(--danger) 12%,transparent);border-color:var(--danger)}
.ok{background:color-mix(in srgb,var(--accent2) 12%,transparent);border-color:var(--accent2)}
.note b,.warn b,.danger b,.ok b{display:block;margin-bottom:4px}

/* ── steps ── */
ol.steps{list-style:none;counter-reset:s;padding:0;margin:18px 0}
ol.steps>li{counter-increment:s;position:relative;padding:0 0 4px 46px;margin-bottom:20px}
ol.steps>li::before{
  content:counter(s);position:absolute;left:0;top:1px;width:30px;height:30px;
  border-radius:50%;background:color-mix(in srgb,var(--accent) 20%,transparent);
  color:var(--accent);font-weight:700;font-size:14px;display:flex;align-items:center;
  justify-content:center;border:1px solid color-mix(in srgb,var(--accent) 45%,transparent)
}
ol.steps>li>b:first-child{display:block;margin-bottom:2px}

/* ── code ── */
code{background:var(--code);border:1px solid var(--line);border-radius:6px;
  padding:1px 6px;font-size:13.5px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
pre{background:var(--code);border:1px solid var(--line);border-radius:10px;
  padding:14px 16px;overflow-x:auto;font-size:13.5px;line-height:1.55}
pre code{background:none;border:none;padding:0}

/* ── table ── */
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:14.5px}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{background:var(--bg2);font-weight:600;font-size:13px;color:var(--fg2);
  text-transform:uppercase;letter-spacing:.4px}
tr:last-child td{border-bottom:none}

/* ── tabs ── */
.tabs{display:flex;gap:6px;margin:18px 0 0;flex-wrap:wrap}
.tabs a{padding:8px 16px;border-radius:10px 10px 0 0;background:var(--bg2);
  border:1px solid var(--line);border-bottom:none;font-size:14px;color:var(--fg2)}
.tabs a.on{background:var(--card);color:var(--accent);border-color:var(--accent);
  border-bottom:1px solid var(--card);margin-bottom:-1px;font-weight:600}
.tabs+.card{border-radius:0 var(--radius) var(--radius) var(--radius);margin-top:0}

footer{border-top:1px solid var(--line);padding:26px 20px;text-align:center;
  color:var(--fg2);font-size:13px}
@media(max-width:640px){
  h1{font-size:24px}
  .hwrap{flex-direction:column;align-items:flex-start;gap:8px}
  nav.main{margin-left:0;justify-content:flex-start}
  ol.steps>li{padding-left:40px}
}
"""

TEMPLATE = """<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{base}assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🔐</text></svg>">
</head>
<body>
<header><div class="hwrap">
  <a class="brand" href="{base}index.html"><span class="dot"></span>
    <span>{sitename} <small>{tag}</small></span></a>
  <nav class="main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer>
  {sitename} · 私人節點，僅供已授權裝置使用 · 最後更新 {date}
</footer>
</body>
</html>
"""


def render_nav(current):
    out = []
    for href, label in NAV:
        base = "../" if "/" in current else ""
        cls = ' class="on"' if href == current else ""
        out.append(f'<a href="{base}{href}"{cls}>{label}</a>')
    return "".join(out)


# ── 遮蔽規則（公開版）────────────────────────────────────────────
# 順序敏感：長字串必須先換，否則 HK3707 會先被替換成 VPN 令後面的
# HK3707-ipsec-server 變成 VPN-ipsec-server 之外還會殘留。
REDACT = [
    ("nicklam.duckdns.org",     "vpn.example.com"),
    ("HK3707-ipsec-server",     "VPN-ipsec-server"),
    ("HK3707-IPsec-CA",         "VPN-IPsec-CA"),
    ("HK3707",                  "VPN"),
    ("192.168.167.3",           "192.168.x.x"),
    ("192.168.167.1",           "192.168.x.1"),
    ("Nick-Xiaomi-13-Pro",      "My-Phone"),
    ("Nick-Xiaomi-17-Pro-Max",  "My-Phone"),
    ("Nick-Desktop",            "My-PC"),
    # 內部隧道網段 —— 驗證步驟要保留 “10.” 前綴，只遮中間兩段
    ("10.20.0.0/24",            "10.x.x.0/24"),
    ("10.21.0.0/24",            "10.x.x.0/24"),
    ("10.10.0.0/24",            "10.x.x.0/24"),
    ("10.30.0.10 – 10.30.0.250", "10.x.x.10 – 10.x.x.250"),
    ("10.20.0.",                "10.x.x."),
    ("10.21.0.",                "10.x.x."),
    ("10.30.0.",                "10.x.x."),
    ("10.10.0.",                "10.x.x."),
]


def redact(s):
    for a, b in REDACT:
        s = s.replace(a, b)
    return s


def page(path, title, desc, md, outdir, public=False):
    base = "../" if "/" in path else ""
    body = markdown.markdown(
        md, extensions=["tables", "fenced_code", "sane_lists", "attr_list"]
    )
    # 把 <strong> 用於步驟標題時自動加樣式
    body = re.sub(r'<li>\s*<p><strong>', '<li><p><b>', body)
    if public:
        body, title, desc = redact(body), redact(title), redact(desc)
        if path == "index.html":
            body = body.replace(
                '<h2>我要用哪一種？</h2>',
                '<div class="note"><b>關於本頁的佔位符</b>'
                '這是<b>公開示範版</b>，所有伺服器位址、內網網段、節點名稱已遮蔽。'
                '流程、App 名稱、每一步的畫面說明都是真實可用的；'
                '實際連線參數請向管理員索取你的私人版本。</div>'
                '<h2>我要用哪一種？</h2>', 1)
    out = TEMPLATE.format(
        title=f"{title} · {SITE['name']}",
        desc=desc,
        base=base,
        sitename=SITE["name"],
        tag=redact(SITE["tag"]) if public else SITE["tag"],
        nav=render_nav(path),
        body=body,
        date="2026-12-02",
    )
    full = os.path.join(outdir, path)
    d = os.path.dirname(full)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(out)
    return path


def main():
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from content import PAGES

    variant = sys.argv[1] if len(sys.argv) > 1 else "public"
    outdir = ROOT if variant == "public" else os.path.join(
        os.path.dirname(ROOT), "nicklam1994-private")
    public = (variant == "public")

    os.makedirs(os.path.join(outdir, "assets"), exist_ok=True)
    with open(os.path.join(outdir, "assets/style.css"), "w", encoding="utf-8") as f:
        f.write(CSS.strip() + "\n")

    written = []
    for path, (title, desc, md) in PAGES.items():
        page(path, title, desc, md, outdir, public=public)
        written.append(path)

    # 沒有 Jekyll，避免 GitHub Pages 走 jekyll build
    if public:
        open(os.path.join(outdir, ".nojekyll"), "w").close()

    if public:
        LEAK = [
            (r"\bNick\b", "人名 Nick"),
            (r"\bGary\b", "人名 Gary"),
            (r"\bGavin\b", "人名 Gavin"),
            (r"\bJovie\b", "人名 Jovie"),
            (r"\bSimon\b", "人名 Simon"),
            (r"duckdns", "DDNS 域名"),
            (r"HK3707", "節點名"),
            (r"192\.168\.\d+", "內網 IP"),
            (r"10\.(?:10|20|21|30)\.", "隧道網段"),
            (r"(?:Xiaomi|iPhone)\s?\d+", "手機型號"),
            (r"[- ][Pp]ro(?:\s?Max)?\b", "裝置型號後綴"),
        ]
        blob = "".join(
            open(os.path.join(outdir, pth), encoding="utf-8").read() for pth in written
        )
        hits = [(label, len(re.findall(rx, blob))) for rx, label in LEAK]
        hits = [h for h in hits if h[1]]
        if hits:
            print("\n  🔴 公開版仍有殘留：")
            for label, n in hits:
                print(f"     {label:<12} {n} 處")
            raise SystemExit(1)
        print("  公開版洩漏自檢：乾淨（人名 / 域名 / 節點名 / 內網 IP / 型號 全 0）")

    print(f"[{variant}] 生成 {len(written)} 頁 → {outdir}")
    for p in written:
        size = os.path.getsize(os.path.join(outdir, p))
        print(f"  {p:<28} {size:>6} B")


if __name__ == "__main__":
    main()
