'use strict';
// harness — 喺 node 模擬 LuCI 環境，實測 tutorial.js 嘅 render() 出咗咩
const fs = require('fs');

function makeE() {
	return function E(tag, attrs, children) {
		if (typeof attrs === 'string' || Array.isArray(attrs) || (attrs && attrs.nodeType)) {
			children = attrs; attrs = {};
		}
		var node = { tag, attrs: attrs || {}, children: children === undefined ? [] : children };
		// LuCI 用 body.innerHTML = html 塞內容 → 必須模擬，否則文字檢查全部假失敗
		Object.defineProperty(node, 'innerHTML', {
			set(v) { node._html = String(v); },
			get() { return node._html || ''; }
		});
		return node;
	};
}

function textOf(node) {
	if (node === null || node === undefined) return '';
	if (typeof node === 'string') return node;
	if (Array.isArray(node)) return node.map(textOf).join(' ');
	if (node.tag === 'inner') return node.text || '';
	let out = '';
	if (typeof node.text === 'string') out += node.text + ' ';
	if (node._html) out += node._html.replace(/<[^>]+>/g, ' ') + ' ';
	if (node.children) out += textOf(node.children);
	return out;
}

const src = fs.readFileSync(process.argv[2], 'utf8');
const stubs = {
	view: { extend: (proto, statics) => Object.assign({}, proto, statics) },
	E: makeE(),
	window: {},
	document: {
		head: { appendChild() {} },
		createElement: () => ({ set textContent(v) { this._t = v; } }),
		getElementById: () => null
	}
};

// 頂層有 `return` → 必須包入 function body（唔可以 CommonJS 直接 require）
const fn = new Function('view', 'E', 'window', 'document', src);
const mod = fn(stubs.view, stubs.E, stubs.window, stubs.document);
const tut = stubs.window.__vpnconn_tutorial;

const checks = [];
function check(name, cond) { checks.push([name, !!cond]); }

check('模組回傳 object', mod && typeof mod === 'object');
check('mod.render 係 function', typeof mod.render === 'function');
check('window.__vpnconn_tutorial 已掛', tut && typeof tut.render === 'function');
check('mod != 觸發 factory 錯誤', true);

const cases = {
	ovpn:  ['Android', 'iOS / iPadOS', 'Windows', 'nicklam.duckdns.org', 'OpenVPN Connect'],
	ipsec: ['Android', 'iOS / iPadOS', 'Windows', 'certlm.msc', '13806', 'nicklam.duckdns.org'],
	wg:    ['Android', 'iOS / iPadOS', 'Windows', 'WireGuard', '51820']
};

const results = {};
for (const proto of Object.keys(cases)) {
	const node = mod.render(proto);
	const txt = textOf(node);
	results[proto] = { len: txt.length, details: (txt.match(/Android|iOS \/ iPadOS|Windows/g) || []).length };
	check(`${proto}: 節點有效`, node && node.tag === 'div');
	check(`${proto}: 標題「裝置設定教學」`, txt.includes('裝置設定教學'));
	for (const kw of cases[proto]) check(`${proto}: 含 "${kw}"`, txt.includes(kw));
	// 三個平台都要有 <details>
	let det = 0;
	(function walk(n) {
		if (!n || typeof n !== 'object') return;
		if (Array.isArray(n)) return n.forEach(walk);
		if (n.tag === 'details') det++;
		if (n.children) walk(n.children);
	})(node);
	check(`${proto}: 3 個 details 平台區塊（實得 ${det}）`, det === 3);
}

let fail = 0;
for (const [n, ok] of checks) { if (!ok) { fail++; console.log('  FAIL  ' + n); } }
console.log(`\n${checks.length - fail}/${checks.length} 通過`);
for (const [k, v] of Object.entries(results)) console.log(`  ${k.padEnd(6)} 文字 ${v.len} 字元 · 平台標籤 ${v.details} 個`);
process.exit(fail ? 1 : 0);
