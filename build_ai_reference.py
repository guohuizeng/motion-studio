# -*- coding: utf-8 -*-
"""构建 AI 友好的 UI 动效参考手册：133 技能片段 + 24 纯 CSS 扩展 = 157 条。"""
import re, json, base64, os, html

ROOT = r"C:/Users/34586/.workbuddy/skills/ui-motion-library"
SNIP = os.path.join(ROOT, "snippets")
CATALOG = os.path.join(ROOT, "references", "catalog.md")
LOADING = r"D:/workbuddy/2026-12-18-11-35-28/css-loading-animations.html"
OUT = r"D:/workbuddy/2026-12-18-11-35-28/ui-motion-ai-reference.html"

CAT_NAME = {
    "01-buttons": ("按钮", "Buttons", "#6c8cff"),
    "02-modals": ("弹窗浮层", "Modals", "#c084fc"),
    "03-motion": ("动效", "Motion", "#38bdf8"),
    "04-forms": ("表单", "Forms", "#34d399"),
    "05-loading": ("加载", "Loading", "#fbbf24"),
    "06-cards": ("卡片", "Cards", "#fb7185"),
    "07-purecss": ("纯CSS扩展", "Pure CSS Extras", "#f472b6"),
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
        # 提取标本 CSS（注释 /* 标本 */ 之后到 </style>）
        m = re.search(r"/\* 标本 \*/(.*?)</style>", raw, re.S)
        specimen = m.group(1).strip() if m else ""
        # 提取 .stage 内结构
        ms = re.search(r'<div class="stage">(.*?)</div></article>', raw, re.S)
        stage = ms.group(1).strip() if ms else ""
        items.append({
            "id": ident, "cat": cat, "scene": scene, "name": name, "en": en,
            "desc": desc, "params": params, "kind": "skill",
            "code": raw, "src": filecol,
        })

# ---------- 数据源 B：css-loading-animations.html 的 24 个纯 CSS 扩展 ----------
with open(LOADING, encoding="utf-8") as f:
    lh = f.read()

# 收集 <style id="css-KEY"> 内容
style_map = {}
for m in re.finditer(r'<style id="css-([^"]+)">(.*?)</style>', lh, re.S):
    style_map[m.group(1)] = m.group(2).strip()

# 收集卡片：data-anim=KEY，取 preview 内 HTML、名称、描述、cat
CAT_CN_FALLBACK = {"text":"文字与符号","effect":"视觉效果","rotate":"旋转","dots":"圆点","bar":"柱条"}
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
    # 从 style 注释里取中文名与编号
    css = style_map.get(key, "")
    first_comment = css.split("\n")[0] if css else ""
    preview = preview_html.strip()
    # 合成完整可运行 HTML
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

print("技能片段:", len(items) - extra_n, "纯CSS扩展:", extra_n, "合计:", len(items))

data = {
    "items": items,
    "cats": [{"key": k, "name": v[0], "en": v[1], "color": v[2]} for k, v in CAT_NAME.items()],
}

TEMPLATE = r'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI 动效 AI 参考手册 · 157 种</title>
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
@media(max-width:640px){.wrap,.top-inner,.chips{padding-left:14px;padding-right:14px}.search input{width:150px}.grid{grid-template-columns:1fr}}
</style></head><body>
<header class="top"><div class="top-inner">
  <div class="brand"><div class="logo">AI</div><div><h1>UI 动效 AI 参考手册</h1><p>157 种 · 7 大分类 · 每条含完整可复制代码与 AI 提示词</p></div></div>
  <div class="tools">
    <div class="search"><input id="q" placeholder="搜索名称 / 描述 / 编号…"></div>
    <button class="btn" id="typToggle">仅技能 / 全部</button>
    <button class="btn pri" id="exportMd">导出 Markdown</button>
    <button class="btn" id="exportJson">导出 JSON</button>
    <span class="stat" id="stat"></span>
  </div>
</div><div class="chips" id="chips"></div></header>
<div class="wrap">
  <div class="guide">
    <h2>给 AI 看的阅读指引</h2>
    <p>本页收录 <code>157</code> 种界面动效，按 7 类分组。每张卡片是一段可独立运行的实现：包含中文/英文名、编号、使用场景、关键参数，以及<b>完整可运行的单文件 HTML 代码</b>（点「查看完整代码」展开）。点「复制给 AI」会生成一段结构化提示词，直接粘贴给 AI 即可让它复刻该效果。</p>
    <div class="flow"><span>卡片 = 一种动效</span><span>代码 = 可直接运行的完整实现</span><span>复制给 AI = 结构化需求描述</span><span>导出 Markdown = 全库文本版</span><span>颜色用 CSS 变量，可映射到你的项目</span></div>
  </div>
  <div id="groups"></div>
  <div class="none hidden" id="none">没有匹配的动效。</div>
</div>
<div class="toast" id="toast"></div>
<script id="DATA" type="application/json">__DATA__</script>
<script>
const DATA=JSON.parse(document.getElementById('DATA').textContent),ITEMS=DATA.items,CATS=DATA.cats;
const $=s=>document.querySelector(s), state={cat:'all',q:'',onlySkill:false};
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}

