#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_luci_tutorial.py — 把私人版教學網站內容轉成 LuCI 模組

輸出：build/vpnconn/tutorial.js
  window.__vpnconn_tutorial.render('ovpn'|'ipsec'|'wg') -> DOM node

每個協議三個平台，用 <details> 收合，預設全部收起避免頁面過長。
CSS 全部 scope 喺 .vgt-root 之下，唔會影響 LuCI 本身樣式。
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PRIV = os.path.join(os.path.expanduser("~"), "repos", "nicklam1994-private")
OUT_DIR = os.path.join(os.path.dirname(HERE), "build", "vpnconn")

PROTOS = {
    "ovpn":  {"dir": "openvpn",   "title": "OpenVPN"},
    "ipsec": {"dir": "ipsec",     "title": "IPsec IKEv2"},
    "wg":    {"dir": "wireguard", "title": "WireGuard"},
}
PLATFORMS = [("android", "Android"), ("ios", "iOS / iPadOS"), ("windows", "Windows")]


def extract(path):
    html = open(path, encoding="utf-8").read()
    m = re.search(r"<main>(.*?)</main>", html, re.S)
    if not m:
        raise SystemExit(f"找不到 <main>：{path}")
    body = m.group(1).strip()
    # 去掉麵包屑
    body = re.sub(r'<div class="crumb">.*?</div>\s*', "", body, flags=re.S)
    # 去掉開頭的 h1 + lead（summary 已有平台名，避免重複標題）
    body = re.sub(r"<h1>.*?</h1>\s*", "", body, count=1, flags=re.S)
    body = re.sub(r'<p class="lead">.*?</p>\s*', "", body, count=1, flags=re.S)
    # 去掉頁尾的「其他平台 →」連結
    body = re.sub(r"<p><a href=\"[a-z]+\.html\">.*?</p>\s*$", "", body, flags=re.S)
    # 內部連結（返回首頁等）在 LuCI 內沒有意義 → 移除
    body = re.sub(r'<a href="[^"]*">([^<]*)</a>', r"\1", body)
    return body.strip()


DATA = {}
for key, meta in PROTOS.items():
    DATA[key] = {}
    for slug, label in PLATFORMS:
        p = os.path.join(PRIV, meta["dir"], f"{slug}.html")
        DATA[key][slug] = extract(p)
        print(f"  {key:<6} {slug:<8} {len(DATA[key][slug]):>6} B")

CSS = """
.vgt-root{margin-top:28px}
.vgt-root h2.vgt-h{font-size:17px;font-weight:600;color:#0f172a;margin:0 0 6px;
  padding-bottom:8px;border-bottom:1px solid #e2e8f0}
.vgt-root .vgt-sub{font-size:12.5px;color:#94a3b8;margin:0 0 14px}
.vgt-root details{border:1px solid #e2e8f0;border-radius:10px;margin-bottom:10px;
  background:#fff;overflow:hidden}
.vgt-root details[open]{background:#fff}
.vgt-root summary{cursor:pointer;padding:12px 16px;font-size:14px;font-weight:600;
  color:#1e293b;background:#f8fafc;list-style:none;display:flex;align-items:center;gap:8px}
.vgt-root summary::-webkit-details-marker{display:none}
.vgt-root summary::before{content:'\\25B8';color:#94a3b8;font-size:12px;
  transition:transform .15s;display:inline-block}
.vgt-root details[open] summary::before{transform:rotate(90deg)}
.vgt-root summary:hover{background:#f1f5f9}
.vgt-root .vgt-body{padding:4px 20px 18px}
.vgt-root h2{font-size:15px;font-weight:600;color:#0f172a;margin:20px 0 8px}
.vgt-root h3{font-size:13.5px;font-weight:600;color:#334155;margin:16px 0 6px}
.vgt-root p{margin:8px 0;font-size:13px;color:#334155;line-height:1.75}
.vgt-root table{width:100%;border-collapse:collapse;margin:12px 0;font-size:12.5px}
.vgt-root th,.vgt-root td{padding:8px 10px;border-bottom:1px solid #e2e8f0;
  text-align:left;vertical-align:top;color:#334155}
.vgt-root th{background:#f8fafc;font-weight:600;font-size:11.5px;color:#64748b}
.vgt-root code{background:#f1f5f9;border:1px solid #e2e8f0;border-radius:4px;
  padding:1px 5px;font-size:12px;font-family:ui-monospace,monospace;color:#0f172a}
.vgt-root pre{background:#0f172a;color:#e2e8f0;border-radius:8px;padding:12px 14px;
  overflow-x:auto;font-size:12px;line-height:1.6;margin:10px 0}
.vgt-root pre code{background:none;border:none;color:inherit;padding:0}
.vgt-root ol.vgt-steps{list-style:none;counter-reset:s;padding:0;margin:12px 0}
.vgt-root ol.vgt-steps>li{counter-increment:s;position:relative;padding-left:34px;
  margin-bottom:14px;font-size:13px;color:#334155;line-height:1.75}
.vgt-root ol.vgt-steps>li::before{content:counter(s);position:absolute;left:0;top:1px;
  width:23px;height:23px;border-radius:50%;background:#dbeafe;color:#1d4ed8;
  font-weight:700;font-size:11.5px;display:flex;align-items:center;justify-content:center}
.vgt-root ol.vgt-steps>li>b:first-child{display:block;color:#0f172a;margin-bottom:2px}
.vgt-root .note,.vgt-root .warn,.vgt-root .danger,.vgt-root .ok{
  border-radius:8px;padding:10px 13px;margin:12px 0;font-size:12.5px;
  border-left:3px solid;line-height:1.7;color:#334155}
.vgt-root .note{background:#eff6ff;border-color:#3b82f6}
.vgt-root .warn{background:#fffbeb;border-color:#f59e0b}
.vgt-root .danger{background:#fef2f2;border-color:#dc2626}
.vgt-root .ok{background:#f0fdf4;border-color:#16a34a}
.vgt-root .note b,.vgt-root .warn b,.vgt-root .danger b,.vgt-root .ok b{
  display:block;margin-bottom:3px;color:#0f172a}
.vgt-root ul{margin:8px 0;padding-left:20px;font-size:13px;color:#334155;line-height:1.75}
"""

