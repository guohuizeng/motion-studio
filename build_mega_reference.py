# -*- coding: utf-8 -*-
"""扩充版 AI 动效参考手册：图鉴 133 + 纯CSS 24 + 炫酷扩展 N 条。"""
import re, json, base64, os, html
from cool_items import get_items as get_cool_items
from cool_items2 import get_items as get_cool_items2
from cool_items3 import get_items as get_cool_items3

ROOT = r"C:/Users/34586/.workbuddy/skills/ui-motion-library"
SNIP = os.path.join(ROOT, "snippets")
CATALOG = os.path.join(ROOT, "references", "catalog.md")
LOADING = r"D:/workbuddy/2026-12-18-11-35-28/css-loading-animations.html"
OUT = r"D:/workbuddy/2026-12-18-11-35-28/ui-motion-mega-reference.html"

CAT_NAME = {
    "01-buttons": ("按钮", "Buttons", "#6c8cff"),
    "02-modals": ("弹窗浮层", "Modals", "#c084fc"),
    "03-motion": ("动效", "Motion", "#38bdf8"),
    "04-forms": ("表单", "Forms", "#34d399"),
    "05-loading": ("加载", "Loading", "#fbbf24"),
    "06-cards": ("卡片", "Cards", "#fb7185"),
    "07-purecss": ("纯CSS扩展", "Pure CSS Extras", "#f472b6"),
    "08-text": ("文字特效", "Text Effects", "#f472b6"),
    "09-hover": ("悬停交互", "Hover & Micro", "#a78bfa"),
    "10-particle": ("粒子特效", "Particles", "#22d3ee"),
    "11-3d": ("3D 变换", "3D Transforms", "#60a5fa"),
    "12-glitch": ("故障艺术", "Glitch Art", "#f87171"),
    "13-transition": ("转场过渡", "Transitions", "#34d399"),
    "14-scroll": ("滚动动效", "Scroll Motion", "#fbbf24"),
    "15-geometric": ("几何图形", "Geometric", "#c084fc"),
    "16-feedback": ("反馈动效", "Feedback & Delight", "#fb7185"),
    "17-cursor": ("光标特效", "Cursor FX", "#38bdf8"),
    "18-background": ("背景动效", "Background FX", "#818cf8"),
    "19-data": ("数据动效", "Data Motion", "#4ade80"),
    "20-svg": ("SVG 动效", "SVG Motion", "#2dd4bf"),
    "21-interact": ("高级交互", "Advanced Interactions", "#f472b6"),
    "22-glass": ("玻璃拟态", "Glassmorphism", "#a5b4fc"),
    "23-trend": ("2026 新潮", "Trending 2026", "#22d3ee"),
    "24-canvas": ("Canvas 特效", "Canvas Effects", "#38bdf8"),
    "25-physics": ("物理动效", "Physics Motion", "#fbbf24"),
    "26-depth": ("景深视差", "Depth & Parallax", "#818cf8"),
    "27-transform": ("形变过渡", "Morph & Transform", "#c084fc"),
    "28-typo": ("实验字体", "Experimental Type", "#fb7185"),
    "29-nature": ("自然模拟", "Nature Sim", "#4ade80"),
    "30-ux": ("UX 微交互", "UX Micro", "#2dd4bf"),
    "31-audio": ("音频律动", "Audio Motion", "#22d3ee"),
    "32-chart": ("图表动画", "Chart Motion", "#4ade80"),
    "33-game": ("游戏化", "Game UI", "#fbbf24"),
    "34-commerce": ("电商营销", "Commerce", "#fb7185"),
    "35-weather": ("天气环境", "Weather & Ambient", "#60a5fa"),
    "36-terminal": ("终端代码", "Terminal & Code", "#34d399"),
    "37-social": ("社交动态", "Social", "#c084fc"),
    "38-map": ("地图轨迹", "Map & Route", "#38bdf8"),
    "39-draw": ("手绘线条", "Hand-drawn", "#f472b6"),
    "40-festive": ("节日氛围", "Festive", "#f87171"),
}

items = []