function buildChips(){
  const box=$('#chips');const all=document.createElement('button');
  all.className='chip active';all.dataset.cat='all';all.textContent='全部 '+ITEMS.length;box.appendChild(all);
  CATS.forEach(c=>{const n=ITEMS.filter(i=>i.cat===c.key).length;const b=document.createElement('button');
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
      card.innerHTML=
        '<div class="prev"><div class="ph">预览加载中…</div><iframe data-idx="'+idx+'" title="'+esc(it.name)+'"></iframe></div>'+
        '<div class="info"><div class="meta"><span class="num">'+it.id+'</span><span class="scene">'+esc(it.scene)+'</span><span class="kind '+(it.kind==='extra'?'extra':'')+'">'+(it.kind==='extra'?'纯CSS':'技能')+'</span></div>'+
        '<h3>'+esc(it.name)+'<small>'+esc(it.en)+'</small></h3>'+
        '<p class="desc">'+esc(it.desc)+'</p>'+
        (it.params?'<p class="params">'+esc(it.params)+'</p>':'')+'</div>'+
        '<div class="cfoot"><button class="mini ai" data-act="ai" data-idx="'+idx+'">复制给 AI</button><button class="mini" data-act="code" data-idx="'+idx+'">复制代码</button></div>'+
        '<details class="codewrap"><summary>查看完整代码（'+(it.kind==='extra'?'HTML+CSS':'完整单文件')+'）</summary><pre><code>'+esc(it.code)+'</code></pre></details>';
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
function download(name,text,type){const blob=new Blob([text],{type:type||'text/plain;charset=utf-8'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}

function bind(){
  $('#q').oninput=e=>{state.q=e.target.value.trim().toLowerCase();applyFilter()};
  $('#typToggle').onclick=e=>{state.onlySkill=!state.onlySkill;e.target.classList.toggle('on',state.onlySkill);e.target.textContent=state.onlySkill?'仅技能':'仅技能 / 全部';applyFilter()};
  $('#exportMd').onclick=()=>{let md='# UI 动效参考手册（157 种）\n\n> 可直接发给 AI。每条含名称、场景、参数与完整可运行代码。颜色用 CSS 变量，映射到目标项目即可。\n\n';
    CATS.forEach(c=>{const its=ITEMS.filter(i=>i.cat===c.key);md+='\n## '+c.name+'（'+c.en+'）· '+its.length+' 种\n\n';
      its.forEach(i=>{md+='### '+i.name+'（'+i.en+'）\n\n- 编号：`'+i.id+'`\n- 场景：'+i.scene+'\n- 什么时候用：'+i.desc+'\n'+(i.params?'- 关键参数：'+i.params+'\n':'')+'\n```html\n'+i.code+'\n```\n\n'})});
    download('ui-motion-reference.md',md,'text/markdown;charset=utf-8');toast('已导出 Markdown（'+Math.round(md.length/1024)+'KB）')};
  $('#exportJson').onclick=()=>{download('ui-motion-reference.json',JSON.stringify(DATA,null,2),'application/json');toast('已导出 JSON')};
  document.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const it=ITEMS[+b.dataset.idx];
    if(b.dataset.act==='ai')copyText(aiPrompt(it));else copyText(it.code);
    b.classList.add('done');const t=b.textContent;b.textContent='✓ 已复制';setTimeout(()=>{b.classList.remove('done');b.textContent=t},1400)});
}
buildChips();buildGroups();applyFilter();bind();
</script></body></html>'''

# 避免 JSON 字符串内的 </script> 提前闭合页面的数据脚本；<\/script> 经 JSON.parse 后还原为 </script>
json_text = re.sub(r"</(?=script)", r"<\\/", json.dumps(data, ensure_ascii=False), flags=re.I)
out = TEMPLATE.replace("__DATA__", json_text)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(out)
print("写出:", OUT, round(len(out.encode("utf-8")) / 1024), "KB")
