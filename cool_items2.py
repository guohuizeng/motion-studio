# -*- coding: utf-8 -*-
"""炫酷扩展动画数据 · 第二批（高级交互 / 玻璃拟态 / 2026 新潮 / Canvas / 物理 / 景深 / 形变 / 实验字体 / 自然 / UX）。"""


def get_items(mk):
    # ==================== 21 高级交互 ====================
    mk("21-interact", "01-dock", "程序坞放大", "dock-magnify",
       "鼠标靠近时图标像 macOS Dock 一样放大，导航栏、工具栏神器。",
       "JS 按鼠标距离算 scale; 相邻图标联动",
       '<div class="dk"><button>📁</button><button>🚀</button><button>🎨</button><button>⚙️</button><button>💬</button></div>',
       '''.dk{display:flex;gap:8px;padding:12px 16px;background:rgba(30,35,55,.9);border-radius:18px;border:1px solid #3a4a6b}
.dk button{width:46px;height:46px;border:0;border-radius:12px;background:#2b3450;font-size:22px;cursor:pointer;transition:transform .18s cubic-bezier(.2,.9,.3,1.4),margin .18s;transform-origin:bottom center}''',
       '''const items=[...document.querySelectorAll('.dk button')],dock=document.querySelector('.dk');dock.addEventListener('mousemove',e=>{items.forEach(b=>{const r=b.getBoundingClientRect(),dist=Math.abs(e.clientX-(r.left+r.width/2));const s=dist<90?1+ (90-dist)/90*.7:1;b.style.transform='translateY(-'+(s-1)*18+'px) scale('+s+')'})});dock.addEventListener('mouseleave',()=>items.forEach(b=>b.style.transform=''));''')

    mk("21-interact", "02-scramble", "乱码解码文字", "text-scramble",
       "文字从随机乱码逐帧解码成目标，科幻 Loading、标题揭幕。",
       "JS 逐字符随机替换 + 收敛",
       '<div class="scb" data-text="HELLO WORLD">HELLO WORLD</div>',
       '''.scb{font:800 40px ui-monospace,monospace;color:#22d3ee;letter-spacing:3px;min-height:50px}
.scb.hl{color:#fde047;text-shadow:0 0 12px rgba(253,224,71,.6)}''',
       '''const el=document.querySelector('.scb'),target=el.dataset.text,chars='!<>-_\\/[]{}—=+*^?#';let frame=0,timer;function run(){let out='';for(let i=0;i<target.length;i++){if(target[i]===' '){out+=' ';continue}out+=frame>i*2?target[i]:chars[Math.floor(Math.random()*chars.length)]}el.textContent=out;frame++;if(frame<=target.length*2+10)timer=requestAnimationFrame(run)}run();el.addEventListener('click',()=>{cancelAnimationFrame(timer);frame=0;run()});''')

    mk("21-interact", "03-shockwave", "点击冲击波", "click-shockwave",
       "点击任意处生成扩散冲击环，强反馈交互背景。",
       "JS 生成环 + scale/opacity 动画",
       '<div class="sw"><p>点击任意位置</p></div>',
       '''.sw{position:relative;width:100%;height:100%;background:#0f172a;overflow:hidden}
.sw p{position:relative;color:#475569;display:grid;place-items:center;height:100%;margin:0;font-size:14px;z-index:1}
.sw i{position:absolute;border:2px solid #7c8cff;border-radius:50%;pointer-events:none;transform:translate(-50%,-50%)}''',
       '''const a=document.querySelector('.sw');a.addEventListener('click',e=>{const r=a.getBoundingClientRect();for(let k=0;k<3;k++){const p=document.createElement('i');p.style.left=(e.clientX-r.left)+'px';p.style.top=(e.clientY-r.top)+'px';a.appendChild(p);p.animate([{width:'10px',height:'10px',opacity:1},{width:'260px',height:'260px',opacity:0}],{duration:800,delay:k*90,easing:'ease-out'}).onfinish=()=>p.remove()}});''')

    mk("21-interact", "04-eye-follow", "眼睛跟随光标", "eyes-follow",
       "角色/图标的眼睛盯着鼠标看，一秒让页面「活」起来。",
       "JS atan2 算角度 + 瞳孔位移",
       '<div class="ey"><div class="face"><i class="e1"><b></b></i><i class="e2"><b></b></i></div></div>',
       '''.ey{width:100%;height:100%;display:grid;place-items:center}
.face{position:relative;width:130px;height:110px;border-radius:50%;background:linear-gradient(135deg,#c7d2fe,#818cf8)}
.e1,.e2{position:absolute;top:36px;width:36px;height:36px;border-radius:50%;background:#fff;display:grid;place-items:center}
.e1{left:24px}.e2{right:24px}
.e1 b,.e2 b{width:15px;height:15px;border-radius:50%;background:#1e1b4b}''',
       '''const a=document.querySelector('.ey'),ps=[...a.querySelectorAll('b')];a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect();ps.forEach(p=>{const pr=p.getBoundingClientRect(),dx=e.clientX-(pr.left+pr.width/2),dy=e.clientY-(pr.top+pr.height/2),d=Math.hypot(dx,dy)||1;p.style.transform='translate('+(dx/d*6)+'px,'+(dy/d*6)+'px)'})});a.addEventListener('mouseleave',()=>ps.forEach(p=>p.style.transform=''));''')

    mk("21-interact", "05-morph-menu", "黏连融合菜单", "gooey-menu",
       "子按钮像水银一样从主按钮黏连弹出，SVG 滤镜经典玩法。",
       "feGaussianBlur + feColorMatrix alpha 阈值",
       '<div class="gm"><svg width="0" height="0"><defs><filter id="gmf"><feGaussianBlur in="SourceGraphic" stdDeviation="8" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 20 -9"/></filter></defs></svg><div class="gm-goo"><i></i><i></i><i></i><i></i></div></div>',
       '''.gm{width:100%;height:100%;display:grid;place-items:center}
.gm-goo{position:relative;width:60px;height:60px;filter:url(#gmf);animation:gmOpen 3s ease-in-out infinite}
.gm-goo i{position:absolute;left:0;top:0;width:60px;height:60px;border-radius:50%;background:#7c8cff}
.gm-goo i:nth-child(1){transform:translate(0,0)}
.gm-goo i:nth-child(2){animation:g2 3s ease-in-out infinite}
.gm-goo i:nth-child(3){animation:g3 3s ease-in-out infinite}
.gm-goo i:nth-child(4){animation:g4 3s ease-in-out infinite}
@keyframes g2{0%,20%,80%,100%{transform:translate(0,0)}40%,60%{transform:translate(0,-90px)}}
@keyframes g3{0%,20%,80%,100%{transform:translate(0,0)}40%,60%{transform:translate(95px,-45px)}}
@keyframes g4{0%,20%,80%,100%{transform:translate(0,0)}40%,60%{transform:translate(95px,45px)}}
@keyframes gmOpen{0%,100%{transform:translate(60px,0)}}''')

    mk("21-interact", "06-magnetic-field", "磁力排斥场", "magnetic-field",
       "光点被鼠标吸引/排斥，形成动态磁场，科技感背景。",
       "JS 距离向量场 + 阻尼回弹",
       '<canvas class="mf"></canvas>',
       '''.mf{position:absolute;inset:0;width:100%;height:100%}''',
       '''const cv=document.querySelector('.mf'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const ps=Array.from({length:45},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,ox:0,oy:0}));let mx=-999,my=-999;cv.addEventListener('mousemove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});cv.addEventListener('mouseleave',()=>{mx=my=-999});function loop(){x.clearRect(0,0,cv.width,cv.height);ps.forEach(p=>{const dx=p.x-mx,dy=p.y-my,d=Math.hypot(dx,dy)||1;let tx=p.x,ty=p.y;if(d<120){const f=(120-d)/120*30;tx=p.x+dx/d*f;ty=p.y+dy/d*f}p.ox+=(tx-p.ox)*.08;p.oy+=(ty-p.oy)*.08;p.x+=(p.ox-p.x)*.12;p.y+=(p.oy-p.y)*.12;p.ox=p.x;p.oy=p.y;x.fillStyle='#7c8cff';x.beginPath();x.arc(p.x,p.y,2.5,0,7);x.fill()});requestAnimationFrame(loop)}loop();''')

    mk("21-interact", "07-drag-slider", "弹性拖拽滑块", "elastic-slider",
       "滑块带回弹惯性，调节音量/进度的顺手反馈。",
       "JS pointer 拖拽 + 弹簧回位",
       '<div class="ds"><div class="ds-track"><div class="ds-knob"></div></div><span>拖动我</span></div>',
       '''.ds{display:flex;flex-direction:column;align-items:center;gap:14px}
.ds-track{width:220px;height:8px;border-radius:8px;background:#26304a;position:relative}
.ds-knob{position:absolute;left:0;top:50%;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:linear-gradient(135deg,#7c8cff,#e879f9);cursor:grab;box-shadow:0 4px 14px rgba(124,140,255,.6);transition:transform .25s cubic-bezier(.2,1.4,.4,1)}
.ds-knob:active{cursor:grabbing;transform:scale(1.3)}
.ds span{color:#94a3b8;font-size:12px}''',
       '''const tr=document.querySelector('.ds-track'),k=document.querySelector('.ds-knob');let dragging=false;const move=e=>{const r=tr.getBoundingClientRect();let v=(e.clientX-r.left)/r.width;v=Math.max(0,Math.min(1,v));k.style.left=(v*100)+'%'};k.addEventListener('pointerdown',e=>{dragging=true;k.setPointerCapture(e.pointerId);move(e)});window.addEventListener('pointermove',e=>{if(dragging)move(e)});window.addEventListener('pointerup',()=>dragging=false);''')

    mk("21-interact", "08-hover-tilt-list", "倾斜列表项", "tilt-list",
       "列表项随鼠标轻微倾斜+高光，仪表盘菜单的高级质感。",
       "JS rotateX + 渐变高光跟随",
       '<div class="tl"><div>🎵 音乐</div><div>🎬 视频</div><div>📷 照片</div><div>📁 文件</div></div>',
       '''.tl{display:flex;flex-direction:column;gap:8px;width:220px}
.tl div{padding:14px 18px;border-radius:12px;background:#1d2436;border:1px solid #2b3450;color:#cbd5e1;font-weight:600;cursor:pointer;transform-style:preserve-3d;transition:transform .15s,background .2s}
.tl div:hover{background:#26304a}''',
       '''document.querySelectorAll('.tl div').forEach(el=>{el.addEventListener('mousemove',e=>{const r=el.getBoundingClientRect(),y=(e.clientY-r.top)/r.height-.5;el.style.transform='rotateX('+(-y*16)+'deg) translateX(6px)'},{});el.addEventListener('mouseleave',()=>el.style.transform='')});''')

    mk("21-interact", "09-paint-cursor", "画笔拖尾", "paint-brush",
       "按住鼠标像画笔一样涂鸦，画布留痕，儿童/创意类互动。",
       "JS pointer 绘制连续线条",
       '<canvas class="pb"></canvas>',
       '''.pb{position:absolute;inset:0;width:100%;height:100%;background:#121622;cursor:crosshair}''',
       '''const cv=document.querySelector('.pb'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;x.lineWidth=6;x.lineCap='round';x.lineJoin='round';let on=false;const hue=h=>'hsl('+(Date.now()/8%360)+' 85% 60%)';cv.addEventListener('pointerdown',e=>{on=true;const r=cv.getBoundingClientRect();x.beginPath();x.moveTo(e.clientX-r.left,e.clientY-r.top);x.strokeStyle=hue()});cv.addEventListener('pointermove',e=>{if(!on)return;const r=cv.getBoundingClientRect();x.lineTo(e.clientX-r.left,e.clientY-r.top);x.stroke()});window.addEventListener('pointerup',()=>on=false);''')

    mk("21-interact", "10-toggle-theme", "主题开关", "theme-toggle",
       "日/夜模式切换按钮，图标平滑 morph，设置区常客。",
       "JS 切换 class + CSS 过渡",
       '<button class="tt"><span class="tt-sun">☀</span><span class="tt-moon">🌙</span><i></i></button>',
       '''.tt{position:relative;width:72px;height:36px;border-radius:999px;border:1px solid #3a4a6b;background:#1e293b;cursor:pointer}
.tt i{position:absolute;left:3px;top:3px;width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,#fbbf24,#f59e0b);transition:transform .4s cubic-bezier(.3,1.4,.5,1),background .4s}
.tt.night i{transform:translateX(36px);background:linear-gradient(135deg,#818cf8,#6366f1)}
.tt span{position:absolute;top:7px;font-size:16px;transition:opacity .3s;z-index:1}
.tt-sun{left:8px}.tt-moon{right:8px;opacity:.4}
.tt.night .tt-sun{opacity:.4}.tt.night .tt-moon{opacity:1}''',
       '''document.querySelector('.tt').addEventListener('click',function(){this.classList.toggle('night')});''')

    # ==================== 22 玻璃拟态 ====================
    mk("22-glass", "01-liquid-glass", "液态玻璃", "liquid-glass",
       "苹果 iOS 26 同款液态玻璃，边缘折射背景，可拖动。",
       "backdrop-filter + SVG feDisplacementMap 折射",
       '<div class="lg"><div class="lg-bg">GLASS</div><svg width="0" height="0"><defs><filter id="lgf"><feGaussianBlur in="SourceGraphic" stdDeviation="4"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter></defs></svg><div class="lg-pill">拖动玻璃 ↗</div></div>',
       '''.lg{position:relative;width:100%;height:100%;background:radial-gradient(circle at 20% 30%,#7c8cff,transparent 45%),radial-gradient(circle at 80% 70%,#e879f9,transparent 45%),#1a1040;overflow:hidden;touch-action:none}
.lg-bg{position:absolute;inset:0;display:grid;place-items:center;font-size:70px;font-weight:900;color:rgba(255,255,255,.12)}
.lg-pill{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);padding:16px 30px;border-radius:999px;font-weight:700;color:#fff;cursor:grab;background:rgba(255,255,255,.14);backdrop-filter:blur(12px) saturate(1.6);border:1px solid rgba(255,255,255,.35);box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 10px 30px rgba(0,0,0,.3)}''',
       '''const a=document.querySelector('.lg'),p=a.querySelector('.lg-pill');let on=false;p.addEventListener('pointerdown',e=>{on=true;p.setPointerCapture(e.pointerId);p.style.cursor='grabbing'});p.addEventListener('pointermove',e=>{if(!on)return;const r=a.getBoundingClientRect();p.style.left=(e.clientX-r.left)+'px';p.style.top=(e.clientY-r.top)+'px'});window.addEventListener('pointerup',()=>{on=false;p.style.cursor='grab'});''')

    mk("22-glass", "02-glass-card", "毛玻璃卡片", "glassmorphism-card",
       "半透明模糊卡片叠在彩色背景上，现代 UI 的标志性材质。",
       "backdrop-filter: blur(); 半透明边框",
       '<div class="gc"><div class="gc-orb o1"></div><div class="gc-orb o2"></div><div class="gc-card"><b>Premium</b><span>模糊通透的玻璃质感</span></div></div>',
       '''.gc{position:relative;width:100%;height:100%;background:linear-gradient(135deg,#1e3a8a,#7e22ce);overflow:hidden;display:grid;place-items:center}
.gc-orb{position:absolute;border-radius:50%;filter:blur(20px)}
.o1{width:150px;height:150px;background:#22d3ee;left:20px;top:10px}
.o2{width:140px;height:140px;background:#f472b6;right:20px;bottom:10px}
.gc-card{position:relative;z-index:1;width:220px;padding:22px;border-radius:18px;background:rgba(255,255,255,.12);backdrop-filter:blur(16px) saturate(1.4);border:1px solid rgba(255,255,255,.3);box-shadow:0 8px 32px rgba(0,0,0,.3);display:flex;flex-direction:column;gap:6px;color:#fff}
.gc-card b{font-size:20px}.gc-card span{font-size:12px;opacity:.85}''')

    mk("22-glass", "03-glass-nav", "玻璃态导航", "glass-nav",
       "顶部悬浮的毛玻璃导航栏，滚动内容从下方透出。",
       "backdrop-filter + sticky 视觉",
       '<div class="gn"><div class="gn-bg">SCROLL CONTENT</div><nav>◉ Home &nbsp; ✦ About &nbsp; ⚙ Settings</nav></div>',
       '''.gn{position:relative;width:100%;height:100%;background:linear-gradient(#0f172a,#1e3a5f);overflow:hidden}
.gn-bg{position:absolute;inset:0;display:grid;place-items:center;color:#334155;font-size:28px;font-weight:900}
.gn nav{position:absolute;top:16px;left:50%;transform:translateX(-50%);padding:12px 22px;border-radius:999px;background:rgba(255,255,255,.1);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.25);color:#e2e8f0;font-size:13px;font-weight:600;white-space:nowrap;box-shadow:0 8px 24px rgba(0,0,0,.3)}''')

    mk("22-glass", "04-frosted-input", "磨砂输入框", "frosted-input",
       "玻璃质感的输入框，聚焦时高亮，登录/搜索框高级感。",
       "backdrop-filter + focus 状态",
       '<div class="fi"><div class="fi-orb"></div><input placeholder="请输入内容…"></div>',
       '''.fi{position:relative;width:100%;height:100%;background:linear-gradient(135deg,#0891b2,#4f46e5);display:grid;place-items:center;overflow:hidden}
.fi-orb{position:absolute;width:160px;height:160px;border-radius:50%;background:#f472b6;filter:blur(30px);left:30px;top:0}
.fi input{position:relative;width:230px;padding:14px 18px;border-radius:14px;border:1px solid rgba(255,255,255,.4);background:rgba(255,255,255,.15);backdrop-filter:blur(10px);color:#fff;font-size:14px;outline:none;transition:.25s}
.fi input::placeholder{color:rgba(255,255,255,.7)}
.fi input:focus{background:rgba(255,255,255,.25);border-color:#fff;box-shadow:0 0 0 4px rgba(255,255,255,.15);width:250px}''')

    mk("22-glass", "05-glass-button", "玻璃质感按钮", "glass-button",
       "带内高光与折射边的玻璃按钮，深色背景上的精致 CTA。",
       "多层 inset shadow + backdrop-filter",
       '<button class="gb2">Glass Button</button>',
       '''.gb2{padding:16px 34px;border-radius:14px;border:1px solid rgba(255,255,255,.4);background:rgba(255,255,255,.12);backdrop-filter:blur(10px);color:#fff;font-size:15px;font-weight:700;cursor:pointer;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),inset 0 -1px 0 rgba(255,255,255,.1),0 8px 24px rgba(0,0,0,.3);transition:.25s}
.gb2:hover{background:rgba(255,255,255,.22);transform:translateY(-2px);box-shadow:inset 0 1px 0 rgba(255,255,255,.6),0 12px 30px rgba(0,0,0,.4)}''')

    mk("22-glass", "06-neumorphism", "新拟态凹凸", "neumorphism",
       "柔和双面阴影制造凸起/凹陷的软 UI，仪表盘控件。",
       "双向 box-shadow 明暗",
       '<div class="nm"><div class="nm-raise">凸起</div><div class="nm-press">按下</div></div>',
       '''.nm{display:flex;gap:20px;background:#e0e5ec;padding:30px;border-radius:16px}
.nm-raise,.nm-press{width:90px;height:90px;border-radius:20px;display:grid;place-items:center;color:#64748b;font-weight:700;background:#e0e5ec}
.nm-raise{box-shadow:9px 9px 16px #b8bec7,-9px -9px 16px #ffffff}
.nm-press{box-shadow:inset 9px 9px 16px #b8bec7,inset -9px -9px 16px #ffffff}''')

    # ==================== 23 2026 新潮 ====================
    mk("23-trend", "01-dot-grid", "点阵光场", "interactive-dot-grid",
       "鼠标经过时点阵被推开并点亮，2026 最火的交互背景之一。",
       "Canvas 点阵 + 120px 半径斥力",
       '<canvas class="dg"></canvas>',
       '''.dg{position:absolute;inset:0;width:100%;height:100%;background:#0b1020}''',
       '''const cv=document.querySelector('.dg'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const gap=20,cols=Math.ceil(cv.width/gap),rows=Math.ceil(cv.height/gap);let mx=-999,my=-999;cv.addEventListener('mousemove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});cv.addEventListener('mouseleave',()=>{mx=my=-999});function loop(){x.clearRect(0,0,cv.width,cv.height);for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){let px=i*gap,py=j*gap;const dx=px-mx,dy=py-my,d=Math.hypot(dx,dy)||1;let r=1.5,c='#2a3350';if(d<90){const f=(90-d)/90;px+=dx/d*f*14;py+=dy/d*f*14;r=1.5+f*2.5;c='#7c8cff'}x.fillStyle=c;x.beginPath();x.arc(px,py,r,0,7);x.fill()}requestAnimationFrame(loop)}loop();''')

    mk("23-trend", "02-variable-font", "可变字重跟随", "variable-font-hover",
       "鼠标靠近哪个字，哪个字变粗变大，可变字体交互。",
       "JS 按距离插值 font-weight + translateY",
       '<div class="vf"><span>D</span><span>E</span><span>S</span><span>I</span><span>G</span><span>N</span></div>',
       '''.vf{display:flex;gap:8px;font-size:46px;color:#e7eaf2}
.vf span{display:inline-block;font-variation-settings:'wght' 300;transition:font-variation-settings .2s,transform .2s,color .2s;cursor:default;font-weight:300}''',
       '''const ss=[...document.querySelectorAll('.vf span')];document.querySelector('.vf').addEventListener('mousemove',e=>{ss.forEach(s=>{const r=s.getBoundingClientRect(),d=Math.abs(e.clientX-(r.left+r.width/2));const w=d<100?300+(100-d)/100*600:300;s.style.fontVariationSettings="'wght' "+w;s.style.fontWeight=Math.round(w);s.style.transform='translateY(-'+(w-300)/600*12+'px)';s.style.color=w>500?'#7c8cff':'#e7eaf2'})});document.querySelector('.vf').addEventListener('mouseleave',()=>ss.forEach(s=>{s.style.fontWeight=300;s.style.transform='';s.style.color='#e7eaf2'}));''')

    mk("23-trend", "03-glow-border", "边框追光", "glow-border",
       "多张卡片共用光源，边框跟着鼠标发亮，Linear/Vercel 同款。",
       "radial-gradient at mouse + mask-composite 挖空边框",
       '<div class="glb"><div class="glb-card"><b>Project Alpha</b><small>把鼠标移上来</small></div><div class="glb-card"><b>Project Beta</b><small>边框会追光</small></div></div>',
       '''.glb{display:flex;gap:14px}
.glb-card{position:relative;width:150px;height:110px;border-radius:14px;background:#161b2e;display:flex;flex-direction:column;justify-content:center;gap:5px;padding:16px;--x:50%;--y:50%}
.glb-card::before{content:"";position:absolute;inset:0;border-radius:14px;padding:1.5px;background:radial-gradient(180px circle at var(--x) var(--y),#7c8cff,transparent 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.glb-card b{color:#e7eaf2;font-size:14px}.glb-card small{color:#64748b;font-size:11px}''',
       '''document.querySelectorAll('.glb-card').forEach(c=>c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',(e.clientX-r.left)+'px');c.style.setProperty('--y',(e.clientY-r.top)+'px')}));''')

    mk("23-trend", "04-blur-reveal", "模糊渐显标题", "blur-reveal",
       "标题逐字从模糊中浮现，产品官网首屏标配。",
       "blur 12px→0; delay 45ms",
       '<div class="brv"><span>让</span><span>每</span><span>个</span><span>字</span><span>清</span><span>晰</span></div>',
       '''.brv{display:flex;gap:6px;font-size:44px;font-weight:800;color:#e7eaf2}
.brv span{display:inline-block;opacity:0;filter:blur(12px);transform:translateY(12px);animation:brv .9s cubic-bezier(.2,.8,.2,1) forwards}
.brv span:nth-child(1){animation-delay:.05s}.brv span:nth-child(2){animation-delay:.1s}.brv span:nth-child(3){animation-delay:.15s}.brv span:nth-child(4){animation-delay:.2s}.brv span:nth-child(5){animation-delay:.25s}.brv span:nth-child(6){animation-delay:.3s}
@keyframes brv{to{opacity:1;filter:blur(0);transform:translateY(0)}}''')

    mk("23-trend", "05-mix-blend-headline", "混色大字", "mix-blend-headline",
       "大字压在流动色块上，颜色随背景自动反相，前卫海报感。",
       "mix-blend-mode: difference/exclusion",
       '<div class="mbh"><i></i><i></i><h2>CREATIVE</h2></div>',
       '''.mbh{position:relative;width:100%;height:100%;background:#0b1020;display:grid;place-items:center;overflow:hidden}
.mbh i{position:absolute;width:200px;height:200px;border-radius:50%;filter:blur(30px);animation:mbh 6s ease-in-out infinite alternate}
.mbh i:nth-child(1){background:#7c8cff;left:10%;top:10%}
.mbh i:nth-child(2){background:#22d3ee;right:10%;bottom:10%;animation-delay:-3s}
.mbh h2{position:relative;font-size:48px;font-weight:900;color:#fff;mix-blend-mode:difference}
@keyframes mbh{to{transform:translate(60px,40px) scale(1.2)}}''')

    mk("23-trend", "05b-scroll-light", "逐字点亮", "scroll-text-light",
       "文字随滚动被逐字点亮，苹果产品页的经典宣言效果。",
       "IntersectionObserver + 逐字 opacity 插值",
       '<div class="slt"><p id="sltp">每一次滚动，都是一次点亮的过程</p><div class="sltbar">在框内滚动 ↑↓</div></div>',
       '''.slt{width:100%;height:100%;display:grid;place-items:center;background:#0b1020}
.slt p{max-width:280px;text-align:center;font-size:22px;font-weight:700;line-height:1.6}
.slt p span{opacity:.15;transition:opacity .2s,color .2s}
.slt p span.on{opacity:1;color:#7c8cff}
.sltbar{position:absolute;bottom:8px;font-size:11px;color:#475569}''',
       '''const p=document.getElementById('sltp');p.innerHTML=[...p.textContent].map(c=>'<span>'+c+'</span>').join('');const ss=[...p.querySelectorAll('span')];let k=0;setInterval(()=>{ss.forEach(s=>s.classList.remove('on'));for(let i=0;i<Math.min(k+1,ss.length);i++)ss[i].classList.add('on');k=(k+1)%(ss.length+6)},120);''')

    mk("23-trend", "06-interactive-mesh", "交互式网格渐变", "interactive-mesh",
       "三团彩色光斑跟随鼠标游走，SaaS 落地页的梦幻背景。",
       "3 blob 跟随鼠标 + CSS ease 过渡",
       '<div class="im"><i class="b1"></i><i class="b2"></i><i class="b3"></i><span>移动鼠标 ✦</span></div>',
       '''.im{position:relative;width:100%;height:100%;background:radial-gradient(circle at 70% 30%,#065f46,transparent 60%),#0b1020;overflow:hidden;--x:50%;--y:50%}
.im i{position:absolute;width:180px;height:180px;border-radius:50%;filter:blur(40px);transition:left .35s ease-out,top .35s ease-out;pointer-events:none}
.im .b1{background:rgba(124,140,255,.7)}.im .b2{background:rgba(232,121,249,.6)}.im .b3{background:rgba(34,211,238,.6)}
.im span{position:relative;color:rgba(255,255,255,.4);display:grid;place-items:center;height:100%;font-size:14px}''',
       '''const a=document.querySelector('.im'),bs=[a.querySelector('.b1'),a.querySelector('.b2'),a.querySelector('.b3')];const off=[[0,0],[-40,30],[40,-30]];a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;bs.forEach((b,i)=>{b.style.left=(x+off[i][0]-90)+'px';b.style.top=(y+off[i][1]-90)+'px'})});''')

    # ==================== 24 Canvas 特效 ====================
    mk("24-canvas", "01-fluid-trail", "流体拖尾", "fluid-trail",
       "鼠标划过留下星云般柔和流体光影，沉浸式创意站效果。",
       "canvas 粒子流 + 光晕叠加",
       '<canvas class="ft"></canvas>',
       '''.ft{position:absolute;inset:0;width:100%;height:100%;background:#070b1a}''',
       '''const cv=document.querySelector('.ft'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;let ps=[];cv.addEventListener('mousemove',e=>{const r=cv.getBoundingClientRect();for(let i=0;i<3;i++)ps.push({x:e.clientX-r.left,y:e.clientY-r.top,vx:(Math.random()-.5)*2,vy:(Math.random()-.5)*2,l:1,h:(Date.now()/10+i*30)%360})});function loop(){x.globalCompositeOperation='source-over';x.fillStyle='rgba(7,11,26,.08)';x.fillRect(0,0,cv.width,cv.height);x.globalCompositeOperation='lighter';ps.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.l-=.008;const g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,20);g.addColorStop(0,'hsla('+p.h+',90%,60%,'+p.l+')');g.addColorStop(1,'transparent');x.fillStyle=g;x.fillRect(p.x-20,p.y-20,40,40)});ps=ps.filter(p=>p.l>0);requestAnimationFrame(loop)}loop();''')

    mk("24-canvas", "02-audio-visualizer", "音频波形可视化", "audio-visualizer",
       "跳动的频谱柱状波形，音乐播放器、节奏场景。",
       "canvas 正弦叠加模拟 FFT 频谱",
       '<canvas class="av"></canvas>',
       '''.av{position:absolute;inset:0;width:100%;height:100%;background:#0b1020}''',
       '''const cv=document.querySelector('.av'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;let t=0;function loop(){x.clearRect(0,0,cv.width,cv.height);const n=40,bw=cv.width/n;for(let i=0;i<n;i++){const h=(Math.sin(t+i*.5)+Math.sin(t*1.7+i*.3)+2)*30+10;const g=x.createLinearGradient(0,cv.height,0,cv.height-h);g.addColorStop(0,'#7c8cff');g.addColorStop(1,'#22d3ee');x.fillStyle=g;x.fillRect(i*bw+2,cv.height-h,bw-4,h)}t+=.08;requestAnimationFrame(loop)}loop();''')

    mk("24-canvas", "03-thermal", "热成像扫描", "thermal-vision",
       "扫描线把画面映射成热成像调色板，科幻监控风。",
       "canvas + 伪彩色亮度映射",
       '<div class="th"><canvas class="thc"></canvas><div class="th-scan"></div></div>',
       '''.th{position:relative;width:100%;height:100%;background:#000}
.thc{position:absolute;inset:0;width:100%;height:100%}
.th-scan{position:absolute;left:0;right:0;height:3px;background:#fde047;box-shadow:0 0 12px #fde047;animation:ths 3s linear infinite}
@keyframes ths{0%{top:0}100%{top:100%}}''',
       '''const cv=document.querySelector('.thc'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;let t=0;function loop(){const w=cv.width,h=cv.height,img=x.createImageData(w,h);for(let y=0;y<h;y+=2)for(let px=0;px<w;px+=2){const v=(Math.sin(px*.03+t)+Math.cos(y*.04-t)+Math.sin((px+y)*.02))*0.5+0.5;let r,g,b;if(v<.33){r=30;g=0;b=90+((v/.33)*80|0)}else if(v<.66){const u=(v-.33)/.33;r=(u*200)|0;g=(40+u*180)|0;b=60}else{const u=(v-.66)/.34;r=240;g=(220-u*120)|0;b=0}for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){const idx=((y+dy)*w+(px+dx))*4;img.data[idx]=r;img.data[idx+1]=g;img.data[idx+2]=b;img.data[idx+3]=255}}x.putImageData(img,0,0);t+=.03;requestAnimationFrame(loop)}loop();''')

    mk("24-canvas", "04-ascii-donut", "ASCII 甜甜圈", "ascii-donut",
       "纯数学渲染的字符 3D 甜甜圈，硬核复古终端风。",
       "canvas 字符 + 光照投影计算",
       '<pre class="ad"></pre>',
       '''.ad{font:8px/8px ui-monospace,monospace;color:#4ade80;margin:0;background:#08120a;text-shadow:0 0 4px rgba(74,222,128,.5)}''',
       '''const el=document.querySelector('.ad'),W=80,H=30;let A=0,B=0;function loop(){const z=new Array(W*H).fill(' '),buf=new Array(W*H).fill(0),chars='.,-~:;=!*#$@';for(let j=0;j<6.28;j+=.07)for(let i=0;i<6.28;i+=.02){const c=Math.sin(i),d=Math.cos(j),e=Math.sin(A),f=Math.sin(j),g=Math.cos(A),h=d+2,D=1/(c*h*e+f*Math.sin(A)+5),l=Math.cos(i),m=Math.cos(B),n=Math.sin(B),t=c*h*g-f*e;let x=Math.floor(W/2+30*D*(l*h*m-t*n)),y=Math.floor(H/2+15*D*(l*h*n+t*m)),o=x+W*y;if(x>=0&&x<W&&y>=0&&y<H&&D>buf[o]){buf[o]=D;const L=Math.floor(8*((f*e-c*d*g)*m-c*d*e-f*g-l*n*d));z[o]=chars[L>0?L<12?L:11:0]}}let s='';for(let k=0;k<W*H;k++)s+=(k%W===0?'\\n':'')+z[k];el.textContent=s;A+=.04;B+=.02;requestAnimationFrame(loop)}loop();''')

    mk("24-canvas", "05-star-warp", "星际穿越", "star-warp",
       "星点从中心急速向外飞驰，科幻跳跃、加载过渡。",
       "canvas 3D 透视星点 + 加速",
       '<canvas class="wp"></canvas>',
       '''.wp{position:absolute;inset:0;width:100%;height:100%;background:#05070f}''',
       '''const cv=document.querySelector('.wp'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const cx=cv.width/2,cy=cv.height/2;const ps=Array.from({length:180},()=>({x:(Math.random()-.5)*cv.width*2,y:(Math.random()-.5)*cv.height*2,z:Math.random()*cv.width+1}));function loop(){x.fillStyle='rgba(5,7,15,.3)';x.fillRect(0,0,cv.width,cv.height);ps.forEach(p=>{p.z-=6;if(p.z<1){p.x=(Math.random()-.5)*cv.width*2;p.y=(Math.random()-.5)*cv.height*2;p.z=cv.width}const sx=p.x/p.z*cx+cx,sy=p.y/p.z*cy+cy,px=p.x/(p.z+6)*cx+cx,py=p.y/(p.z+6)*cy+cy;x.strokeStyle='rgba(167,199,255,'+(1-p.z/cv.width)+')';x.lineWidth=Math.max(.5,2*(1-p.z/cv.width));x.beginPath();x.moveTo(px,py);x.lineTo(sx,sy);x.stroke()});requestAnimationFrame(loop)}loop();''')

    mk("24-canvas", "06-ripple-field", "水波涟漪场", "ripple-field",
       "点击水面产生层层涟漪并相互干涉，解压互动背景。",
       "canvas 波纹叠加 + 衰减",
       '<canvas class="rf"></canvas>',
       '''.rf{position:absolute;inset:0;width:100%;height:100%;background:#06121e}''',
       '''const cv=document.querySelector('.rf'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;let rs=[],t=0;cv.addEventListener('click',e=>{const r=cv.getBoundingClientRect();rs.push({x:e.clientX-r.left,y:e.clientY-r.top,t:0})});function loop(){t++;const img=x.createImageData(cv.width,cv.height);for(let y=0;y<cv.height;y+=3)for(let px=0;px<cv.width;px+=3){let v=0;rs.forEach(r=>{const d=Math.hypot(px-r.x,y-r.y),wave=Math.sin(d*.15-r.t*.25)*Math.exp(-d*.012)*Math.exp(-r.t*.008);v+=wave});const c=Math.max(0,Math.min(255,30+v*90))|0;for(let dy=0;dy<3;dy++)for(let dx=0;dx<3;dx++){const idx=((y+dy)*cv.width+px+dx)*4;img.data[idx]=c*.3;img.data[idx+1]=c*.7;img.data[idx+2]=c;img.data[idx+3]=255}}x.putImageData(img,0,0);rs.forEach(r=>r.t++);rs=rs.filter(r=>r.t<200);requestAnimationFrame(loop)}loop();''')

    # ==================== 25 物理动效 ====================
    mk("25-physics", "01-gravity-drop", "重力落体", "gravity-drop",
       "方块带重力和弹性落地，物理引擎手感。",
       "JS 重力加速度 + 反弹衰减",
       '<div class="gd"><div class="gd-ball"></div><div class="gd-floor"></div></div>',
       '''.gd{position:relative;width:100%;height:100%;background:#0f172a}
.gd-ball{position:absolute;left:50%;top:20px;width:44px;height:44px;margin-left:-22px;border-radius:12px;background:linear-gradient(135deg,#7c8cff,#e879f9);box-shadow:0 8px 20px rgba(0,0,0,.4)}
.gd-floor{position:absolute;left:10%;right:10%;bottom:20px;height:6px;border-radius:6px;background:#334155}''',
       '''const a=document.querySelector('.gd'),b=a.querySelector('.gd-ball'),floor=a.clientHeight-20-44;let y=0,v=0;function loop(){v+=.6;y+=v;if(y>=floor){y=floor;v*=-.72;if(Math.abs(v)<1)v=0}else if(y<0){y=0;v=0}if(y===0&&v===0){y=0;v=-14}b.style.transform='translateY('+y+'px)';requestAnimationFrame(loop)}loop();''')

    mk("25-physics", "02-collision", "弹球碰撞", "ball-collision",
       "多球在容器内自由碰撞反弹，重力与动量直观呈现。",
       "canvas 圆碰撞 + 动量守恒",
       '<canvas class="bc2"></canvas>',
       '''.bc2{position:absolute;inset:0;width:100%;height:100%;background:#0b1020}''',
       '''const cv=document.querySelector('.bc2'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const cols=['#7c8cff','#e879f9','#22d3ee','#fbbf24','#34d399'];const bs=Array.from({length:9},()=>({x:30+Math.random()*(cv.width-60),y:30+Math.random()*(cv.height-60),vx:(Math.random()-.5)*5,vy:(Math.random()-.5)*5,r:12,c:cols[(Math.random()*cols.length)|0]}));function loop(){x.clearRect(0,0,cv.width,cv.height);bs.forEach(b=>{b.x+=b.vx;b.y+=b.vy;b.vy+=.08;if(b.x<b.r||b.x>cv.width-b.r)b.vx*=-1;if(b.y<b.r||b.y>cv.height-b.r)b.vy*=-.9;for(const o of bs){if(o===b)continue;const d=Math.hypot(b.x-o.x,b.y-o.y);if(d<b.r+o.r&&d>0){const ang=Math.atan2(o.y-b.y,o.x-b.x),sp=Math.hypot(b.vx,b.vy);b.vx=-Math.cos(ang)*sp;b.vy=-Math.sin(ang)*sp}}x.fillStyle=b.c;x.beginPath();x.arc(b.x,b.y,b.r,0,7);x.fill()});requestAnimationFrame(loop)}loop();''')

    mk("25-physics", "03-spring-card", "弹簧跟手卡片", "spring-card",
       "卡片跟随鼠标弹性摆动，松手回弹，果冻般手感。",
       "JS 弹簧插值 LERP",
       '<div class="spc"><div class="spc-card">Spring ✦</div></div>',
       '''.spc{width:100%;height:100%;display:grid;place-items:center;perspective:600px}
.spc-card{padding:24px 36px;border-radius:18px;background:linear-gradient(135deg,#7c8cff,#e879f9);color:#fff;font-weight:800;font-size:20px;box-shadow:0 12px 30px rgba(0,0,0,.4)}''',
       '''const a=document.querySelector('.spc'),c=a.querySelector('.spc-card');let tx=0,ty=0,px=0,py=0,vx=0,vy=0;a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect();tx=(e.clientX-r.left-r.width/2)*.25;ty=(e.clientY-r.top-r.height/2)*.25});a.addEventListener('mouseleave',()=>{tx=ty=0});function loop(){vx=(tx-px)*.12+ vx*.78;vy=(ty-py)*.12+vy*.78;px+=vx;py+=vy;c.style.transform='translate('+px+'px,'+py+'px) rotateX('+(-py*.8)+'deg) rotateY('+(px*.8)+'deg)';requestAnimationFrame(loop)}loop();''')

    mk("25-physics", "04-wobble", "果冻摇摆", "wobble-jelly",
       "元素落地/悬停时果冻般晃动，俏皮的反馈感。",
       "transform skew + scale 衰减",
       '<button class="wb">戳我一下</button>',
       '''.wb{padding:18px 34px;border:0;border-radius:16px;background:linear-gradient(135deg,#34d399,#059669);color:#fff;font-size:16px;font-weight:800;cursor:pointer}
.wb:hover{animation:wb 1s cubic-bezier(.3,1.4,.5,1)}
@keyframes wb{0%{transform:scale(1)}20%{transform:scale(1.15,.85) skewX(-6deg)}40%{transform:scale(.9,1.1) skewX(5deg)}60%{transform:scale(1.05,.95) skewX(-3deg)}80%{transform:scale(.98,1.02)}100%{transform:scale(1)}}''')

    mk("25-physics", "05-domino", "多米诺骨牌", "domino",
       "一排骨牌依次倒下，错峰级联的连锁反应。",
       "rotateZ 依次延时",
       '<div class="dm">' + ''.join('<i style="--i:' + str(i) + '"></i>' for i in range(10)) + '</div>',
       '''.dm{display:flex;gap:6px;align-items:flex-end;height:120px}
.dm i{width:12px;height:70px;border-radius:3px;background:linear-gradient(#7c8cff,#4338ca);transform-origin:bottom;animation:dm 4s ease-in infinite;animation-delay:calc(var(--i)*.18s)}
@keyframes dm{0%,10%{transform:rotate(0)}25%,85%{transform:rotate(75deg)}100%{transform:rotate(0)}}''')

    mk("25-physics", "06-magnet-balls", "磁吸碰撞球", "magnet-balls",
       "鼠标吸引一堆小球聚拢又弹开，解压的物理玩具。",
       "canvas 引力 + 阻尼",
       '<canvas class="mgb"></canvas>',
       '''.mgb{position:absolute;inset:0;width:100%;height:100%;background:#0e1020}''',
       '''const cv=document.querySelector('.mgb'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const ps=Array.from({length:24},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,vx:0,vy:0,r:6+Math.random()*6}));let mx=-999,my=-999;cv.addEventListener('mousemove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});cv.addEventListener('mouseleave',()=>mx=my=-999);function loop(){x.clearRect(0,0,cv.width,cv.height);ps.forEach(p=>{const dx=mx-p.x,dy=my-p.y,d=Math.hypot(dx,dy)||1;if(d<200){p.vx+=dx/d*.6;p.vy+=dy/d*.6}p.vx*=.94;p.vy*=.94;p.x+=p.vx;p.y+=p.vy;if(p.x<p.r||p.x>cv.width-p.r)p.vx*=-1;if(p.y<p.r||p.y>cv.height-p.r)p.vy*=-1;x.fillStyle='#a5b4fc';x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()});requestAnimationFrame(loop)}loop();''')

    # ==================== 26 景深视差 ====================
    mk("26-depth", "01-mouse-parallax", "鼠标视差", "mouse-parallax",
       "背景/中景/前景随鼠标朝不同方向移动，纵深感立现。",
       "JS 写 --mx/--my; 各层差速 20-50px",
       '<div class="pxd"><div class="layer l1">远山</div><div class="layer l2">🏔</div><div class="layer l3">🌲 🌲</div></div>',
       '''.pxd{position:relative;width:100%;height:100%;background:linear-gradient(#1e3a8a,#7e22ce);overflow:hidden}
.pxd .layer{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);transition:transform .15s ease-out}
.l1{font-size:60px;font-weight:900;color:rgba(255,255,255,.1)}
.l2{font-size:70px}.l3{font-size:36px;bottom:10px;top:auto}''',
       '''const a=document.querySelector('.pxd'),ls=[[a.querySelector('.l1'),10],[a.querySelector('.l2'),25],[a.querySelector('.l3'),45]];a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect(),nx=(e.clientX-r.left-r.width/2)/r.width,ny=(e.clientY-r.top-r.height/2)/r.height;ls.forEach(([el,f])=>{const base=el.classList.contains('l3')?'translateX(-50%)':'translate(-50%,-50%)';el.style.transform=base+' translate('+(-nx*f*2)+'px,'+(-ny*f*2)+'px)'})});''')

    mk("26-depth", "02-coverflow", "3D 封面流", "coverflow",
       "封面以 3D 弧形排列，鼠标滑动切换，相册/作品集。",
       "rotateY + translateZ 弧形布局",
       '<div class="cf3">' + ''.join('<div class="cf3-i" style="--i:' + str(i) + '">' + str(i+1) + '</div>' for i in range(5)) + '</div>',
       '''.cf3{position:relative;width:100%;height:100%;display:grid;place-items:center;perspective:800px;transform-style:preserve-3d}
.cf3-i{position:absolute;width:110px;height:150px;border-radius:12px;display:grid;place-items:center;font-size:32px;font-weight:800;color:#fff;background:linear-gradient(135deg,hsl(calc(220 + var(--i)*30) 80% 60%),hsl(calc(280 + var(--i)*20) 80% 50%));box-shadow:0 12px 30px rgba(0,0,0,.5);transition:transform .4s;transform:translateX(calc((var(--i) - 2)*70px)) rotateY(calc((var(--i) - 2)*-25deg)) translateZ(calc((var(--i) - 2)*-30px))}''',
       '''const items=[...document.querySelectorAll('.cf3-i')];let cur=2;document.querySelector('.cf3').addEventListener('click',e=>{cur=(cur+1)%items.length;items.forEach((el,i)=>{let d=(i-cur+items.length)%items.length;if(d>2)d-=items.length;el.style.transform='translateX('+(d*70)+'px) rotateY('+(d*-25)+'deg) translateZ('+(Math.abs(d)*-30)+'px)';el.style.zIndex=10-Math.abs(d)})});''')

    mk("26-depth", "03-layered-card", "分层视差卡片", "layered-card",
       "卡片内部图文分层，倾斜时产生景深错位。",
       "preserve-3d + translateZ 分层",
       '<div class="lpc"><div class="lpc-card"><span class="bg">CITY</span><span class="mid">🏙️</span><span class="fg">✦ EXPLORE</span></div></div>',
       '''.lpc{width:100%;height:100%;display:grid;place-items:center;perspective:700px}
.lpc-card{position:relative;width:220px;height:140px;border-radius:16px;background:linear-gradient(135deg,#1e3a8a,#4c1d95);transform-style:preserve-3d;transition:transform .15s;display:grid;place-items:center;overflow:hidden}
.lpc-card span{position:absolute}
.lpc .bg{font-size:36px;font-weight:900;color:rgba(255,255,255,.15);transform:translateZ(0)}
.lpc .mid{font-size:54px;transform:translateZ(35px)}
.lpc .fg{font-size:12px;color:#fff;font-weight:800;bottom:12px;right:14px;transform:translateZ(60px)}''',
       '''const a=document.querySelector('.lpc'),c=a.querySelector('.lpc-card');a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform='rotateX('+(-y*20)+'deg) rotateY('+(x*20)+'deg)'});a.addEventListener('mouseleave',()=>c.style.transform='');''')

    mk("26-depth", "04-sticky-stack", "堆叠卡片视差", "sticky-stack",
       "多张卡片滚动时层层堆叠错位，时间线、步骤展示。",
       "translateY + scale 递进",
       '<div class="sts"><div style="--i:0">STEP 1</div><div style="--i:1">STEP 2</div><div style="--i:2">STEP 3</div></div>',
       '''.sts{position:relative;width:220px;height:130px}
.sts div{position:absolute;inset:0;display:grid;place-items:center;border-radius:14px;font-weight:800;color:#fff;background:linear-gradient(135deg,hsl(calc(230 + var(--i)*35) 80% 60%),hsl(calc(280 + var(--i)*30) 80% 50%));transform:translateY(calc(var(--i)*10px)) scale(calc(1 - var(--i)*.06));animation:sts 3.6s ease-in-out infinite;animation-delay:calc(var(--i)*-.3s);box-shadow:0 8px 24px rgba(0,0,0,.4)}
@keyframes sts{0%,25%{transform:translateY(calc(var(--i)*18px)) scale(calc(1 - var(--i)*.06))}60%,100%{transform:translateY(calc(var(--i)*8px)) scale(calc(1 - var(--i)*.06))}}''')

    mk("26-depth", "05-fake-3d-photo", "伪 3D 景深图", "fake-3d-photo",
       "一张平面随鼠标呈现立体纵深错觉，作品集封面。",
       "前景/背景分层反向位移",
       '<div class="f3d"><div class="f3d-sky"></div><div class="f3d-obj">🚀</div><div class="f3d-front">✦ ✦ ✦</div></div>',
       '''.f3d{position:relative;width:100%;height:100%;background:radial-gradient(circle at 50% 40%,#4c1d95,#0b1020);overflow:hidden}
.f3d>div{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);transition:transform .15s}
.f3d-sky{font-size:60px;opacity:.2}.f3d-obj{font-size:56px;filter:drop-shadow(0 8px 16px rgba(0,0,0,.5))}.f3d-front{font-size:18px;color:#fbbf24;top:auto;bottom:8px}''',
       '''const a=document.querySelector('.f3d');const L=[[a.querySelector('.f3d-sky'),15],[a.querySelector('.f3d-obj'),35],[a.querySelector('.f3d-front'),55]];a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect(),nx=(e.clientX-r.left-r.width/2)/r.width,ny=(e.clientY-r.top-r.height/2)/r.height;L.forEach(([el,f])=>{const b=el.classList.contains('.f3d-front')||el.classList.contains('f3d-front')?'translateX(-50%)':'translate(-50%,-50%)';el.style.transform=b+' translate('+(nx*f)+'px,'+(ny*f)+'px)'})});''')

    mk("26-depth", "06-perspective-grid", "透视网格 + 流星", "retro-grid-meteor",
       "80s 复古未来网格地面与划过的流星，赛博背景。",
       "rotateX 网格 + 流星 translate",
       '<div class="rgm"><div class="grid"></div><i class="meteor"></i></div>',
       '''.rgm{position:relative;width:100%;height:100%;background:linear-gradient(#160b2e,#3b1d5e);overflow:hidden;perspective:300px}
.rgm .grid{position:absolute;left:-50%;right:-50%;bottom:-30%;height:110%;background-image:linear-gradient(rgba(232,121,249,.5) 1px,transparent 1px),linear-gradient(90deg,rgba(124,140,255,.5) 1px,transparent 1px);background-size:36px 36px;transform:rotateX(72deg);animation:rg 1.5s linear infinite}
.meteor{position:absolute;width:120px;height:2px;background:linear-gradient(90deg,transparent,#fff);animation:mt 3s ease-in infinite;transform:rotate(-35deg)}
@keyframes rg{to{background-position:0 36px}}
@keyframes mt{0%{left:-100px;top:20px;opacity:1}60%,100%{left:120%;top:120px;opacity:0}}''')

    # ==================== 27 形变过渡 ====================
    mk("27-transform", "01-blob-morph-adv", "液态变形球", "blob-morph-advanced",
       "多个圆点聚散融合成不同形状，抽象装饰、加载动画。",
       "border-radius + rotate 复合动画",
       '<div class="bm">Morph</div>',
       '''.bm{width:160px;height:160px;display:grid;place-items:center;font-weight:800;color:#fff;background:linear-gradient(135deg,#7c8cff,#e879f9,#22d3ee);background-size:200% 200%;animation:bm 8s ease-in-out infinite, bg 6s linear infinite;box-shadow:0 20px 50px rgba(124,140,255,.4)}
@keyframes bm{0%,100%{border-radius:60% 40% 50% 50% / 50% 60% 40% 50%;transform:rotate(0) scale(1)}25%{border-radius:40% 60% 40% 60% / 60% 40% 60% 40%;transform:rotate(90deg) scale(1.1)}50%{border-radius:50% 50% 60% 40% / 40% 50% 50% 60%;transform:rotate(180deg) scale(.95)}75%{border-radius:55% 45% 45% 55% / 45% 55% 45% 55%;transform:rotate(270deg) scale(1.05)}}
@keyframes bg{to{background-position:200% 0}}''')

    mk("27-transform", "02-svg-morph-path", "SVG 路径变形", "svg-path-morph",
       "图标在星形/圆形/方形间平滑变形，状态切换。",
       "SVG animate d 属性",
       '<svg class="smp" viewBox="0 0 100 100"><path fill="#e879f9"><animate attributeName="d" dur="4s" repeatCount="indefinite" values="M50 10 L60 40 L95 40 L65 60 L75 95 L50 75 L25 95 L35 60 L5 40 L40 40 Z;M50 5 A45 45 0 1 1 49 5 Z;M20 20 L80 20 L80 80 L20 80 Z;M50 10 L60 40 L95 40 L65 60 L75 95 L50 75 L25 95 L35 60 L5 40 L40 40 Z"/></path></svg>',
       '''.smp{width:140px;height:140px;filter:drop-shadow(0 0 16px rgba(232,121,249,.6))}''')

    mk("27-transform", "03-flip-clock", "翻页时钟", "flip-clock",
       "数字像翻页钟一样上下翻转，倒计时、数据大屏。",
       "rotateX 半页翻转",
       '<div class="fck"><div class="digit"><span>2</span><i>8</i></div><div class="digit"><span>:</span></div><div class="digit"><span>0</span><i>9</i></div></div>',
       '''.fck{display:flex;gap:8px;font:800 40px ui-monospace,monospace}
.digit{position:relative;width:60px;height:80px;background:#1e293b;border-radius:10px;overflow:hidden;display:grid;place-items:center;color:#e7eaf2;box-shadow:0 6px 16px rgba(0,0,0,.4)}
.digit i{position:absolute;top:0;left:0;right:0;height:50%;background:#263449;display:grid;place-items:start center;font-style:normal;transform-origin:bottom;animation:flck 3s ease-in-out infinite}
.digit span{opacity:.3}
@keyframes flck{0%,45%{transform:rotateX(0)}55%,100%{transform:rotateX(-180deg)}}''')

    mk("27-transform", "04-accordion", "手风琴展开", "accordion",
       "横向面板点击展开，背景图平滑过渡。",
       "flex-grow 过渡",
       '<div class="acd"><i style="--c:#7c8cff">01</i><i style="--c:#e879f9">02</i><i style="--c:#22d3ee">03</i><i style="--c:#fbbf24">04</i></div>',
       '''.acd{display:flex;gap:6px;width:300px;height:140px}
.acd i{flex:1;border-radius:12px;background:var(--c);display:grid;place-items:center;font-style:normal;font-weight:800;color:#fff;font-size:20px;cursor:pointer;transition:flex .5s cubic-bezier(.2,.8,.2,1)}
.acd i:hover{flex:3}''')

    mk("27-transform", "05-morph-shape", "形状无缝切换", "shape-morph",
       "圆角矩形在药丸、方形、圆形间弹性变换。",
       "border-radius + transform 弹性",
       '<button class="msh">Tap me</button>',
       '''.msh{padding:20px 40px;border:0;background:linear-gradient(135deg,#7c8cff,#c084fc);color:#fff;font-weight:800;font-size:16px;cursor:pointer;border-radius:30px;transition:border-radius .5s cubic-bezier(.3,1.4,.5,1),transform .5s cubic-bezier(.3,1.4,.5,1)}
.msh:hover{border-radius:50%;transform:scale(1.1) rotate(-8deg)}''')

    mk("27-transform", "06-card-flip-3d", "翻转卡片", "card-flip-3d",
       "完整 3D 翻转卡片，正反面内容，会员卡、名片。",
       "rotateY + backface-visibility",
       '<div class="cf4"><div class="cf4-in"><div class="f">FRONT</div><div class="b">BACK</div></div></div>',
       '''.cf4{width:220px;height:140px;perspective:800px;cursor:pointer}
.cf4-in{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.2,.8,.2,1);animation:cf4 4s ease-in-out infinite}
.cf4:hover .cf4-in{transform:rotateY(180deg);animation:none}
.cf4 .f,.cf4 .b{position:absolute;inset:0;display:grid;place-items:center;border-radius:16px;font-weight:800;font-size:18px;backface-visibility:hidden;color:#fff}
.cf4 .f{background:linear-gradient(135deg,#7c8cff,#4338ca)}
.cf4 .b{background:linear-gradient(135deg,#0f766e,#115e59);transform:rotateY(180deg)}
@keyframes cf4{0%,42%{transform:rotateY(0)}58%,100%{transform:rotateY(180deg)}}''')

    # ==================== 28 实验字体 ====================
    mk("28-typo", "01-wave-3d-text", "3D 波浪字", "wave-3d-text",
       "文字呈巨大 3D 块状随鼠标起伏，点击回弹。",
       "text-shadow 层叠 + perspective",
       '<div class="w3t">WAVE</div>',
       '''.w3t{font:900 54px ui-monospace,monospace;color:#7c8cff;cursor:pointer;transition:transform .3s;transform-style:preserve-3d;text-shadow:1px 1px #5a68d8,2px 2px #4a56b8,3px 3px #3a4498,4px 4px #2a3278,5px 5px #1a2058,8px 12px 20px rgba(0,0,0,.6)}
.w3t:active{transform:scale(.9) rotateX(10deg)}''',
       '''const el=document.querySelector('.w3t');el.addEventListener('mousemove',e=>{const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.transform='perspective(400px) rotateX('+(-y*25)+'deg) rotateY('+(x*25)+'deg) translateZ(10px)'});el.addEventListener('mouseleave',()=>el.style.transform='');''')

    mk("28-typo", "02-outline-fill", "描边填充字", "outline-fill-text",
       "空心字被流动的色彩填充，潮牌、运动风标题。",
       "-webkit-text-stroke + background-clip 扫过",
       '<div class="of">OUTLINE</div>',
       '''.of{position:relative;font:900 44px ui-monospace,monospace;color:transparent;-webkit-text-stroke:1.5px #7c8cff}
.of::after{content:"OUTLINE";position:absolute;inset:0;background:linear-gradient(90deg,#e879f9,#22d3ee,#e879f9);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;clip-path:inset(0 100% 0 0);animation:of 3s ease-in-out infinite,ofbg 3s linear infinite}
@keyframes of{0%{clip-path:inset(0 100% 0 0)}50%,80%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 0 0 0)}}
@keyframes ofbg{to{background-position:200% 0}}''')

    mk("28-typo", "03-kinetic-type", "动态错版字", "kinetic-type",
       "文字层错峰错位重组，动态海报、片头标题。",
       "多 span 随机 translate/rotate",
       '<div class="kt"><span style="--i:0">K</span><span style="--i:1">I</span><span style="--i:2">N</span><span style="--i:3">E</span><span style="--i:4">T</span><span style="--i:5">I</span><span style="--i:6">C</span></div>',
       '''.kt{display:flex;gap:4px;font:900 44px ui-monospace,monospace;color:#e7eaf2}
.kt span{display:inline-block;animation:kt 3s ease-in-out infinite;animation-delay:calc(var(--i)*.1s)}
@keyframes kt{0%,100%{transform:translate(0,0) rotate(0)}25%{transform:translate(calc(var(--i)*2px),-10px) rotate(calc(var(--i)*3deg))}50%{transform:translate(calc(var(--i)*-2px),6px) rotate(calc(var(--i)*-3deg))}75%{transform:translate(4px,-4px) rotate(0)}}''')

    mk("28-typo", "04-letter-distort", "字符拉伸扭曲", "letter-distort",
       "鼠标靠近字符被放大镜般拉伸变形，实验字体站。",
       "JS scaleY + letter-spacing 插值",
       '<div class="ld">TYPOGRAPHY</div>',
       '''.ld{font:800 30px ui-monospace,monospace;color:#e7eaf2;white-space:nowrap}
.ld span{display:inline-block;transition:transform .2s,color .2s;transform-origin:center}''',
       '''const el=document.querySelector('.ld');el.innerHTML=[...el.textContent].map(c=>'<span>'+c+'</span>').join('');const ss=[...el.querySelectorAll('span')];el.addEventListener('mousemove',e=>{ss.forEach(s=>{const r=s.getBoundingClientRect(),d=Math.abs(e.clientX-(r.left+r.width/2)),f=d<60?1+(60-d)/60*1.5:1;s.style.transform='scaleY('+f+') translateY(-'+(f-1)*8+'px)';s.style.color=f>1.3?'#e879f9':'#e7eaf2'})});el.addEventListener('mouseleave',()=>ss.forEach(s=>{s.style.transform='';s.style.color='#e7eaf2'}));''')

    mk("28-typo", "05-neon-flicker", "霓虹故障闪字", "neon-flicker",
       "霓虹灯管随机闪烁几下再稳定，招牌、夜店感。",
       "text-shadow + opacity steps",
       '<div class="nf">NEON</div>',
       '''.nf{font:900 52px ui-monospace,monospace;color:#fff;animation:nf 3s steps(1) infinite}
@keyframes nf{0%,18%,22%,25%,53%,57%,100%{text-shadow:0 0 4px #fff,0 0 12px #e879f9,0 0 28px #c084fc,0 0 50px #7c8cff;opacity:1}20%,24%,55%{text-shadow:none;opacity:.3}}''')

    mk("28-typo", "06-typewriter-rotate", "打字机轮换词", "typewriter-rotate",
       "固定前缀 + 多个词循环打字删除，Hero 标语常用。",
       "JS 逐字增删 + 词条轮换",
       '<div class="trt">我热爱 <span id="trtw"></span><i></i></div>',
       '''.trt{font:700 26px ui-monospace,monospace;color:#e7eaf2}
.trt span{color:#7c8cff}
.trt i{display:inline-block;width:2px;height:24px;background:#7c8cff;vertical-align:middle;animation:trtb .6s step-end infinite}
@keyframes trtb{50%{opacity:0}}''',
       '''const words=['前端动效','交互设计','写代码','看抖音'],el=document.getElementById('trtw');let wi=0,ci=0,del=false;function tick(){const w=words[wi];el.textContent=del?w.slice(0,--ci):w.slice(0,++ci);if(!del&&ci===w.length){del=true;setTimeout(tick,1200);return}if(del&&ci===0){del=false;wi=(wi+1)%words.length}setTimeout(tick,del?60:110)}tick();''')

    # ==================== 29 自然模拟 ====================
    mk("29-nature", "01-smoke", "烟雾升腾", "smoke",
       "半透明烟雾缓缓上升消散，氛围背景、咖啡/香薰。",
       "canvas 模糊圆上升 + 扩散",
       '<canvas class="sk"></canvas>',
       '''.sk{position:absolute;inset:0;width:100%;height:100%;background:#0d1117}''',
       '''const cv=document.querySelector('.sk'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;let ps=[];setInterval(()=>ps.push({x:cv.width/2+(Math.random()-.5)*40,y:cv.height,vx:(Math.random()-.5)*.6,vy:-(.5+Math.random()),r:10+Math.random()*15,a:.5}),120);function loop(){x.clearRect(0,0,cv.width,cv.height);ps.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.r+=.3;p.a-=.004;const g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);g.addColorStop(0,'rgba(200,210,230,'+p.a+')');g.addColorStop(1,'transparent');x.fillStyle=g;x.fillRect(p.x-p.r,p.y-p.r,p.r*2,p.r*2)});ps=ps.filter(p=>p.a>0);requestAnimationFrame(loop)}loop();''')

    mk("29-nature", "02-rain", "雨滴滑落", "rain",
       "斜向雨丝持续落下，天气、情绪化场景背景。",
       "canvas 雨线 + 速度差",
       '<canvas class="rn"></canvas>',
       '''.rn{position:absolute;inset:0;width:100%;height:100%;background:linear-gradient(#0b1220,#1e293b)}''',
       '''const cv=document.querySelector('.rn'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const ds=Array.from({length:80},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,l:10+Math.random()*20,v:4+Math.random()*6}));function loop(){x.clearRect(0,0,cv.width,cv.height);x.strokeStyle='rgba(174,196,230,.35)';x.lineWidth=1;ds.forEach(d=>{x.beginPath();x.moveTo(d.x,d.y);x.lineTo(d.x-d.l*.3,d.y+d.l);x.stroke();d.y+=d.v;d.x-=d.v*.3;if(d.y>cv.height){d.y=-20;d.x=Math.random()*cv.width+40}});requestAnimationFrame(loop)}loop();''')

    mk("29-nature", "03-fire", "篝火燃烧", "fire",
       "底部火焰粒子向上跳动，营火、加载热情氛围。",
       "canvas 火焰粒子 + 色彩渐变",
       '<canvas class="fr"></canvas>',
       '''.fr{position:absolute;inset:0;width:100%;height:100%;background:#0a0806}''',
       '''const cv=document.querySelector('.fr'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;let ps=[];setInterval(()=>ps.push({x:cv.width/2+(Math.random()-.5)*40,y:cv.height,vx:(Math.random()-.5)*1.5,vy:-(2+Math.random()*3),l:1,r:8+Math.random()*10}),40);function loop(){x.fillStyle='rgba(10,8,6,.2)';x.fillRect(0,0,cv.width,cv.height);x.globalCompositeOperation='lighter';ps.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.l-=.012;p.r*=.99;const g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);g.addColorStop(0,'rgba(255,220,80,'+p.l+')');g.addColorStop(.5,'rgba(255,100,20,'+(p.l*.7)+')');g.addColorStop(1,'transparent');x.fillStyle=g;x.fillRect(p.x-p.r,p.y-p.r,p.r*2,p.r*2)});x.globalCompositeOperation='source-over';ps=ps.filter(p=>p.l>0);requestAnimationFrame(loop)}loop();''')

    mk("29-nature", "04-bubbles-float", "肥皂泡漂浮", "soap-bubbles",
       "彩虹色肥皂泡缓缓上浮，通透梦幻感。",
       "渐变球 + 上浮摆动",
       '<div class="sbb">' + ''.join('<i style="--x:' + str(i*16) + '%;--d:' + str(i*.5) + 's"></i>' for i in range(6)) + '</div>',
       '''.sbb{position:relative;width:100%;height:100%;background:linear-gradient(#0a1a2a,#123);overflow:hidden}
.sbb i{position:absolute;bottom:-50px;left:var(--x);width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 30% 30%,rgba(255,255,255,.8),rgba(124,140,255,.2) 40%,rgba(232,121,249,.3) 60%,rgba(34,211,238,.2));border:1px solid rgba(255,255,255,.4);animation:sbb 5s var(--d) ease-in infinite}
@keyframes sbb{0%{transform:translate(0,0) scale(.6);opacity:0}30%{opacity:1}100%{transform:translate(24px,-230px) scale(1.1);opacity:0}}''')

    mk("29-nature", "05-aurora-borealis", "极光流动", "aurora-borealis",
       "天空中极光带缓缓舞动，自然系沉浸背景。",
       "多层模糊渐变 + skew 波动",
       '<div class="ab"><i></i><i></i><i></i></div>',
       '''.ab{position:relative;width:100%;height:100%;background:linear-gradient(#050a1a,#0a1830);overflow:hidden}
.ab i{position:absolute;left:-20%;right:-20%;height:60px;top:20%;filter:blur(18px);border-radius:50%;animation:ab 6s ease-in-out infinite alternate}
.ab i:nth-child(1){background:linear-gradient(90deg,transparent,#34d399,transparent);animation-delay:0s}
.ab i:nth-child(2){background:linear-gradient(90deg,transparent,#22d3ee,transparent);top:32%;animation-delay:-2s}
.ab i:nth-child(3){background:linear-gradient(90deg,transparent,#e879f9,transparent);top:44%;animation-delay:-4s}
@keyframes ab{0%{transform:translateX(-15%) skewX(-20deg) scaleY(1)}100%{transform:translateX(15%) skewX(20deg) scaleY(1.6)}}''')

    mk("29-nature", "06-leaves", "落叶纷飞", "falling-leaves",
       "秋叶旋转飘落，季节主题、诗意氛围。",
       "CSS rotate + translate 组合",
       '<div class="lv">' + ''.join('<i style="--x:' + str(i*14) + '%;--d:' + str(i*.7) + 's;--c:hsl(' + str(20+i*6) + ' 80% 55%)"></i>' for i in range(7)) + '</div>',
       '''.lv{position:relative;width:100%;height:100%;background:linear-gradient(#1a1410,#2d1f14);overflow:hidden}
.lv i{position:absolute;top:-20px;left:var(--x);width:14px;height:10px;border-radius:14px 0 14px 0;background:var(--c);animation:lv 5s var(--d) linear infinite}
@keyframes lv{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(50px,220px) rotate(720deg)}}''')

    # ==================== 30 UX 微交互 ====================
    mk("30-ux", "01-skeleton", "骨架屏微光", "skeleton-shimmer",
       "内容加载前的骨架屏扫光，等待也优雅。",
       "linear-gradient 扫过",
       '<div class="skl"><div class="line l1"></div><div class="line l2"></div><div class="line l3"></div><div class="avatar"></div></div>',
       '''.skl{width:230px;display:flex;flex-direction:column;gap:10px}
.skl .line,.skl .avatar{background:linear-gradient(90deg,#26304a 25%,#384052 50%,#26304a 75%);background-size:200% 100%;animation:skl 1.5s linear infinite;border-radius:6px}
.skl .l1{height:16px;width:80%}.skl .l2{height:12px;width:100%}.skl .l3{height:12px;width:60%}
.skl .avatar{width:48px;height:48px;border-radius:50%;position:absolute;right:16px}
@keyframes skl{to{background-position:-200% 0}}''')

    mk("30-ux", "02-step-progress", "步骤进度", "step-progress",
       "多步骤表单的进度指示，当前步骤高亮放大。",
       "依次点亮 + 连接线填充",
       '<div class="stp"><i class="done">✓</i><i class="cur">2</i><i>3</i><i>4</i></div>',
       '''.stp{display:flex;align-items:center;gap:0}
.stp i{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-weight:800;background:#26304a;color:#64748b;position:relative}
.stp i+i::before{content:"";position:absolute;left:-18px;width:18px;height:2px;background:#334155}
.stp .done{background:#34d399;color:#fff}
.stp .cur{background:#7c8cff;color:#fff;transform:scale(1.2);box-shadow:0 0 0 5px rgba(124,140,255,.25),0 0 20px rgba(124,140,255,.5)}''')

    mk("30-ux", "03-rating-stars", "星级评分", "rating-stars",
       "鼠标悬停星星依次点亮，评分组件即时反馈。",
       "JS hover 高亮 + 点击锁定",
       '<div class="rt">★★★★★</div>',
       '''.rt{font-size:44px;color:#334155;cursor:pointer;letter-spacing:6px}
.rt span{transition:color .2s,transform .2s;display:inline-block}
.rt span.on{color:#fbbf24;text-shadow:0 0 12px rgba(251,191,36,.6)}
.rt span.hov{transform:scale(1.2)}''',
       '''const el=document.querySelector('.rt');el.innerHTML=[...el.textContent].map(c=>'<span>'+c+'</span>').join('');const ss=[...el.querySelectorAll('span')];let rating=2;function paint(n){ss.forEach((s,i)=>s.classList.toggle('on',i<n))}ss.forEach((s,i)=>{s.addEventListener('mouseenter',()=>{ss.forEach(x=>x.classList.remove('hov'));s.classList.add('hov');paint(i+1)});s.addEventListener('click',()=>rating=i+1)});el.addEventListener('mouseleave',()=>{ss.forEach(x=>x.classList.remove('hov'));paint(rating)});paint(rating);''')

    mk("30-ux", "04-toast-stack", "通知堆叠", "toast-stack",
       "多条通知依次弹入堆叠，消息中心的动态列表。",
       "JS 定时生成 + 滑入动画",
       '<div class="tst"><div class="tst-box"></div></div>',
       '''.tst{width:100%;height:100%;display:grid;place-items:start center;padding-top:12px;background:#0b1020}
.tst-box{display:flex;flex-direction:column;gap:8px;width:240px}
.tst-item{padding:12px 16px;border-radius:12px;background:#1e293b;border:1px solid #334155;color:#e2e8f0;font-size:13px;display:flex;gap:8px;animation:tin .4s cubic-bezier(.2,1.2,.4,1)}
.tst-item b{color:#7c8cff}
@keyframes tin{from{transform:translateY(-20px) scale(.9);opacity:0}to{transform:none;opacity:1}}''',
       '''const box=document.querySelector('.tst-box'),msgs=['新消息：欢迎光临','订单已发货','有人点赞了你','任务已完成'];let i=0;setInterval(()=>{const d=document.createElement('div');d.className='tst-item';d.innerHTML='<b>✦</b>'+msgs[i++%msgs.length];box.appendChild(d);if(box.children.length>4)box.firstChild.remove()},1400);''')

    mk("30-ux", "05-copy-feedback", "复制成功反馈", "copy-feedback",
       "点击复制后按钮变勾并短暂缩放，明确的成功反馈。",
       "JS 状态切换 + CSS 过渡",
       '<button class="cp"><span>复制代码</span><b>✓ 已复制</b></button>',
       '''.cp{position:relative;padding:14px 28px;border:1px solid #3a4a6b;border-radius:10px;background:#232b45;color:#dfe3ff;font-weight:600;cursor:pointer;min-width:150px}
.cp span,.cp b{position:absolute;inset:0;display:grid;place-items:center;transition:opacity .25s,transform .25s}
.cp b{color:#34d399;opacity:0;transform:scale(.6)}
.cp.ok span{opacity:0;transform:scale(1.3)}
.cp.ok b{opacity:1;transform:scale(1)}''',
       '''document.querySelector('.cp').addEventListener('click',function(){this.classList.add('ok');setTimeout(()=>this.classList.remove('ok'),1600)});''')

    mk("30-ux", "06-loading-dots-text", "省略号节奏", "ellipsis-rhythm",
       "三个点依次跳动，最轻量的「进行中」提示。",
       "scale + delay 错峰",
       '<div class="edt"><span></span><span></span><span></span></div>',
       '''.edt{display:flex;gap:8px}
.edt span{width:14px;height:14px;border-radius:50%;background:#7c8cff;animation:edt 1.2s ease-in-out infinite}
.edt span:nth-child(2){animation-delay:.15s}.edt span:nth-child(3){animation-delay:.3s}
@keyframes edt{0%,60%,100%{transform:scale(.6);opacity:.4}30%{transform:scale(1.3);opacity:1}}''')

    mk("30-ux", "07-focus-ring", "聚焦光圈", "focus-ring",
       "输入框聚焦时扩散柔光圈，无障碍友好的焦点反馈。",
       "box-shadow 扩散",
       '<input class="fr2" placeholder="点击聚焦…">',
       '''.fr2{width:240px;padding:14px 18px;border-radius:12px;border:1px solid #3a4a6b;background:#1a2030;color:#e7eaf2;font-size:14px;outline:none;transition:border .25s,box-shadow .35s}
.fr2::placeholder{color:#64748b}
.fr2:focus{border-color:#7c8cff;box-shadow:0 0 0 4px rgba(124,140,255,.2),0 0 24px rgba(124,140,255,.35)}''')


