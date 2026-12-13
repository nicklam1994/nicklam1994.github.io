# -*- coding: utf-8 -*-
"""content.py — 全站文案（繁體中文）

伺服器參數由 build.py 的 SITE 注入，這裡只寫流程。
"""

INDEX = f"""
<p class="lead">三種協議、三個平台，共九篇逐步教學。全部使用同一個節點
<code>nicklam.duckdns.org</code>，只需按你的裝置揀對應那一篇。</p>

<div class="warn">
<b>先看這個</b>
本手冊假設你已經向管理員索取屬於<b>你的裝置</b>的設定檔。每個裝置的憑證／金鑰都不同，
<b>不要用別人的檔案</b>，也不要互相轉發。
</div>

<h2>我要用哪一種？</h2>
<table>
<tr><th>協議</th><th>速度</th><th>穿透能力</th><th>適用場景</th></tr>
<tr><td><b>WireGuard</b></td><td>最快（核心態）</td><td>一般（純 UDP）</td>
    <td>日常首選。手機、手提電腦、長期連線</td></tr>
<tr><td><b>OpenVPN</b></td><td>中等</td><td><b>最強</b>（可走 TCP 8443 扮 HTTPS）</td>
    <td>酒店／學校／公司封 UDP 時的最後手段</td></tr>
<tr><td><b>IPsec IKEv2</b></td><td>快</td><td>一般（UDP 500/4500）</td>
    <td>唔想裝 App、想用手機內建 VPN 功能</td></tr>
</table>

<div class="ok">
<b>一句話建議</b>
先裝 <b>WireGuard</b>。連不上就換 <b>OpenVPN</b>（先用 UDP 1194，再試 TCP 8443）。
<b>IPsec</b> 留給不想裝任何 App 的裝置。
</div>

<h2>揀你的平台</h2>

<h3>WireGuard · 推薦</h3>
<div class="grid">
  <a class="pick" href="wireguard/android.html"><b>Android</b><span>官方 App，匯入 .conf</span></a>
  <a class="pick" href="wireguard/ios.html"><b>iPhone / iPad</b><span>官方 App，匯入 .conf</span></a>
  <a class="pick" href="wireguard/windows.html"><b>Windows</b><span>官方客戶端，匯入 .conf</span></a>
</div>

<h3>OpenVPN</h3>
<div class="grid">
  <a class="pick" href="openvpn/android.html"><b>Android</b><span>OpenVPN Connect，匯入 .ovpn</span></a>
  <a class="pick" href="openvpn/ios.html"><b>iPhone / iPad</b><span>OpenVPN Connect，匯入 .ovpn</span></a>
  <a class="pick" href="openvpn/windows.html"><b>Windows</b><span>OpenVPN GUI，匯入 .ovpn</span></a>
</div>

<h3>IPsec IKEv2</h3>
<div class="grid">
  <a class="pick" href="ipsec/android.html"><b>Android</b><span>系統內建，需安裝 .p12</span></a>
  <a class="pick" href="ipsec/ios.html"><b>iPhone / iPad</b><span>系統內建，需安裝 .p12</span></a>
  <a class="pick" href="ipsec/windows.html"><b>Windows</b><span>系統內建，憑證較多步驟</span></a>
</div>

<h2>節點資訊</h2>
<table>
<tr><th>協議</th><th>伺服器</th><th>端口</th><th>虛擬網段</th></tr>
<tr><td>OpenVPN（UDP）</td><td><code>nicklam.duckdns.org</code></td><td><b>1194</b>/udp</td><td><code>10.20.0.0/24</code></td></tr>
<tr><td>OpenVPN（TCP 備援）</td><td><code>nicklam.duckdns.org</code></td><td><b>8443</b>/tcp</td><td><code>10.21.0.0/24</code></td></tr>
<tr><td>IPsec IKEv2</td><td><code>nicklam.duckdns.org</code></td><td><b>500</b>、<b>4500</b>/udp</td><td><code>10.30.0.10 – .250</code></td></tr>
<tr><td>WireGuard</td><td><code>nicklam.duckdns.org</code></td><td><b>51820</b>/udp</td><td><code>10.10.0.0/24</code></td></tr>
</table>

<p class="note">用 IP 地址連線會失敗 —— 伺服器憑證只認
<code>nicklam.duckdns.org</code> 這個名稱，而且家用 IP 會變動。請一律用網域名稱。</p>
"""

PREREQ = f"""
<div class="crumb"><a href="index.html">首頁</a> / 事前準備</div>
<h1>事前準備</h1>
<p class="lead">開始之前，先把檔案與資訊準備好，後面九篇都會用到。</p>

<h2>1. 向管理員索取你的設定檔</h2>
<p>每個裝置有<b>專屬</b>的憑證或金鑰，不能共用。按協議會拿到不同的檔案：</p>

<table>
<tr><th>協議</th><th>你會拿到</th><th>格式</th></tr>
<tr><td>OpenVPN</td><td><code>&lt;裝置名&gt;.ovpn</code>（一份檔案已內含所有憑證）</td><td>純文字</td></tr>
<tr><td>IPsec</td><td><code>&lt;裝置名&gt;.p12</code> ＋ <b>匯入密碼</b></td><td>PKCS#12 憑證包</td></tr>
<tr><td>WireGuard</td><td><code>&lt;裝置名&gt;.conf</code></td><td>純文字</td></tr>
</table>

<div class="warn">
<b>安全提醒</b>
<code>.ovpn</code> 與 <code>.conf</code> 內含你的<b>私鑰</b>，<code>.p12</code> 內含<b>私鑰</b>。
等同密碼，不要貼上網、不要放公開雲端硬碟、不要傳到群組。
裝置退役或手機遺失時，請通知管理員撤銷，不要只刪 App。
</div>

<h2>2. 確認你的裝置名稱</h2>
<p>檔案名就是你的裝置名，例如 <code>My-Phone</code>。
<b>IPsec 的設定會用到它</b>，而且必須完全一致（大小寫、連字號都要一樣）。</p>

<h3>想核對自己的裝置名？</h3>
<p>問管理員，或在伺服器的 VPN 管理頁面查看裝置清單。</p>

<h2>3. 把檔案傳到裝置上</h2>
<table>
<tr><th>平台</th><th>最方便的方法</th></tr>
<tr><td>Android</td><td>USB 線複製到 <code>Download</code>；或用電郵寄給自己</td></tr>
<tr><td>iPhone / iPad</td><td><b>AirDrop</b> 最順；或存到「檔案」App；電郵附件要先另存</td></tr>
<tr><td>Windows</td><td>下載到 <code>下載</code> 資料夾，或直接用 USB</td></tr>
</table>

<div class="note">
<b>iPhone 特別注意</b>
在「郵件」App 長按附件只能預覽，要先按「分享」→「儲存到檔案」，
之後才可以在 VPN App 或「設定」裡揀到它。
</div>

<h2>4. 確認可以上網</h2>
<p>VPN 建立後會接管預設路由，所以安裝前請先確認裝置本身能正常上網，
否則之後很難判斷問題出在哪。</p>

<h2>下一步</h2>
<p>回到 <a href="index.html">首頁</a>，按你的平台選擇教學。</p>
"""