# ---------- 数据源 A：技能图鉴 133 片段 ----------
with open(CATALOG, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 7 or parts[0] in ("编号", "---") or not re.match(r"^\d\d-", parts[0]):
            continue
        ident, scene, name, en, desc, params, filecol = parts[:7]
        cat = ident.split("/")[0]
        fpath = os.path.join(ROOT, filecol.replace("/", os.sep))
        with open(fpath, encoding="utf-8") as sf:
            raw = sf.read()
        items.append({
            "id": ident, "cat": cat, "scene": scene, "name": name, "en": en,
            "desc": desc, "params": params, "kind": "skill",
            "code": raw, "src": filecol,
        })

# ---------- 数据源 B：css-loading-animations.html 的 24 个纯 CSS 扩展 ----------
with open(LOADING, encoding="utf-8") as f:
    lh = f.read()

style_map = {}
for m in re.finditer(r'<style id="css-([^"]+)">(.*?)</style>', lh, re.S):
    style_map[m.group(1)] = m.group(2).strip()

card_re = re.compile(
    r'<div class="card" data-cat="([^"]+)" data-src="([^"]+)">.*?'
    r'<div class="preview">(.*?)</div>.*?'
    r'<h3>(.*?)</h3><p class="desc">(.*?)</p>.*?'
    r'data-anim="([^"]+)"', re.S)

extra_n = 0
for m in card_re.finditer(lh):
    cat_raw, src, preview_html, name_html, desc, key = m.groups()
    if src != "extra":
        continue
    name = re.sub(r'<[^>]+>', '', name_html).strip()
    css = style_map.get(key, "")
    preview = preview_html.strip()
    full_html = (
        '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
        '<title>' + html.escape(name) + '</title><style>\n'
        'html,body{margin:0;height:100%;background:#121622;display:grid;place-items:center}\n'
        ':root{--accent:#6c63ff;--gold:#e879f9}\n'
        + css + '\n</style></head><body>\n' + preview + '\n</body></html>'
    )
    items.append({
        "id": "07-purecss/" + key, "cat": "07-purecss",
        "scene": "纯 CSS 扩展", "name": name, "en": key,
        "desc": desc.strip(), "params": "", "kind": "extra",
        "code": full_html, "src": "扩展（纯 CSS）",
    })
    extra_n += 1

# ---------- 数据源 C：炫酷扩展（外部数据文件） ----------
def mk(cat, key, name, en, desc, params, body, css, js=""):
    script = "\n<script>\n" + js + "\n</script>" if js.strip() else ""
    ident = cat + "/" + key
    code = (
        '<!doctype html><html lang="zh-CN" data-theme="dark"><head><meta charset="utf-8">'
        '<title>' + html.escape(name) + '</title><style>\n'
        'html,body{margin:0;height:100%;width:100%;background:#121622;display:flex;align-items:center;justify-content:center;overflow:hidden;'
        'color:#e7eaf2;font-family:system-ui,"Microsoft YaHei",sans-serif}\n'
        ':root{--accent:#7c8cff;--gold:#e879f9;--cyan:#22d3ee;--ok:#34d399;--bg:#121622}\n'
        '*,*::before,*::after{box-sizing:border-box}\n'
        '@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}\n'
        + css + '\n</style></head><body>\n' + body + '\n' + script + '\n</body></html>'
    )
    items.append({
        "id": ident, "cat": cat,
        "scene": CAT_NAME[cat][0] + "·炫酷扩展", "name": name, "en": en,
        "desc": desc, "params": params, "kind": "cool",
        "code": code, "src": "炫酷扩展",
    })

cool_n = len(items)
get_cool_items(mk)
get_cool_items2(mk)
get_cool_items3(mk)
cool_n = len(items) - cool_n

print("图鉴:", len(items) - extra_n - cool_n, "纯CSS:", extra_n, "炫酷扩展:", cool_n, "合计:", len(items))

data = {
    "items": items,
    "cats": [{"key": k, "name": v[0], "en": v[1], "color": v[2]} for k, v in CAT_NAME.items()],
}

TEMPLATE = r'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI 动效 AI 参考手册 · __COUNT__ 种</title>
<style>
:root{--bg:#0e1015;--bg2:#141720;--card:#1a1e28;--card2:#202532;--line:#2b3140;--line2:#384052;--tx:#e7eaf2;--tx2:#a2a9bd;--tx3:#6f778c;--accent:#7c8cff;--ok:#34d399;--radius:14px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--tx);font:14px/1.6 "PingFang SC","Microsoft YaHei",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
button,input{font:inherit;color:inherit}a{color:#8fa0ff}
.wrap{max-width:1500px;margin:0 auto;padding:0 28px 80px}
header.top{position:sticky;top:0;z-index:50;background:rgba(14,16,21,.94);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.top-inner{max-width:1500px;margin:0 auto;padding:14px 28px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:11px;margin-right:auto}
.logo{width:36px;height:36px;border-radius:9px;background:linear-gradient(135deg,#7c8cff,#c084fc);display:grid;place-items:center;font-weight:700;color:#fff}
.brand h1{font-size:16px;margin:0;font-weight:600}.brand p{margin:1px 0 0;font-size:11.5px;color:var(--tx2)}
.tools{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.search input{width:200px;background:var(--card);border:1px solid var(--line);border-radius:9px;padding:8px 12px;outline:none}
.search input:focus{border-color:var(--accent)}
.btn{background:var(--card);border:1px solid var(--line);border-radius:9px;padding:8px 12px;cursor:pointer;font-size:12.5px;transition:.18s}
.btn:hover{background:var(--card2);border-color:var(--line2)}
.btn.pri{background:#26304a;border-color:var(--accent);color:#dfe3ff}
.stat{font-size:12px;color:var(--tx2);white-space:nowrap}
.chips{max-width:1500px;margin:0 auto;padding:0 28px 12px;display:flex;gap:7px;flex-wrap:wrap}
.chip{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:5px 12px;font-size:12px;cursor:pointer;display:flex;align-items:center;gap:6px;transition:.18s}
.chip:hover{border-color:var(--line2)}.chip.active{background:var(--accent);border-color:var(--accent);color:#0e1015;font-weight:600}
.dot{width:7px;height:7px;border-radius:50%}
.guide{background:linear-gradient(135deg,#1a2136,#1a1e28);border:1px solid #384052;border-radius:var(--radius);padding:18px 22px;margin:22px 0 8px}
.guide h2{font-size:14px;margin:0 0 8px;color:#aab6ff}
.guide p{font-size:12.5px;color:var(--tx2);margin:0 0 10px}
.guide code{background:#0e1015;padding:1px 6px;border-radius:4px;color:#8fe3c0;font:11.5px ui-monospace,monospace}
.guide .flow{display:flex;gap:8px;flex-wrap:wrap}
.guide .flow span{background:var(--card2);border:1px solid var(--line);border-radius:8px;padding:6px 11px;font-size:12px;color:var(--tx2)}
section.group{margin-top:30px;scroll-margin-top:120px}
.group-head{display:flex;align-items:center;gap:11px;padding-bottom:12px;border-bottom:1px solid var(--line);margin-bottom:16px}
.group-ico{width:32px;height:32px;border-radius:8px;display:grid;place-items:center;font-weight:700;color:#0e1015}
.group-head h2{font-size:17px;margin:0;font-weight:600}.group-head .en{color:var(--tx3);font-size:12px;margin-left:3px}
.group-head .cnt{margin-left:auto;font-size:12px;color:var(--tx2);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px 11px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;display:flex;flex-direction:column}
.card:hover{border-color:var(--line2)}
.prev{height:190px;background:#0a0c11;position:relative;border-bottom:1px solid var(--line);overflow:hidden}
.prev iframe{position:relative;z-index:1;width:100%;height:100%;border:0;display:block;background:#121622}
.prev .ph{position:absolute;inset:0;display:grid;place-items:center;color:var(--tx3);font-size:12px;pointer-events:none}
.info{padding:13px 15px 10px;flex:1}
.meta{display:flex;align-items:center;gap:7px;margin-bottom:6px;flex-wrap:wrap}
.num{font:11px ui-monospace,Consolas,monospace;color:var(--tx3)}
.scene{font-size:11px;color:var(--tx2);background:var(--card2);border-radius:5px;padding:2px 7px}
.kind{font-size:10px;border-radius:5px;padding:2px 7px;border:1px solid var(--line2);color:var(--tx3)}
.kind.extra{border-color:#c084fc;color:#d8b4fe}
.kind.cool{border-color:#22d3ee;color:#67e8f9}
.info h3{font-size:14.5px;margin:0 0 2px;font-weight:600}
.info h3 small{font-size:11.5px;color:var(--tx3);font-weight:400;margin-left:6px}
.desc{font-size:12.5px;color:var(--tx2);margin:6px 0 0;line-height:1.55}
.params{font:11px ui-monospace,Consolas,monospace;color:#8fa0ff;margin:7px 0 0}
.cfoot{padding:0 15px 13px;display:flex;gap:7px;flex-wrap:wrap}
.mini{background:var(--card2);border:1px solid var(--line);border-radius:8px;padding:7px 10px;cursor:pointer;font-size:12px;transition:.18s;flex:1;white-space:nowrap}
.mini:hover{border-color:var(--accent);color:#dfe3ff}
.mini.ai{border-color:#3a4a6b;color:#aab6ff}
.mini.done{border-color:var(--ok);color:#86efac}
.codewrap{border-top:1px solid var(--line)}
.codewrap summary{padding:9px 15px;cursor:pointer;font-size:12px;color:var(--tx2);background:var(--bg2);list-style:none;display:flex;align-items:center;gap:7px}
.codewrap summary::-webkit-details-marker{display:none}
.codewrap summary::before{content:"▸";color:var(--tx3)}
.codewrap[open] summary::before{content:"▾"}
.codewrap pre{margin:0;padding:13px 15px;max-height:320px;overflow:auto;background:#0a0c11;font:11.5px/1.6 ui-monospace,Consolas,monospace;color:#b9c2d6;white-space:pre-wrap;word-break:break-word}
.hidden{display:none!important}.none{padding:50px;text-align:center;color:var(--tx3)}
.toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%) translateY(16px);background:#26304a;border:1px solid var(--accent);padding:10px 18px;border-radius:10px;font-size:13px;opacity:0;pointer-events:none;transition:.25s;z-index:99}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
.card.selected{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent)}
.mini.pick.on{border-color:var(--ok);color:#86efac}
.fab{position:fixed;right:22px;bottom:22px;z-index:60;background:linear-gradient(135deg,#7c8cff,#c084fc);border:0;border-radius:999px;padding:13px 22px;font-size:13.5px;font-weight:600;color:#fff;cursor:pointer;box-shadow:0 8px 28px rgba(124,140,255,.4);transition:.2s;display:flex;align-items:center;gap:8px}
.fab:hover{transform:translateY(-2px)}
.fab .cnt{background:rgba(255,255,255,.28);border-radius:999px;padding:1px 9px;font-size:12px}
#mask{position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:65;opacity:0;pointer-events:none;transition:.25s}
#mask.show{opacity:1;pointer-events:auto}
.drawer{position:fixed;top:0;right:-440px;width:420px;max-width:94vw;height:100vh;background:var(--bg2);border-left:1px solid var(--line2);z-index:70;transition:right .28s ease;display:flex;flex-direction:column}
.drawer.open{right:0}
.dhead{display:flex;align-items:center;justify-content:space-between;padding:16px 18px;border-bottom:1px solid var(--line)}
.dhead h3{margin:0;font-size:15px}
.dbody{padding:16px 18px;overflow:auto;flex:1;display:flex;flex-direction:column;gap:12px}
.dhint{font-size:12px;color:var(--tx2);margin:0;line-height:1.6}
.dlabel{font-size:12.5px;color:var(--tx2)}
#need{width:100%;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;color:var(--tx);resize:vertical;outline:none;font-size:13px}
#need:focus{border-color:var(--accent)}
#selList{display:flex;flex-direction:column;gap:8px}
.selitem{display:flex;align-items:center;justify-content:space-between;gap:8px;background:var(--card);border:1px solid var(--line);border-radius:9px;padding:8px 11px}
.selitem b{font-size:12.5px;display:block}
.selitem small{color:var(--tx3);font-size:11px}
.selitem .rm{background:transparent;border:1px solid var(--line);border-radius:7px;padding:4px 9px;font-size:11px;color:var(--tx3);cursor:pointer;flex-shrink:0}
.selitem .rm:hover{border-color:#f87171;color:#f87171}
.dempty{color:var(--tx3);font-size:12.5px;text-align:center;padding:14px 0;margin:0}
.btn.big{width:100%;padding:11px;font-size:13.5px;justify-content:center}
.modal{position:fixed;inset:0;z-index:80;display:none;align-items:center;justify-content:center;background:rgba(0,0,0,.55)}
.modal.show{display:flex}
.mbox{width:min(920px,94vw);max-height:88vh;display:flex;flex-direction:column;background:var(--bg2);border:1px solid var(--line2);border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.mbox header{padding:13px 18px;display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--line);flex-shrink:0}
.mbox header h3{margin:0;font-size:14px;margin-right:auto}
.mbox pre{margin:0;padding:16px 18px;overflow:auto;font:12px/1.65 ui-monospace,Consolas,monospace;color:#b9c2d6;white-space:pre-wrap;word-break:break-word;flex:1}
@media(max-width:640px){.wrap,.top-inner,.chips{padding-left:14px;padding-right:14px}.search input{width:150px}.grid{grid-template-columns:1fr}.drawer{width:100vw;right:-100vw}}
</style></head><body>
<header class="top"><div class="top-inner">
  <div class="brand"><div class="logo">AI</div><div><h1>UI 动效 AI 参考手册 · 扩充版</h1><p>__COUNT__ 种 · __CATCOUNT__ 大分类 · 每条含完整可复制代码与 AI 提示词</p></div></div>
  <div class="tools">
    <div class="search"><input id="q" placeholder="搜索名称 / 描述 / 编号…"></div>
    <button class="btn" id="typToggle">仅图鉴 / 全部</button>
    <button class="btn pri" id="exportMd">导出 Markdown</button>
    <button class="btn" id="exportJson">导出 JSON</button>
    <span class="stat" id="stat"></span>
  </div>
</div><div class="chips" id="chips"></div></header>
<div class="wrap">
  <div class="guide">
    <h2>给 AI 看的阅读指引</h2>
    <p>本页收录 <code>__COUNT__</code> 种界面动效，按 <code>__CATCOUNT__</code> 类分组：既有图鉴里的基础交互（按钮 / 弹窗 / 表单 / 加载 / 卡片），也有抖音和前端圈常见的炫酷效果（文字特效 / 粒子 / 3D / 故障艺术 / 光标拖尾 / 礼花反馈等）。每张卡片是一段可独立运行的实现，点「查看完整代码」展开<b>完整可运行的单文件 HTML</b>；点「复制给 AI」生成结构化提示词，粘贴给 AI 即可复刻。</p>
    <div class="flow"><span>卡片 = 一种动效</span><span>代码 = 可直接运行的完整实现</span><span>复制给 AI = 结构化需求描述</span><span>导出 Markdown = 全库文本版</span><span>颜色用 CSS 变量，可映射到你的项目</span><span>均尊重 prefers-reduced-motion</span></div>
  </div>
  <div id="groups"></div>
  <div class="none hidden" id="none">没有匹配的动效。</div>
</div>
<div class="toast" id="toast"></div>
<button class="fab" id="fab">✨ 动效组装台<span class="cnt" id="fabCnt">0</span></button>
<div id="mask"></div>
<aside class="drawer" id="drawer">
  <div class="dhead"><h3>✨ 动效组装台</h3><button class="btn" id="closeDrawer">收起</button></div>
  <div class="dbody">
    <p class="dhint">在卡片上点「<b>＋ 选用</b>」勾选想要的效果，它们会出现在这里；再填一句需求，生成<b>组装提示词</b>发给任意 AI（WorkBuddy / Claude / Cursor…）。AI 会按框架输出<b>完整页面 + 「效果落位说明」</b>——逐个告诉你每个效果用在哪、为什么、怎么调。</p>
    <div id="selList"></div>
    <label class="dlabel" for="need">你想生成什么？（场景 / 页面 / 组件描述）</label>
    <textarea id="need" rows="4" placeholder="例：做一个音乐 App 的会员购买页，要有高级感，鼠标交互丰富，背景要有氛围动效"></textarea>
    <button class="btn pri big" id="genBtn">生成组装提示词</button>
    <button class="btn big" id="clearSel">清空已选</button>
  </div>
</aside>
<div class="modal" id="pModal"><div class="mbox">
  <header><h3>组装提示词</h3><span class="stat" id="pSize"></span><button class="btn pri" id="copyPrompt">复制全文</button><button class="btn" id="closeModal">关闭</button></header>
  <pre id="pOut"></pre>
</div></div>
<script id="DATA" type="application/json">__DATA__</script>
<script>
const DATA=JSON.parse(document.getElementById('DATA').textContent),ITEMS=DATA.items,CATS=DATA.cats;
const $=s=>document.querySelector(s), state={cat:'all',q:'',onlySkill:false};
try{state.sel=new Set(JSON.parse(localStorage.getItem('motionSel')||'[]').filter(id=>ITEMS.some(i=>i.id===id)))}catch(e){state.sel=new Set()}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function kindLabel(k){return k==='skill'?'图鉴':k==='cool'?'炫酷':'纯CSS'}

function buildChips(){
  const box=$('#chips');const all=document.createElement('button');
  all.className='chip active';all.dataset.cat='all';all.textContent='全部 '+ITEMS.length;box.appendChild(all);
  CATS.forEach(c=>{const n=ITEMS.filter(i=>i.cat===c.key).length;if(!n)return;const b=document.createElement('button');
    b.className='chip';b.dataset.cat=c.key;b.innerHTML='<span class="dot" style="background:'+c.color+'"></span>'+c.name+' '+n;box.appendChild(b)});
  box.onclick=e=>{const b=e.target.closest('.chip');if(!b)return;state.cat=b.dataset.cat;
    [...box.children].forEach(x=>x.classList.toggle('active',x===b));applyFilter()};
}
function darkHtml(raw){return raw.replace('<html lang="zh-CN">','<html lang="zh-CN" data-theme="dark">')}

const io=new IntersectionObserver((es)=>{es.forEach(en=>{if(!en.isIntersecting)return;const fr=en.target;if(fr.dataset.loaded)return;fr.dataset.loaded='1';
  const ph=fr.parentElement.querySelector('.ph'),clear=()=>{if(ph&&ph.isConnected)ph.remove()};
  fr.addEventListener('load',clear,{once:true});fr.srcdoc=darkHtml(ITEMS[+fr.dataset.idx].code);setTimeout(clear,1500);io.unobserve(fr)})},{rootMargin:'300px'});

function buildGroups(){
  const root=$('#groups');
  CATS.forEach(c=>{const items=ITEMS.filter(i=>i.cat===c.key);if(!items.length)return;
    const sec=document.createElement('section');sec.className='group';sec.dataset.cat=c.key;sec.id=c.key;
    sec.innerHTML='<div class="group-head"><div class="group-ico" style="background:'+c.color+'">'+c.name[0]+'</div><h2>'+c.name+' <span class="en">'+c.en+'</span></h2><span class="cnt">'+items.length+' 种</span></div>';
    const grid=document.createElement('div');grid.className='grid';
    items.forEach(it=>{const idx=ITEMS.indexOf(it);const card=document.createElement('article');card.className='card';card.dataset.kind=it.kind;
      card.dataset.search=(it.name+' '+it.en+' '+it.desc+' '+it.scene+' '+it.id).toLowerCase();
      const picked=state.sel.has(it.id);if(picked)card.classList.add('selected');
      card.innerHTML=
        '<div class="prev"><div class="ph">预览加载中…</div><iframe data-idx="'+idx+'" title="'+esc(it.name)+'"></iframe></div>'+
        '<div class="info"><div class="meta"><span class="num">'+it.id+'</span><span class="scene">'+esc(it.scene)+'</span><span class="kind '+it.kind+'">'+kindLabel(it.kind)+'</span></div>'+
        '<h3>'+esc(it.name)+'<small>'+esc(it.en)+'</small></h3>'+
        '<p class="desc">'+esc(it.desc)+'</p>'+
        (it.params?'<p class="params">'+esc(it.params)+'</p>':'')+'</div>'+
        '<div class="cfoot"><button class="mini ai" data-act="ai" data-idx="'+idx+'">复制给 AI</button><button class="mini" data-act="code" data-idx="'+idx+'">复制代码</button><button class="mini pick'+(picked?' on':'')+'" data-act="pick" data-idx="'+idx+'">'+(picked?'✓ 已选':'＋ 选用')+'</button></div>'+
        '<details class="codewrap"><summary>查看完整代码（'+(it.kind==='skill'?'完整单文件':'HTML+CSS+JS')+'）</summary><pre><code>'+esc(it.code)+'</code></pre></details>';
      grid.appendChild(card)});
    sec.appendChild(grid);root.appendChild(sec)});
  document.querySelectorAll('iframe').forEach(f=>io.observe(f));
}
function applyFilter(){let n=0;document.querySelectorAll('.card').forEach(c=>{const catOk=state.cat==='all'||c.closest('.group').dataset.cat===state.cat;
  const kindOk=!state.onlySkill||c.dataset.kind==='skill';const qOk=!state.q||c.dataset.search.includes(state.q);const ok=catOk&&kindOk&&qOk;
  c.classList.toggle('hidden',!ok);if(ok)n++});
  document.querySelectorAll('.group').forEach(g=>g.classList.toggle('hidden',!g.querySelector('.card:not(.hidden)')));
  $('#none').classList.toggle('hidden',n>0);$('#stat').textContent='显示 '+n+' / '+ITEMS.length}
function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('show');clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('show'),1600)}
function copyText(t){if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(()=>toast('已复制'),()=>fb());else fb();
  function fb(){const a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();try{document.execCommand('copy');toast('已复制')}catch(e){toast('复制失败')}a.remove()}}
function aiPrompt(it){return '请实现一个 UI 动效，要求如下：\n\n【名称】'+it.name+'（'+it.en+'）\n【编号】'+it.id+'\n【分类】'+it.scene+'\n【使用场景】'+it.desc+'\n'+(it.params?'【关键参数】'+it.params+'\n':'')+'\n【参考实现】（完整可运行单文件，颜色用 CSS 变量，可映射到目标项目）：\n```html\n'+it.code+'\n```\n\n请根据上述参考，用纯前端代码实现同样的动效；保持交互与视觉表现一致，并尊重 prefers-reduced-motion 降级。'}
function saveSel(){try{localStorage.setItem('motionSel',JSON.stringify([...state.sel]))}catch(e){}}
function toggleSel(it){
  const on=!state.sel.has(it.id);
  if(on)state.sel.add(it.id);else state.sel.delete(it.id);
  saveSel();renderSel();
  const card=document.querySelector('iframe[data-idx="'+ITEMS.indexOf(it)+'"]')?.closest('.card');
  if(card){card.classList.toggle('selected',on);const b=card.querySelector('[data-act="pick"]');
    b.classList.toggle('on',on);b.textContent=on?'✓ 已选':'＋ 选用'}
  toast(on?'已加入组装清单':'已移出组装清单')}
function renderSel(){
  $('#fabCnt').textContent=state.sel.size;
  const box=$('#selList');box.innerHTML='';
  const its=ITEMS.filter(i=>state.sel.has(i.id));
  if(!its.length){box.innerHTML='<p class="dempty">还没有选中效果，去卡片上点「＋ 选用」吧。</p>';return}
  its.forEach(it=>{const d=document.createElement('div');d.className='selitem';
    d.innerHTML='<div><b>'+esc(it.name)+'</b><small>'+esc(it.scene)+' · '+it.id+'</small></div><button class="rm" data-rm="'+esc(it.id)+'">移除</button>';
    box.appendChild(d)})}
function buildPrompt(){
  const its=ITEMS.filter(i=>state.sel.has(i.id));
  if(!its.length){toast('请先在卡片上点「＋ 选用」选择效果');return null}
  const need=$('#need').value.trim();
  let p='你是「动效组装专家」。请根据【用户需求】与【选中效果清单】，把选中的网页动效组合成一个可直接运行的完整单文件 HTML。\n\n'
  +'【执行步骤】\n'
  +'1. 逐条理解每个选中效果的实现原理、触发方式与关键参数（时长 / 缓动 / 交互目标）。\n'
  +'2. 规划页面：为每个效果分配角色（背景氛围 / 主角视觉 / 交互反馈 / 装饰点缀）；若某个效果与需求明显不符，可以不使用，但必须在落位说明里解释原因。\n'
  +'3. 冲突协调：多个效果若争抢同一资源（同一鼠标事件、同一 canvas、滚动监听、光标样式），必须合并处理或错开触发；动效要有主次节奏，不要全部同时抢眼。\n'
  +'4. 风格决策：需求未指定配色 / 风格时，根据场景与选中效果推导一个统一主题（如深色高级感、明快活泼、科技感），全局统一配色变量（如 --accent），并在落位说明中写明选择理由。\n'
  +'5. 组装实现：保留每个效果的核心动效逻辑，把占位内容替换为符合【用户需求】的真实内容；全部效果尊重 prefers-reduced-motion 降级。\n'
  +'6. 自检：语法正确、无外部依赖（除非需求明确允许 CDN）、双击可直接打开、移动端视口不崩；只使用【选中效果清单】里的效果，不要引入清单之外的动效或编造不存在的效果。\n\n'
  +'【输出格式】（顺序固定）\n'
  +'1) 完整单文件 HTML（不要省略任何代码）。\n'
  +'2) 「效果落位说明」——紧随代码之后、给用户看的简体中文说明，逐效果输出，格式：\n'
  +'   效果名（编号）→ 用在页面哪个位置 / 承担什么角色 → 为什么这样安排（一句话）→ 如何调整（强度 / 速度 / 配色 / 开关，给出具体改动点，例如“把 .plan:hover 的 transition 时长 .28s 改小即更快”）。\n'
  +'   被弃用的效果也要列出并解释原因；若做了风格决策，在说明开头用一行交代主题与理由。\n\n'
  +'【用户需求】\n'+(need||'（用户未填写，请自行设计一个能充分展示这些效果的示例场景页面）')+'\n\n'
  +'【选中效果清单】共 '+its.length+' 个\n\n';
  its.forEach((it,n)=>{
    p+='━━ 效果 '+(n+1)+'：'+it.name+'（'+it.en+'）\n'
    +'编号：'+it.id+' ｜ 分类：'+it.scene+'\n'
    +'说明：'+it.desc+'\n'+(it.params?'关键参数：'+it.params+'\n':'')
    +'完整参考实现：\n```html\n'+it.code+'\n```\n\n'});
  return p}
function download(name,text,type){const blob=new Blob([text],{type:type||'text/plain;charset=utf-8'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}

function bind(){
  $('#q').oninput=e=>{state.q=e.target.value.trim().toLowerCase();applyFilter()};
  $('#typToggle').onclick=e=>{state.onlySkill=!state.onlySkill;e.target.classList.toggle('on',state.onlySkill);e.target.textContent=state.onlySkill?'仅图鉴':'仅图鉴 / 全部';applyFilter()};
  $('#exportMd').onclick=()=>{let md='# UI 动效 AI 参考手册（__COUNT__ 种）\n\n> 可直接发给 AI。每条含名称、场景、参数与完整可运行代码。颜色用 CSS 变量，映射到目标项目即可。\n\n';
    CATS.forEach(c=>{const its=ITEMS.filter(i=>i.cat===c.key);if(!its.length)return;md+='\n## '+c.name+'（'+c.en+'）· '+its.length+' 种\n\n';
      its.forEach(i=>{md+='### '+i.name+'（'+i.en+'）\n\n- 编号：`'+i.id+'`\n- 场景：'+i.scene+'\n- 什么时候用：'+i.desc+'\n'+(i.params?'- 关键参数：'+i.params+'\n':'')+'\n```html\n'+i.code+'\n```\n\n'})});
    download('ui-motion-reference.md',md,'text/markdown;charset=utf-8');toast('已导出 Markdown（'+Math.round(md.length/1024)+'KB）')};
  $('#exportJson').onclick=()=>{download('ui-motion-reference.json',JSON.stringify(DATA,null,2),'application/json');toast('已导出 JSON')};
  document.addEventListener('click',e=>{
    const rm=e.target.closest('[data-rm]');
    if(rm){const it=ITEMS.find(i=>i.id===rm.dataset.rm);if(it)toggleSel(it);return}
    const b=e.target.closest('[data-act]');if(!b)return;const it=ITEMS[+b.dataset.idx];
    if(b.dataset.act==='pick'){toggleSel(it);return}
    if(b.dataset.act==='ai')copyText(aiPrompt(it));else copyText(it.code);
    b.classList.add('done');const t=b.textContent;b.textContent='✓ 已复制';setTimeout(()=>{b.classList.remove('done');b.textContent=t},1400)});
  const openDrawer=v=>{$('#drawer').classList.toggle('open',v);$('#mask').classList.toggle('show',v)};
  $('#fab').onclick=()=>openDrawer(true);
  $('#closeDrawer').onclick=()=>openDrawer(false);
  $('#mask').onclick=()=>openDrawer(false);
  $('#clearSel').onclick=()=>{const n=state.sel.size;ITEMS.forEach(it=>{if(state.sel.has(it.id))toggleSel(it)});toast(n?'已清空 '+n+' 个':'清单已是空的')};
  $('#genBtn').onclick=()=>{const p=buildPrompt();if(!p)return;
    const kb=Math.round(p.length/102.4)/10;$('#pOut').textContent=p;
    $('#pSize').textContent=kb+' KB'+(kb>40?' · 较长，建议直接粘贴或让 AI 按编号逐个索取代码':'');
    $('#pModal').classList.add('show');openDrawer(false)};
  $('#copyPrompt').onclick=()=>copyText($('#pOut').textContent);
  $('#closeModal').onclick=()=>$('#pModal').classList.remove('show');
  $('#pModal').onclick=e=>{if(e.target.id==='pModal')$('#pModal').classList.remove('show')};
  try{$('#need').value=localStorage.getItem('motionNeed')||'';$('#need').oninput=e=>{try{localStorage.setItem('motionNeed',e.target.value)}catch(err){}}}catch(err){}
  document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;$('#pModal').classList.remove('show');openDrawer(false)});
}
buildChips();buildGroups();applyFilter();bind();renderSel();
</script></body></html>'''

json_text = re.sub(r"</(?=script)", r"<\\/", json.dumps(data, ensure_ascii=False), flags=re.I)
out = (TEMPLATE.replace("__DATA__", json_text)
       .replace("__COUNT__", str(len(items)))
       .replace("__CATCOUNT__", str(len(CAT_NAME))))
with open(OUT, "w", encoding="utf-8") as f:
    f.write(out)
print("写出:", OUT, round(len(out.encode("utf-8")) / 1024), "KB")

# ---------- 同步导出：动效工作室 + MCP 服务 的 library.json ----------
APP_LIB = r"D:/workbuddy/2026-12-18-11-35-28/motion-studio/library.json"
MCP_LIB = r"D:/workbuddy/2026-12-18-11-35-28/mcp-server/library.json"
lib = {
    "version": "1.5.0",
    "count": len(items),
    "cats": data["cats"],
    "items": items,
}
for path in (APP_LIB, MCP_LIB):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(lib, f, ensure_ascii=False, separators=(",", ":"))
    print("导出:", path, round(len(json.dumps(lib, ensure_ascii=False).encode("utf-8")) / 1024), "KB")