# 兩個轉換：markdown 產生的 ol.steps → ol.vgt-steps
def to_luci(html):
    html = html.replace('<ol class="steps">', '<ol class="vgt-steps">')
    return html


os.makedirs(OUT_DIR, exist_ok=True)

parts = []
parts.append("'use strict';")
parts.append("// vpnconn/tutorial.js — 三個 VPN 嘅裝置設定教學（Android / iOS / Windows）")
parts.append("// 由 tools/gen_luci_tutorial.py 自動生成，請勿手改")
parts.append("// 內容來源：私人版教學網站（含真實伺服器參數，只喺 LuCI 登入後可見）")
parts.append("'require view';")
parts.append("")
parts.append("var DATA = " + json.dumps(
    {k: {s: to_luci(v) for s, v in d.items()} for k, d in DATA.items()},
    ensure_ascii=False, indent=1) + ";")
parts.append("")
parts.append("var CSS = " + json.dumps(CSS, ensure_ascii=False) + ";")
parts.append("")
parts.append("""var LABEL = { android: 'Android', ios: 'iOS / iPadOS', windows: 'Windows' };
var TITLE = { ovpn: 'OpenVPN', ipsec: 'IPsec IKEv2', wg: 'WireGuard' };

function injectCss() {
\tif (document.getElementById('vgt-style')) return;
\tvar st = document.createElement('style');
\tst.id = 'vgt-style';
\tst.textContent = CSS;
\tdocument.head.appendChild(st);
}

function render(proto) {
\tinjectCss();
\tvar d = DATA[proto];
\tif (!d) return E('div', {}, '（冇教學內容：' + proto + '）');

\tvar intro = E('p', {
\t\t'style': 'font-size:12.5px;color:#64748b;margin:0 0 12px;line-height:1.7'
\t}, [
\t\t'呢個節點嘅 ', E('b', {}, TITLE[proto] || proto),
\t\t' 已為下面每個裝置準備好專屬設定檔。先喺上方「⬇️ 設定檔 / ⬇️ 憑證」下載你嗰部機嘅檔案，',
\t\t'再按平台展開步驟。參數已填好，照做就得。'
\t]);

\tvar children = [
\t\tE('h2', { 'class': 'vgt-h' }, '📖 裝置設定教學'),
\t\tE('p', { 'class': 'vgt-sub' },
\t\t\t'Android / iOS / Windows 逐步說明 · 內含本節點真實參數')
\t];

\t[ 'android', 'ios', 'windows' ].forEach(function(pf) {
\t\tif (!d[pf]) return;
\t\tvar body = E('div', { 'class': 'vgt-body' });
\t\tbody.innerHTML = d[pf];
\t\tchildren.push(E('details', {}, [
\t\t\tE('summary', {}, LABEL[pf]),
\t\t\tbody
\t\t]));
\t});

\treturn E('div', { 'class': 'vgt-root' }, [ intro ].concat(children));
}

// 三重保險（同 ui.js / manage.js 一致）
if (typeof window !== 'undefined')
\twindow.__vpnconn_tutorial = { render: render };

return view.extend({
\trender: render
}, {
\trender: render
});
""")

out = os.path.join(OUT_DIR, "tutorial.js")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))

print(f"\n輸出：{out}  {os.path.getsize(out):,} B")
