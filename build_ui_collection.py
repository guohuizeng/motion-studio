# -*- coding: utf-8 -*-
"""把 ui-motion-library 的 133 个片段整合成一个单文件 HTML 合集。"""
import re, json, base64, os

ROOT = r"C:/Users/34586/.workbuddy/skills/ui-motion-library"
SNIP = os.path.join(ROOT, "snippets")
CATALOG = os.path.join(ROOT, "references", "catalog.md")
OUT = r"D:/workbuddy/2026-12-18-11-35-28/ui-motion-collection.html"

CAT_NAME = {
    "01-buttons": ("按钮", "Buttons", "#6c8cff"),
    "02-modals": ("弹窗浮层", "Modals", "#c084fc"),
    "03-motion": ("动效", "Motion", "#38bdf8"),
    "04-forms": ("表单", "Forms", "#34d399"),
    "05-loading": ("加载", "Loading", "#fbbf24"),
    "06-cards": ("卡片", "Cards", "#fb7185"),
}

# 解析 catalog
rows = []
with open(CATALOG, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 7 or parts[0] in ("编号", "---"):
            continue
        if not re.match(r"^\d\d-", parts[0]):
            continue
        ident, scene, name, en, desc, params, filecol = parts[0], parts[1], parts[2], parts[3], parts[4], parts[5], parts[6]
        cat = ident.split("/")[0]
        fpath = os.path.join(ROOT, filecol.replace("/", os.sep))
        with open(fpath, encoding="utf-8") as sf:
            raw = sf.read()
        b64 = base64.b64encode(raw.encode("utf-8")).decode("ascii")
        rows.append({
            "id": ident, "cat": cat, "scene": scene, "name": name,
            "en": en, "desc": desc, "params": params, "code": b64,
            "src": filecol,
        })

print("解析片段数:", len(rows))
data = {"items": rows, "cats": [{"key": k, "name": v[0], "en": v[1], "color": v[2]} for k, v in CAT_NAME.items()]}

TEMPLATE = r'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI 动效全集 · 133 种界面动效</title>
<style>
:root{--bg:#0e1015;--bg2:#141720;--card:#1a1e28;--card2:#202532;--line:#2b3140;--line2:#384052;--tx:#e7eaf2;--tx2:#a2a9bd;--tx3:#6f778c;--accent:#7c8cff;--radius:14px}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--tx);font:14px/1.6 "PingFang SC","Microsoft YaHei",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
button,input{font:inherit;color:inherit}
a{color:inherit}
.wrap{max-width:1600px;margin:0 auto;padding:0 28px 80px}
header.top{position:sticky;top:0;z-index:50;background:rgba(14,16,21,.92);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.top-inner{max-width:1600px;margin:0 auto;padding:16px 28px;display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;margin-right:auto}
.logo{width:38px;height:38px;border-radius:10px;background:linear-gradient(135deg,#7c8cff,#c084fc);display:grid;place-items:center;font-weight:700;font-size:17px;color:#fff}
.brand h1{font-size:17px;margin:0;font-weight:600;letter-spacing:.3px}
.brand p{margin:1px 0 0;font-size:12px;color:var(--tx2)}
.tools{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.search{position:relative}
.search input{width:210px;background:var(--card);border:1px solid var(--line);border-radius:9px;padding:9px 12px 9px 34px;outline:none;transition:border-color .2s}
.search input:focus{border-color:var(--accent)}
.search svg{position:absolute;left:10px;top:50%;transform:translateY(-50%);opacity:.5}
.btn{background:var(--card);border:1px solid var(--line);border-radius:9px;padding:9px 14px;cursor:pointer;font-size:13px;transition:background .2s,border-color .2s,transform .1s}
.btn:hover{background:var(--card2);border-color:var(--line2)}
.btn:active{transform:translateY(1px)}
.btn.on{background:#26304a;border-color:var(--accent);color:#cdd4ff}
.stat{font-size:12px;color:var(--tx2);white-space:nowrap}
.chips{max-width:1600px;margin:0 auto;padding:0 28px 14px;display:flex;gap:8px;flex-wrap:wrap}
.chip{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:6px 14px;font-size:12.5px;cursor:pointer;transition:all .18s;display:flex;align-items:center;gap:7px}
.chip:hover{border-color:var(--line2)}
.chip.active{background:var(--accent);border-color:var(--accent);color:#0e1015;font-weight:600}
.dot{width:7px;height:7px;border-radius:50%}
section.group{margin-top:34px;scroll-margin-top:110px}
.group-head{display:flex;align-items:center;gap:12px;padding:0 0 14px;border-bottom:1px solid var(--line);margin-bottom:18px}
.group-ico{width:34px;height:34px;border-radius:9px;display:grid;place-items:center;font-weight:700;font-size:15px;color:#0e1015}
.group-head h2{font-size:18px;margin:0;font-weight:600}
.group-head .en{color:var(--tx3);font-size:13px;margin-left:2px}
.group-head .cnt{margin-left:auto;font-size:12px;color:var(--tx2);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px 11px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;display:flex;flex-direction:column;transition:border-color .2s,transform .2s,box-shadow .2s}
.card:hover{border-color:var(--line2);transform:translateY(-2px);box-shadow:0 12px 30px rgba(0,0,0,.28)}
.prev{height:318px;background:#0a0c11;position:relative;border-bottom:1px solid var(--line);overflow:hidden}
.prev iframe{position:relative;z-index:1;width:100%;height:100%;border:0;display:block;background:#0a0c11}
.prev .ph{position:absolute;inset:0;display:grid;place-items:center;color:var(--tx3);font-size:12px;pointer-events:none}
.info{padding:14px 16px 12px;flex:1}
.meta{display:flex;align-items:center;gap:8px;margin-bottom:7px;flex-wrap:wrap}
.num{font:11px ui-monospace,Consolas,monospace;color:var(--tx3)}
.scene{font-size:11px;color:var(--tx2);background:var(--card2);border-radius:5px;padding:2px 7px}
.info h3{font-size:15px;margin:0 0 2px;font-weight:600}
.info h3 small{font-size:12px;color:var(--tx3);font-weight:400;margin-left:6px}
.desc{font-size:12.5px;color:var(--tx2);margin:7px 0 0;line-height:1.6}
.params{font:11px ui-monospace,Consolas,monospace;color:#7c8cff;margin:8px 0 0;min-height:14px}
.cfoot{padding:0 16px 14px}
.copy{width:100%;background:var(--card2);border:1px solid var(--line);border-radius:8px;padding:8px;cursor:pointer;font-size:12.5px;transition:all .18s;display:flex;align-items:center;justify-content:center;gap:7px}
.copy:hover{border-color:var(--accent);color:#cdd4ff}
.copy.done{background:#16301f;border-color:#34d399;color:#86efac}
.hidden{display:none!important}
.none{padding:60px;text-align:center;color:var(--tx3)}
.toast{position:fixed;bottom:26px;left:50%;transform:translateX(-50%) translateY(20px);background:#26304a;border:1px solid var(--accent);color:#e7eaf2;padding:10px 20px;border-radius:10px;font-size:13px;opacity:0;pointer-events:none;transition:all .25s;z-index:99}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
@media(max-width:640px){.wrap,.top-inner,.chips{padding-left:14px;padding-right:14px}.search input{width:150px}.grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<header class="top">
  <div class="top-inner">
    <div class="brand">
      <div class="logo">U</div>
      <div><h1>UI 动效全集</h1><p>133 种界面动效 · 6 大分组 · 来自 UI 动效图鉴</p></div>
    </div>
    <div class="tools">
      <div class="search">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4-4"/></svg>
        <input id="q" placeholder="搜索名称 / 描述…">
      </div>
      <button class="btn" id="pause" title="暂停或继续所有预览动画">⏸ 暂停动画</button>
      <button class="btn" id="copyall" title="复制全部片段源码索引">复制目录</button>
      <span class="stat" id="stat"></span>
    </div>
  </div>
  <div class="chips" id="chips"></div>
</header>
<div class="wrap">
  <div id="groups"></div>
  <div class="none hidden" id="none">没有匹配的动效，换个关键词试试。</div>
</div>
<div class="toast" id="toast"></div>
<script id="DATA" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('DATA').textContent);
const ITEMS = DATA.items, CATS = DATA.cats;
const $ = (s)=>document.querySelector(s);
const state = {cat:'all', q:'', paused:false};

function buildChips(){
  const box = $('#chips');
  const all = document.createElement('button');
  all.className='chip active'; all.dataset.cat='all'; all.textContent='全部 133';
  box.appendChild(all);
  CATS.forEach(c=>{
    const n = ITEMS.filter(i=>i.cat===c.key).length;
    const b=document.createElement('button'); b.className='chip'; b.dataset.cat=c.key;
    b.innerHTML='<span class="dot" style="background:'+c.color+'"></span>'+c.name+' '+n;
    box.appendChild(b);
  });
  box.addEventListener('click',e=>{
    const b=e.target.closest('.chip'); if(!b) return;
    state.cat=b.dataset.cat;
    [...box.children].forEach(x=>x.classList.toggle('active',x===b));
    applyFilter();
  });
}

function b64ToUtf8(b64){
  const bin=atob(b64), bytes=new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++) bytes[i]=bin.charCodeAt(i);
  return new TextDecoder('utf-8').decode(bytes);
}
function darkVersion(html){return html.replace('<html lang="zh-CN">','<html lang="zh-CN" data-theme="dark">');}

const io = new IntersectionObserver((entries)=>{
  entries.forEach(en=>{
    if(!en.isIntersecting) return;
    const fr=en.target;
    if(fr.dataset.loaded) return;
    fr.dataset.loaded='1';
    const ph=fr.parentElement.querySelector('.ph');
    const clear=()=>{if(ph&&ph.isConnected)ph.remove();};
    fr.addEventListener('load',clear,{once:true});
    const raw=b64ToUtf8(ITEMS[+fr.dataset.idx].code);
    fr.srcdoc=darkVersion(raw);
    setTimeout(clear,1500);
    io.unobserve(fr);
  });
},{rootMargin:'300px'});

function buildGroups(){
  const root=$('#groups');
  CATS.forEach(c=>{
    const items=ITEMS.filter(i=>i.cat===c.key);
    const sec=document.createElement('section');
    sec.className='group'; sec.dataset.cat=c.key; sec.id=c.key;
    const h='<div class="group-head"><div class="group-ico" style="background:'+c.color+'">'+c.name[0]+'</div>'+
      '<h2>'+c.name+' <span class="en">'+c.en+'</span></h2><span class="cnt">'+items.length+' 种</span></div>';
    const grid=document.createElement('div'); grid.className='grid';
    items.forEach(it=>{
      const idx=ITEMS.indexOf(it);
      const card=document.createElement('article');
      card.className='card'; card.dataset.id=it.id;
      card.dataset.search=(it.name+' '+it.en+' '+it.desc+' '+it.scene+' '+it.id).toLowerCase();
      card.innerHTML=
        '<div class="prev"><div class="ph">预览加载中…</div><iframe data-idx="'+idx+'" title="'+it.name+'"></iframe></div>'+
        '<div class="info"><div class="meta"><span class="num">'+it.id+'</span><span class="scene">'+it.scene+'</span></div>'+
        '<h3>'+it.name+'<small>'+it.en+'</small></h3>'+
        '<p class="desc">'+it.desc+'</p>'+
        (it.params?'<p class="params">'+it.params+'</p>':'')+'</div>'+
        '<div class="cfoot"><button class="copy" data-idx="'+idx+'"><span>⧉</span> 复制完整代码</button></div>';
      grid.appendChild(card);
    });
    sec.insertAdjacentHTML('beforeend',h); sec.appendChild(grid); root.appendChild(sec);
  });
  document.querySelectorAll('iframe').forEach(f=>io.observe(f));
}

function applyFilter(){
  let shown=0;
  document.querySelectorAll('.card').forEach(card=>{
    const catOk=state.cat==='all'||card.closest('.group').dataset.cat===state.cat;
    const qOk=!state.q||card.dataset.search.includes(state.q);
    const ok=catOk&&qOk; card.classList.toggle('hidden',!ok); if(ok) shown++;
  });
  document.querySelectorAll('.group').forEach(g=>{
    const vis=g.querySelectorAll('.card:not(.hidden)').length;
    g.classList.toggle('hidden',vis===0);
  });
  $('#none').classList.toggle('hidden',shown>0);
  $('#stat').textContent='显示 '+shown+' / '+ITEMS.length;
}

function toast(msg){
  const t=$('#toast'); t.textContent=msg; t.classList.add('show');
  clearTimeout(t._t); t._t=setTimeout(()=>t.classList.remove('show'),1800);
}
function copyText(text){
  if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(text).then(()=>toast('已复制'),()=>fb());}
  else fb();
  function fb(){const ta=document.createElement('textarea');ta.value=text;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');toast('已复制');}catch(e){toast('复制失败，请手动复制');}ta.remove();}
}

function bind(){
  $('#q').addEventListener('input',e=>{state.q=e.target.value.trim().toLowerCase();applyFilter();});
  $('#copyall').addEventListener('click',()=>{
    const txt=ITEMS.map(i=>i.id+'  '+i.name+' ('+i.en+')  →  '+i.src).join('\n');
    copyText('UI 动效图鉴 · 133 种片段清单\n\n'+txt);
  });
  $('#pause').addEventListener('click',e=>{
    state.paused=!state.paused;
    e.target.textContent=state.paused?'▶ 继续动画':'⏸ 暂停动画';
    e.target.classList.toggle('on',state.paused);
    document.querySelectorAll('iframe').forEach(f=>{
      try{const d=f.contentDocument;if(!d)return;
        let s=d.getElementById('__pause');
        if(!s){s=d.createElement('style');s.id='__pause';d.head.appendChild(s);}
        s.textContent=state.paused?'.stage *,.stage *::before,.stage *::after{animation-play-state:paused!important;transition:none!important}':'';
      }catch(err){}
    });
  });
  document.addEventListener('click',e=>{
    const b=e.target.closest('.copy'); if(!b)return;
    const raw=b64ToUtf8(ITEMS[+b.dataset.idx].code);
    copyText(raw);
    b.classList.add('done'); b.innerHTML='<span>✓</span> 已复制';
    setTimeout(()=>{b.classList.remove('done');b.innerHTML='<span>⧉</span> 复制完整代码';},1600);
  });
}

buildChips(); buildGroups(); applyFilter(); bind();
</script>
</body></html>'''

html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("写出:", OUT, len(html.encode("utf-8")), "bytes")
