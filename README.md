# Nick VPN 設定指南

針對私人節點 `nicklam.duckdns.org` 的三協議 × 三平台設定教學。

**網址：** https://nicklam1994.github.io/

## 內容

| | Android | iOS | Windows |
|---|---|---|---|
| OpenVPN | ✓ | ✓ | ✓ |
| IPsec IKEv2 | ✓ | ✓ | ✓ |
| WireGuard | ✓ | ✓ | ✓ |

另含「事前準備」與「常見問題」。

## 編輯方式

內容全部在 `tools/content.py`，伺服器參數在 `tools/build.py` 的 `SITE` 常數。

```sh
python3 tools/build.py     # 重新生成 HTML
```

輸出直接寫到專案根目錄，GitHub Pages 直接服務，沒有 Jekyll 建置步驟。

## 安全

本倉庫**不包含**任何私鑰、憑證、PSK 或匯入密碼。
`&lt;裝置名&gt;.ovpn` / `.p12` / `.conf` 一律由管理員私下發放。