# ───────────────────────── OpenVPN ─────────────────────────
OVPN_COMMON = """
<div class="note">
<b>你需要的檔案</b>
<code>&lt;裝置名&gt;.ovpn</code> —— 單一檔案，憑證已內嵌，不需要額外的
<code>.crt</code> / <code>.key</code>。
管理員可能同時給你 <code>-udp.ovpn</code> 與 <code>-tcp.ovpn</code>，
預設那份已經包含兩個備援伺服器（先試 UDP，失敗自動走 TCP）。
</div>

<h2>連線參數（供核對）</h2>
<table>
<tr><th>項目</th><th>值</th></tr>
<tr><td>伺服器</td><td><code>nicklam.duckdns.org</code></td></tr>
<tr><td>UDP 首選</td><td><b>1194</b>/udp</td></tr>
<tr><td>TCP 備援</td><td><b>8443</b>/tcp</td></tr>
<tr><td>數據加密</td><td>AES-256-GCM</td></tr>
<tr><td>認證</td><td>SHA384 · TLS 1.2+ · TLS-Crypt</td></tr>
</table>
"""

OVPN_ANDROID = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">OpenVPN</a> / Android</div>
<h1>OpenVPN · Android</h1>
<p class="lead">用官方 App 匯入單一 <code>.ovpn</code> 檔案，約 2 分鐘完成。</p>
{OVPN_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>安裝 OpenVPN Connect</b>
打開 Google Play，搜尋 <b>OpenVPN Connect</b>，確認發佈者是
<b>OpenVPN Technologies</b>（官方）。不要裝第三方或來源不明的 APK。</li>

<li><b>把 .ovpn 放到手機</b>
用 USB 複製到 <code>Download</code> 資料夾，或寄到自己的電郵再下載。</li>

<li><b>匯入設定檔</b>
打開 OpenVPN Connect → 右上角 <b>＋</b> → <b>Import Profile</b> → <b>File</b> →
在檔案選擇器找到 <code>&lt;裝置名&gt;.ovpn</code> → 選取。</li>

<li><b>確認匯入</b>
畫面會顯示 <b>Imported Profile</b>，按 <b>OK</b>。清單會多出一項你的設定。</li>

<li><b>連線</b>
在該項目右邊把開關打開。Android 會問「是否允許 VPN 連線」→ 按 <b>確定 / 允許</b>。</li>

<li><b>確認已連上</b>
App 內狀態變成 <b>CONNECTED</b>（綠色），並開始顯示上／下載流量。</li>
</ol>

<h2>驗證</h2>
<p>連線後打開瀏覽器搜尋 <code>what is my ip</code>，
<b>應該顯示你屋企的對外 IP</b>，而不是你當前所在網絡的 IP。</p>

<div class="ok">
<b>成功標誌</b>
App 顯示 CONNECTED ＋ 瀏覽器顯示屋企 IP。兩者同時成立才算真正通了。
</div>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>一直轉圈、最後 timeout</td>
    <td>目的網絡可能封了 UDP。改用 <code>-tcp.ovpn</code> 那份（走 <b>8443/TCP</b>）</td></tr>
<tr><td>顯示 AUTH_FAILED</td>
    <td>憑證被撤銷或檔案過期，聯絡管理員</td></tr>
<tr><td>連上但上不到網</td>
    <td>先試飛行模式重開；仍有問題請管理員檢查你的「存取權限」設定</td></tr>
<tr><td>連上但入不到屋企 NAS</td>
    <td>你的存取權限可能設為「僅外網」，請管理員調整</td></tr>
</table>

<div class="warn">
<b>省電注意</b>
Android 的「省電模式」或廠商（小米／華為／OPPO）的後台限制會殺掉 VPN。
請到「設定 → 應用程式 → OpenVPN Connect → 電池」設為<b>無限制</b>，
否則鎖屏一段時間後會斷線。
</div>

<p><a href="ios.html">iOS 版本 →</a> · <a href="windows.html">Windows 版本 →</a></p>
"""

OVPN_IOS = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">OpenVPN</a> / iOS</div>
<h1>OpenVPN · iPhone / iPad</h1>
<p class="lead">用官方 App 匯入 <code>.ovpn</code>，AirDrop 是最快的方式。</p>
{OVPN_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>安裝 OpenVPN Connect</b>
App Store 搜尋 <b>OpenVPN Connect</b>，發佈者為 <b>OpenVPN</b>。</li>

<li><b>把 .ovpn 傳到 iPhone</b>
最方便是 <b>AirDrop</b>（Mac 或另一部 iPhone）。沒有 AirDrop 就存到
iCloud Drive 或用電郵寄給自己。</li>

<li><b>儲存到「檔案」App</b>
如果是從「郵件」開啟，長按附件 → <b>分享</b> → <b>儲存到檔案</b> →
選 <code>我的 iPhone</code> 或 iCloud Drive。
（跳過這步，VPN App 會找不到檔案。）</li>

<li><b>匯入到 App</b>
打開 OpenVPN Connect → 右上 <b>＋</b> → <b>Import Profile</b> → <b>File</b> →
在「檔案」瀏覽器找到那份 <code>.ovpn</code> → 點選。</li>

<li><b>確認並儲存</b>
顯示 <b>Imported Profile</b> 後按 <b>Add</b>。</li>

<li><b>連線</b>
在清單把該設定的開關打開 → 系統彈出
「OpenVPN Connect 想加入 VPN 配置」→ 按 <b>允許</b> → Face ID / Touch ID 確認。</li>

<li><b>確認已連上</b>
App 內顯示 <b>CONNECTED</b>，狀態列出現 <b>VPN</b> 圖示。</li>
</ol>

<h2>驗證</h2>
<p>用 Safari 搜尋 <code>what is my ip</code>，應顯示你屋企的對外 IP。</p>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>檔案在「檔案」App 找不到</td><td>回到第 3 步，一定要「儲存到檔案」</td></tr>
<tr><td>匯入後 App 內沒有出現</td><td>重開 OpenVPN Connect；仍不行就刪掉重新匯入</td></tr>
<tr><td>一直 timeout</td><td>換 <code>-tcp.ovpn</code>（走 8443/TCP）；公共 Wi-Fi 常封 UDP</td></tr>
<tr><td>連線後某些 App 用不到</td>
    <td>部分 App 不支援 VPN 下的 IPv6。請管理員確認 IPv6 設定或改用 WireGuard</td></tr>
</table>

<div class="warn">
<b>「低耗電模式」會斷線</b>
iOS 的低耗電模式會限制背景網絡。長期使用請到
「設定 → 電池」關閉低耗電模式，或在 VPN App 內開啟 «On Demand»（按需連線）。
</div>

<p><a href="android.html">Android 版本 →</a> · <a href="windows.html">Windows 版本 →</a></p>
"""

OVPN_WINDOWS = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">OpenVPN</a> / Windows</div>
<h1>OpenVPN · Windows</h1>
<p class="lead">用 OpenVPN GUI（社群版）匯入，需要系統管理員權限安裝虛擬網卡。</p>
{OVPN_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>安裝 OpenVPN GUI</b>
到 <a href="https://openvpn.net/community-downloads/" target="_blank" rel="noopener">
openvpn.net/community-downloads</a> 下載 <b>Windows 64-bit</b> 安裝檔。
安裝時全部預設即可 —— 它會順便裝好 TAP 虛擬網卡驅動。</li>

<li><b>把 .ovpn 放到 config 資料夾</b>
複製 <code>&lt;裝置名&gt;.ovpn</code> 到：
<pre>C:\\Program Files\\OpenVPN\\config\\</pre>
這一步需要管理員權限（會被要求「繼續」）。</li>

<li><b>啟動 OpenVPN GUI</b>
開始功能表搜尋 <b>OpenVPN GUI</b>，<b>右鍵 → 以系統管理員身分執行</b>。
（不以管理員執行會無法建立路由。）</li>

<li><b>連線</b>
右下角系統匣出現一個小鎖圖示 → <b>右鍵</b> → 選你的設定名稱 → <b>Connect</b>。</li>

<li><b>確認已連上</b>
圖示由灰變<b>綠</b>，滑鼠移上去會顯示已指派的虛擬 IP（<code>10.20.0.x</code>）。</li>
</ol>

<h2>驗證</h2>
<p>開命令提示字元：</p>
<pre>ipconfig</pre>
<p>應該看到一張 <b>TAP-Windows Adapter</b>，IPv4 為 <code>10.20.0.x</code>。
再用瀏覽器查 IP，應顯示屋企 IP。</p>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>系統匣沒有圖示</td><td>GUI 未啟動。到 <code>C:\\Program Files\\OpenVPN\\bin\\</code> 手動執行</td></tr>
<tr><td>右鍵選單沒有你的設定</td>
    <td>檔案不在 <code>config</code> 資料夾，或副檔名變成 <code>.ovpn.txt</code>（Windows 隱藏已知副檔名）</td></tr>
<tr><td>連線卡在 "Assigning IP"</td><td>防火牆／防毒攔了 TAP 網卡，先暫時關掉測試</td></tr>
<tr><td>一直 timeout</td><td>改 <code>-tcp.ovpn</code>（8443/TCP）</td></tr>
<tr><td>能連上但 DNS 不解析</td>
    <td>管理員推送的 DNS 是 <code>192.168.167.3</code>。若公司網絡封了它，會改用本地 DNS</td></tr>
</table>

<div class="warn">
<b>副檔名陷阱</b>
Windows 預設隱藏已知副檔名，你可能會看到 <code>My-PC.ovpn</code>
其實檔名是 <code>My-PC.ovpn.txt</code>。
在檔案總管「檢視」勾選<b>副檔名</b>再確認一次。
</div>

<p><a href="android.html">Android 版本 →</a> · <a href="ios.html">iOS 版本 →</a></p>
"""

# ───────────────────────── IPsec ─────────────────────────
IPSEC_COMMON = """
<div class="note">
<b>你需要的東西</b>
<code>&lt;裝置名&gt;.p12</code> 憑證包 ＋ <b>匯入密碼</b>（由管理員另行告知）。
<code>.p12</code> 內含你的憑證與私鑰，等同身份證，不要外流。
</div>

<h2>連線參數（設定時要對上）</h2>
<table>
<tr><th>項目</th><th>值</th><th>說明</th></tr>
<tr><td>伺服器位址</td><td><code>nicklam.duckdns.org</code></td><td>不可用 IP</td></tr>
<tr><td>遠端識別碼 / Remote ID</td><td><code>nicklam.duckdns.org</code></td>
    <td>必須與伺服器憑證的 SAN 一致</td></tr>
<tr><td>本機識別碼 / Local ID</td><td><b>你的裝置名</b></td>
    <td>必須與你的憑證 CN <b>完全一致</b>（大小寫、連字號）</td></tr>
<tr><td>認證方式</td><td>憑證（Certificate）</td><td>不需要帳號密碼</td></tr>
<tr><td>伺服器憑證 CN</td><td><code>HK3707-ipsec-server</code></td>
    <td>CA：<code>HK3707-IPsec-CA</code></td></tr>
<tr><td>協議</td><td>IKEv2</td><td>RSA 2048 · AES-GCM</td></tr>
</table>

<div class="warn">
<b>最常見的失敗原因</b>
「本機識別碼」與憑證 CN 不一致。伺服器只接受與憑證主體相符的識別碼。
如果你拿到 <code>My-Phone.p12</code>，識別碼就必須是
<code>My-Phone</code>，不能寫成 <code>my-phone</code>
或 <code>My Phone</code>。
</div>

<div class="note">
<b>關於「同時只能一台」</b>
這個節點允許同一裝置重新連線時取代舊連線。換網絡（Wi-Fi → 4G）時
若卡住，先手動斷開再連。
</div>
"""

IPSEC_ANDROID = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">IPsec</a> / Android</div>
<h1>IPsec IKEv2 · Android</h1>
<p class="lead">用系統內建 VPN 功能，不需安裝任何 App。需要先安裝 <code>.p12</code> 憑證。</p>
{IPSEC_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>把 .p12 傳到手機</b>
USB 複製到 <code>Download</code>，或用電郵寄給自己再下載到「檔案」。</li>

<li><b>安裝使用者憑證</b>
<pre>設定 → 安全性 → 更多安全性設定 → 加密與憑證 → 安裝憑證
→ <b>VPN 與應用程式使用者憑證</b></pre>
選 <code>&lt;裝置名&gt;.p12</code> → 輸入<b>匯入密碼</b> → 給它一個名字
（例如 <code>HK3707</code>）→ 確定。</li>

<li><b>新增 VPN</b>
<pre>設定 → 網路與網際網路 → VPN → 新增 VPN（＋）</pre>
<ul>
<li>名稱：<code>HK3707</code></li>
<li>類型：<b>IKEv2/IPSec RSA</b></li>
<li>伺服器位址：<code>nicklam.duckdns.org</code></li>
<li>IPSec 識別碼：<b>你的裝置名</b>（例：<code>My-Phone</code>）</li>
<li>使用者憑證：選剛剛安裝的那一個</li>
<li>CA 憑證 / 帳號密碼：<b>留空</b>（憑證認證已足夠）</li>
</ul>
按 <b>儲存</b>。</li>

<li><b>連線</b>
在 VPN 清單點 <code>HK3707</code> → 按 <b>連線</b> → 允許 VPN 連線請求。</li>

<li><b>確認已連上</b>
狀態列出現鑰匙或 VPN 圖示。</li>
</ol>

<h2>驗證</h2>
<p>瀏覽器查 <code>what is my ip</code>，應顯示屋企 IP。</p>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>設定裡找不到「安裝憑證」</td>
    <td>Android 12+ 路徑略有不同：<code>設定 → 安全性 → 加密與憑證</code>；
        部分廠商在 <code>設定 → 密碼與安全性</code></td></tr>
<tr><td>連線立即失敗</td><td>九成是「IPSec 識別碼」與憑證 CN 不符，逐字核對</td></tr>
<tr><td>一直「正在連線」</td><td>UDP 500/4500 被擋。換 Wi-Fi 或 4G 測試</td></tr>
<tr><td>裝了憑證但仍然選不到</td>
    <td>要裝成「<b>使用者</b>憑證」而不是「Wi-Fi 憑證」，兩者不同</td></tr>
</table>

<div class="warn">
<b>換網絡會斷</b>
這個伺服器停用了 MOBIKE（核心不支援），所以 Wi-Fi 轉 4G 時連線會中斷，
需要手動重連。這是已知限制，不是設定錯。
</div>

<p><a href="ios.html">iOS 版本 →</a> · <a href="windows.html">Windows 版本 →</a></p>
"""

IPSEC_IOS = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">IPsec</a> / iOS</div>
<h1>IPsec IKEv2 · iPhone / iPad</h1>
<p class="lead">用系統內建 VPN，不需安裝 App。AirDrop 傳 <code>.p12</code> 最方便。</p>
{IPSEC_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>把 .p12 傳到 iPhone</b>
用 <b>AirDrop</b> 從 Mac 傳送，或在「檔案」App 存好再分享。
建議也把 CA 憑證（<code>.crt</code>）一併傳過去，部分系統版本需要它。</li>

<li><b>安裝描述檔</b>
點擊 <code>.p12</code> → 系統提示「<b>已下載描述檔</b>」→ 打開
<code>設定</code> → 頂部會出現 <b>已下載描述檔</b> → 點入 → <b>安裝</b>。
輸入 <b>匯入密碼</b> → 安裝 → 輸入螢幕鎖密碼 → 再次「安裝」。</li>

<li><b>（如系統要求）信任 CA</b>
若曾安裝 CA 憑證：<code>設定 → 一般 → 關於本機 → 憑證信任設定</code> →
把該 CA 的開關打開。</li>

<li><b>新增 VPN 設定</b>
<pre>設定 → 一般 → VPN 與裝置管理 → VPN → 加入 VPN 設定
→ 類型：<b>IKEv2</b></pre>
<ul>
<li>描述：<code>HK3707</code></li>
<li>伺服器：<code>nicklam.duckdns.org</code></li>
<li>遠端識別碼：<code>nicklam.duckdns.org</code></li>
<li>本機識別碼：<b>你的裝置名</b>（例：<code>My-Phone</code>）</li>
<li>認證 → <b>憑證</b> → 選剛剛安裝的那一張</li>
<li>「使用者認證」不需要填帳號密碼</li>
</ul>
按右上 <b>完成</b>。</li>

<li><b>連線</b>
在 VPN 列表把 <code>HK3707</code> 的開關打開。</li>

<li><b>確認已連上</b>
狀態列出現 <b>VPN</b> 字樣。</li>
</ol>

<h2>驗證</h2>
<p>Safari 查 <code>what is my ip</code>，應顯示屋企 IP。</p>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>描述檔安裝後看不到憑證</td>
    <td>到 <code>設定 → 一般 → VPN 與裝置管理</code>，
        確認描述檔狀態是「已安裝」而非「已下載」</td></tr>
<tr><td>一直「正在連線」</td>
    <td>多數是 UDP 500/4500 被阻。換網絡測試；或改用 OpenVPN / WireGuard</td></tr>
<tr><td>「伺服器未回應」</td>
    <td>確認用網域名稱而非 IP；確認 DDNS 已更新</td></tr>
<tr><td>認證失敗</td><td>本機識別碼與憑證 CN 不符，逐字核對</td></tr>
</table>

<div class="warn">
<b>iOS 對憑證很嚴格</b>
「遠端識別碼」必須與伺服器憑證的 SAN（<code>nicklam.duckdns.org</code>）一致。
若你改了 DDNS 網域，這裡也要跟著改，否則會直接拒絕連線。
</div>

<p><a href="android.html">Android 版本 →</a> · <a href="windows.html">Windows 版本 →</a></p>
"""

IPSEC_WINDOWS = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">IPsec</a> / Windows</div>
<h1>IPsec IKEv2 · Windows</h1>
<p class="lead">雙擊兩個檔案，裝好，建立連線。全程約 3 分鐘。</p>
{IPSEC_COMMON}

<div class="danger">
<b>唯一要記住的事</b>
兩張憑證<b>都必須選「本機電腦 (Local Machine)」</b>，不可以選「目前使用者」。<br>
選錯的話，連線時報 <b>13806</b>，而且不會告訴你是哪一張錯。
</div>

<table>
<tr><th>檔案</th><th>雙擊後選</th><th>放進哪個存放區</th></tr>
<tr><td><code>HK3707-IPsec-CA.crt</code></td><td><b>本機電腦</b></td>
    <td><b>信任的根憑證授權單位</b></td></tr>
<tr><td><code>&lt;裝置名&gt;.p12</code></td><td><b>本機電腦</b></td>
    <td><b>個人</b></td></tr>
</table>

<h2>步驟</h2>
<ol class="steps">
<li><b>根憑證：雙擊 .crt 走完精靈</b>
<pre>雙擊 HK3707-IPsec-CA.crt
  → 安裝憑證
  → 存放位置：本機電腦
  → UAC 彈窗：是
  → 下一步
  → 將所有憑證放入以下的存放區（瀏覽）
  → 受信任的根憑證授權單位
  → 確定 → 下一步 → 完成 → 是</pre>
<b>不要</b>用「自動選擇憑證存放區」—— 它會把根憑證放錯地方。</li>

<li><b>客戶端憑證：雙擊 .p12 走完精靈</b>
<pre>雙擊 &lt;裝置名&gt;.p12
  → 存放位置：本機電腦
  → UAC 彈窗：是
  → 下一步
  → 輸入匯入密碼
  → 勾選「標記此金鑰為可匯出」
  → 下一步
  → 將所有憑證放入以下的存放區（瀏覽）
  → 個人
  → 確定 → 下一步 → 完成 → 是</pre>
同樣<b>不要</b>用「自動選擇」，指定 <b>個人</b> 就對了。</li>

<li><b>建立 VPN</b>
<pre>設定 → 網路與網際網路 → VPN → 新增 VPN 連線</pre>
<ul>
<li>提供者：<b>Windows (內建)</b></li>
<li>名稱：<code>HK3707</code></li>
<li>伺服器位址：<code>nicklam.duckdns.org</code></li>
<li>VPN 類型：<b>IKEv2</b></li>
<li>登入資訊類型：<b>憑證</b></li>
</ul>
儲存 → 連線。</li>

<li><b>確認連上</b>
<code>ipconfig</code> 會多一張介面，IPv4 在 <code>10.30.0.10</code> –
<code>10.30.0.250</code> 之內。再 <code>ping 10.30.0.1</code> 應該通。</li>
</ol>

<div class="warn">
<b>如果精靈沒有出現「存放位置」這一步</b>
正常情況下雙擊 <code>.crt</code> 或 <code>.p12</code> 都會先問「目前使用者 / 本機電腦」。
若你的系統直接跳到密碼頁或直接完成，代表它預設裝進了「目前使用者」——
這正是 13806 的成因。改用 <code>certlm.msc</code>：
左側 <b>個人</b>（或 <b>信任的根憑證授權單位</b>）→ 右鍵 →
<b>所有工作 ▸ 匯入</b> → 選檔案 → 選「將所有憑證放入以下的存放區」→ 完成。
</div>

<h2>30 秒驗證（建議做一次）</h2>
<p>PowerShell 貼上這兩行，兩邊都要有輸出才算裝對：</p>
<pre>Get-ChildItem Cert:\\LocalMachine\\My | Format-List Subject, HasPrivateKey
Get-ChildItem Cert:\\LocalMachine\\Root | Format-List Subject</pre>
<p>第一行：找到你的裝置名，且 <code>HasPrivateKey : True</code>。<br>
第二行：找到 <code>HK3707-IPsec-CA</code>。</p>
<p>看不到？那就是裝到「目前使用者」去了 —— 用上面的 <code>certlm.msc</code> 重裝。</p>

<h2>仍然報 13806</h2>
<p>憑證位置都對、也有私鑰，卻還是 13806，通常是 <b>EKU 不符</b>：
Windows 8 以後要求電腦憑證同時帶「用戶端驗證」與「伺服器驗證」兩個 EKU。
以系統管理員執行這行即可（只影響這一部機，可回滾）：</p>
<pre>REG ADD HKLM\\SYSTEM\\CurrentControlSet\\Services\\RasMan\\Parameters /v DisableIKENameEkuCheck /t REG_DWORD /d 0x1 /f</pre>

<h2>錯誤對照</h2>
<table>
<tr><th>錯誤</th><th>成因</th><th>處理</th></tr>
<tr><td><b>13806</b></td><td>憑證不在本機電腦／沒有私鑰／EKU 不符</td>
    <td>做上面兩段驗證</td></tr>
<tr><td><b>13801</b></td><td>CA 根憑證不受信任，或伺服器名稱與憑證不符</td>
    <td>重裝 CA 到信任的根；伺服器欄位用 <code>nicklam.duckdns.org</code></td></tr>
<tr><td><b>789</b></td><td>NAT 穿越失敗</td><td>換個網絡測試；或改用 OpenVPN</td></tr>
<tr><td><b>809</b></td><td>UDP 500/4500 被封</td><td>改用 OpenVPN TCP 8443</td></tr>
<tr><td><b>868</b></td><td>DNS 解析不到</td><td><code>nslookup nicklam.duckdns.org</code></td></tr>
</table>

<div class="ok">
<b>裝完記得刪掉 .p12</b>
裡面有你的私鑰。憑證已進 Windows 存放區，<code>Downloads</code> 那份刪掉。
</div>

<p><a href="android.html">Android 版本 →</a> · <a href="ios.html">iOS 版本 →</a></p>
"""

# ───────────────────────── WireGuard ─────────────────────────
WG_COMMON = """
<div class="note">
<b>你需要的檔案</b>
<code>&lt;裝置名&gt;.conf</code> —— 單一檔案，內含你的私鑰與伺服器公鑰。
這個檔案等同密碼，不要外流。
</div>

<h2>連線參數（供核對）</h2>
<table>
<tr><th>項目</th><th>值</th></tr>
<tr><td>端點</td><td><code>nicklam.duckdns.org:51820</code>（UDP）</td></tr>
<tr><td>隧道 IP</td><td><code>10.10.0.x</code></td></tr>
<tr><td>DNS</td><td><code>192.168.167.3</code></td></tr>
<tr><td>路由</td><td><code>0.0.0.0/0</code>（全部流量走 VPN）</td></tr>
<tr><td>加密</td><td>ChaCha20-Poly1305 · Curve25519</td></tr>
</table>
"""

WG_ANDROID = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">WireGuard</a> / Android</div>
<h1>WireGuard · Android</h1>
<p class="lead">最快、最省電的一種。官方 App 匯入 <code>.conf</code> 即可。</p>
{WG_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>安裝 WireGuard</b>
Google Play 搜尋 <b>WireGuard</b>，發佈者 <b>WireGuard Development Team</b>。</li>

<li><b>把 .conf 放到手機</b>
USB 複製到 <code>Download</code>，或電郵給自己。</li>

<li><b>匯入通道</b>
打開 App → 右下角 <b>＋</b> → <b>匯入檔案或 QR 碼</b> → <b>從檔案匯入</b> →
選 <code>&lt;裝置名&gt;.conf</code>。</li>

<li><b>命名</b>
App 會用檔名當通道名稱，可以改成你認得的名（例如 <code>HK3707</code>）→ <b>建立通道</b>。</li>

<li><b>連線</b>
在通道右邊把開關打開 → Android 詢問是否允許 VPN 連線 → <b>確定</b>。</li>

<li><b>確認已連上</b>
通道卡片顯示「<b>已連線</b>」，並出現<b>最後握手</b>時間（例如 2 秒前）。</li>
</ol>

<h2>驗證</h2>
<p>瀏覽器查 <code>what is my ip</code>，應顯示屋企 IP。
App 內的「傳送／接收」數字應該持續增加。</p>

<div class="ok">
<b>健康指標：「最後握手」</b>
正常使用時，握手時間會在 2 分鐘內重置。如果顯示「從未」或超過 3 分鐘，
代表連線已失效（WireGuard 沒有斷線封包，只能靠握手判斷）。
</div>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>「最後握手」一直是「從未」</td>
    <td>UDP 51820 不通。這個協議<b>只走 UDP，沒有 TCP 備援</b> → 改用 OpenVPN TCP 8443</td></tr>
<tr><td>連上但上不到網</td><td>確認 DNS 設定；或先切飛航模式再回來</td></tr>
<tr><td>一段時間後自己斷</td>
    <td>廠商省電策略殺了背景程序。設定電池為「無限制」</td></tr>
<tr><td>只在 Wi-Fi 通、4G 不通</td><td>電訊商可能封了非標準 UDP 端口</td></tr>
</table>

<div class="warn">
<b>WireGuard 沒有「斷線」這回事</b>
它是無連線協議，App 顯示的最後握手時間才是真相。
如果顯示已連線但上不到網，多數是握手已經失效。
</div>

<p><a href="ios.html">iOS 版本 →</a> · <a href="windows.html">Windows 版本 →</a></p>
"""

WG_IOS = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">WireGuard</a> / iOS</div>
<h1>WireGuard · iPhone / iPad</h1>
<p class="lead">官方 App，AirDrop 或「檔案」App 匯入 <code>.conf</code>。</p>
{WG_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>安裝 WireGuard</b>
App Store 搜尋 <b>WireGuard</b>，發佈者 <b>WireGuard Development Team</b>。</li>

<li><b>把 .conf 傳到 iPhone</b>
AirDrop 最方便；或存到「檔案」App。</li>

<li><b>匯入通道</b>
打開 WireGuard → 右上 <b>＋</b> → <b>從檔案或壓縮檔建立通道</b> →
在「檔案」瀏覽器選 <code>&lt;裝置名&gt;.conf</code>。</li>

<li><b>命名並儲存</b>
可改成 <code>HK3707</code> → <b>儲存</b>。</li>

<li><b>連線</b>
把通道開關打開 → 系統彈「WireGuard 想加入 VPN 配置」→ <b>允許</b> →
Face ID / Touch ID 確認。</li>

<li><b>確認已連上</b>
狀態列出現 <b>VPN</b>，通道旁顯示<b>最後握手</b>時間。</li>
</ol>

<h2>驗證</h2>
<p>Safari 查 <code>what is my ip</code>，應顯示屋企 IP。</p>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>揀不到 .conf 檔</td><td>檔案要存在「檔案」App 內（iCloud 或我的 iPhone）</td></tr>
<tr><td>最後握手一直是「從未」</td><td>UDP 51820 不通 → 改用 OpenVPN TCP 8443</td></tr>
<tr><td>切換 Wi-Fi / 4G 後失效</td><td>關掉再開通道開關，強制重新握手</td></tr>
</table>

<div class="note">
<b>「按需連線」（On Demand）</b>
在通道設定內可以開啟，讓手機在指定網絡下自動連線，適合長期使用。
不要在公共 Wi-Fi 上設定「所有網絡自動連線」，否則可能連到不該連的網絡。
</div>

<p><a href="android.html">Android 版本 →</a> · <a href="windows.html">Windows 版本 →</a></p>
"""

WG_WINDOWS = f"""
<div class="crumb"><a href="../index.html">首頁</a> / <a href="../index.html">WireGuard</a> / Windows</div>
<h1>WireGuard · Windows</h1>
<p class="lead">三個平台中最簡單的一個：裝好、匯入、啟用，三步完成。</p>
{WG_COMMON}

<h2>步驟</h2>
<ol class="steps">
<li><b>下載並安裝</b>
到 <a href="https://www.wireguard.com/install/" target="_blank" rel="noopener">
wireguard.com/install</a> 下載 Windows 安裝檔並執行。
安裝過程需要管理員權限（會安裝一張虛擬網卡）。</li>

<li><b>匯入通道</b>
打開 WireGuard → 左下角 <b>新增通道</b> → <b>從檔案匯入</b> →
選 <code>&lt;裝置名&gt;.conf</code>。</li>

<li><b>啟用</b>
在清單選中該通道 → 按 <b>啟用</b>（或雙擊）。</li>

<li><b>確認已連上</b>
通道列會變<b>綠色</b>，右側顯示傳送／接收位元組數，
並出現「最新握手」時間。</li>
</ol>

<h2>驗證</h2>
<pre>ipconfig</pre>
<p>會多出一張 <b>WireGuard Tunnel</b> 網卡，IPv4 為 <code>10.10.0.x</code>。
瀏覽器查 IP 應顯示屋企 IP。</p>

<h2>連不上怎麼辦</h2>
<table>
<tr><th>現象</th><th>處理</th></tr>
<tr><td>啟用後變黃色／沒有握手</td><td>UDP 51820 被阻 → 改用 OpenVPN TCP 8443</td></tr>
<tr><td>提示「無法建立網路介面」</td><td>需要管理員權限，右鍵以系統管理員執行</td></tr>
<tr><td>能用但速度慢</td><td>檢查是否有其他 VPN 或虛擬網卡衝突</td></tr>
<tr><td>公司電腦裝不到</td><td>需要系統管理員權限安裝驅動，改用 OpenVPN（免驅動安裝權限較低）</td></tr>
</table>

<div class="ok">
<b>建議</b>
Windows 上 WireGuard 是三者中最穩定的選擇 —— 沒有憑證存放位置的問題，
沒有 IKEv2 的錯誤代碼迷宮，裝完就能用。
</div>

<p><a href="android.html">Android 版本 →</a> · <a href="ios.html">iOS 版本 →</a></p>
"""

FAQ = f"""
<div class="crumb"><a href="index.html">首頁</a> / 常見問題</div>
<h1>常見問題</h1>

<h2>三個協議怎麼選？</h2>
<table>
<tr><th></th><th>WireGuard</th><th>OpenVPN</th><th>IPsec IKEv2</th></tr>
<tr><td>速度</td><td>★★★★★</td><td>★★★☆☆</td><td>★★★★☆</td></tr>
<tr><td>省電（手機）</td><td>★★★★★</td><td>★★★☆☆</td><td>★★★★☆</td></tr>
<tr><td>穿透防火牆</td><td>★★☆☆☆<br><small>只有 UDP</small></td>
    <td>★★★★★<br><small>可走 TCP 8443</small></td><td>★★★☆☆</td></tr>
<tr><td>需要裝 App</td><td>要</td><td>要</td><td><b>不用（系統內建）</b></td></tr>
<tr><td>設定難度</td><td>最簡單</td><td>簡單</td><td>中等（憑證）</td></tr>
</table>

<div class="ok">
<b>結論</b>
日常用 <b>WireGuard</b>；被擋時換 <b>OpenVPN TCP 8443</b>；
不想裝 App 用 <b>IPsec</b>。
</div>

<h2>連不上，怎麼排查？</h2>
<ol class="steps">
<li><b>先確認裝置本身能上網</b>
關掉 VPN，確認 Wi-Fi 或 4G 正常。這一步能排除一半問題。</li>

<li><b>確認用網域名稱，不是 IP</b>
必須是 <code>nicklam.duckdns.org</code>。用 IP 會因憑證名稱不符而失敗，
而且家用 IP 會變。</li>

<li><b>確認端口沒被擋</b>
<ul>
<li>WireGuard：<b>51820/udp</b></li>
<li>OpenVPN：<b>1194/udp</b>，備援 <b>8443/tcp</b></li>
<li>IPsec：<b>500/udp</b> ＋ <b>4500/udp</b></li>
</ul>
酒店、學校、公司常封 UDP。這時只有 <b>OpenVPN TCP 8443</b> 有機會通過。</li>

<li><b>確認憑證沒有過期或被撤銷</b>
IPsec 與 OpenVPN 都需要有效憑證。若你換過手機或曾要求撤銷，需要重新簽發。</li>

<li><b>換一種協議測試</b>
如果 WireGuard 不通但 OpenVPN TCP 通，問題在網絡封鎖而不是設定。</li>
</ol>

<h2>連上了但上不到網</h2>
<table>
<tr><th>可能原因</th><th>處理</th></tr>
<tr><td>DNS 沒生效</td><td>斷開重連；或手動把 DNS 設為 <code>192.168.167.3</code></td></tr>
<tr><td>IPv6 衝突</td><td>部分網絡下 IPv6 優先會導致失敗，暫時關閉裝置的 IPv6</td></tr>
<tr><td>存取權限設成「僅內網」</td><td>請管理員改成「僅外網」或「全部」</td></tr>
<tr><td>路由未生效</td><td>裝置上其他 VPN 或防火牆軟件干擾，先全部關掉</td></tr>
</table>

<h2>連上了但進不到屋企的 NAS / 電腦</h2>
<p>這是<b>伺服器端的存取政策</b>，不是你的設定問題。每個裝置可以設成：</p>
<table>
<tr><th>政策</th><th>能上網</th><th>能進內網</th></tr>
<tr><td>全部</td><td>可以</td><td>可以</td></tr>
<tr><td>僅外網</td><td>可以</td><td>不可以</td></tr>
<tr><td>僅內網</td><td>不可以</td><td>可以（含白名單例外）</td></tr>
</table>
<p>需要調整請找管理員，說出你的裝置名即可。</p>

<h2>可以同時連幾部裝置？</h2>
<p>每個裝置有獨立憑證／金鑰，數量由管理員控制。同一個裝置重新連線時，
舊連線會被取代（不會有兩條並存）。</p>

<h2>會不會被記錄我看了什麼？</h2>
<p>伺服器記錄的是<b>連線事件</b>：哪個裝置、什麼時間、來源 IP、上下載位元組數。
<b>不記錄</b>你瀏覽的網站內容或 DNS 查詢明細（除了故障排查時的臨時日誌）。</p>
<p>但請注意：VPN 只加密「你的裝置 → 屋企路由器」這一段，
離開屋企路由器之後的流量跟平常上網一樣。</p>

<h2>裝置遺失或被盜</h2>
<ol class="steps">
<li><b>立即通知管理員撤銷該裝置</b>
說出裝置名，管理員會在伺服器撤銷憑證或刪除金鑰。</li>

<li><b>不要只刪 App</b>
刪 App 不會令檔案內的私鑰失效。必須在伺服器端撤銷。</li>

<li><b>之後重新簽發</b>
如果裝置找回來，可以重新簽發一組新的憑證。</li>
</ol>

<h2>換了手機 / 重裝系統</h2>
<p>裝置名要沿用原本的（例如 <code>My-Phone</code>），
或請管理員用新名字簽發。IPsec 的憑證 CN 必須與你在手機上填的
「本機識別碼」一致。</p>

<h2>為什麼慢？</h2>
<ul>
<li><b>上傳頻寬</b>：家用寬頻的上載通常遠低於下載，VPN 上載會受限</li>
<li><b>物理距離</b>：你離屋企越遠，延遲越高</li>
<li><b>協議</b>：WireGuard 最快；OpenVPN 走 TCP 會比 UDP 慢</li>
<li><b>轉碼／加密</b>：舊裝置的 CPU 可能成為瓶頸</li>
</ul>
"""

PAGES = {
    "index.html": ("首頁", "VPN 設定指南 —— OpenVPN / IPsec / WireGuard 在 Android、iOS、Windows 的完整設定教學", INDEX),
    "prereq.html": ("事前準備", "取得設定檔、確認裝置名、傳檔案到裝置", PREREQ),
    "openvpn/android.html": ("OpenVPN · Android", "OpenVPN Connect 匯入 .ovpn，Android 逐步教學", OVPN_ANDROID),
    "openvpn/ios.html": ("OpenVPN · iOS", "OpenVPN Connect 匯入 .ovpn，iPhone / iPad 逐步教學", OVPN_IOS),
    "openvpn/windows.html": ("OpenVPN · Windows", "OpenVPN GUI 匯入 .ovpn，Windows 逐步教學", OVPN_WINDOWS),
    "ipsec/android.html": ("IPsec · Android", "Android 內建 IKEv2 設定，安裝 .p12 憑證", IPSEC_ANDROID),
    "ipsec/ios.html": ("IPsec · iOS", "iOS 內建 IKEv2 設定，安裝 .p12 描述檔", IPSEC_IOS),
    "ipsec/windows.html": ("IPsec · Windows", "Windows 內建 IKEv2，憑證安裝與錯誤代碼對照", IPSEC_WINDOWS),
    "wireguard/android.html": ("WireGuard · Android", "WireGuard 官方 App 匯入 .conf", WG_ANDROID),
    "wireguard/ios.html": ("WireGuard · iOS", "WireGuard 官方 App 匯入 .conf", WG_IOS),
    "wireguard/windows.html": ("WireGuard · Windows", "WireGuard for Windows 匯入 .conf", WG_WINDOWS),
    "faq.html": ("常見問題", "協議比較、疑難排查、裝置遺失處理", FAQ),
}
