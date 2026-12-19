# -*- coding: utf-8 -*-
"""炫酷扩展动画数据。每个条目调用 mk(cat,key,name,en,desc,params,body,css,js)。"""


def get_items(mk):
    # ==================== 08 文字特效 ====================
    mk("08-text", "01-gradient", "渐变流光文字", "gradient-text",
       "标题、Banner 上滚动的彩色光泽文字，抖音开场字常用。",
       "background-size:300%; 4s linear infinite",
       '<div class="gt">流光溢彩 TEXT</div>',
       '''.gt{font-size:40px;font-weight:800;letter-spacing:2px;background:linear-gradient(90deg,#7c8cff,#e879f9,#22d3ee,#34d399,#7c8cff);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:gt 4s linear infinite}
@keyframes gt{to{background-position:-300% 0}}''')

    mk("08-text", "02-glitch", "故障闪烁文字", "glitch-text",
       "RGB 错位的赛博故障字，适合科技感、电竞风标题。",
       "伪元素双层错位 + clip-path 分段",
       '<div class="gl" data-t="GLITCH">GLITCH</div>',
       '''.gl{position:relative;font:800 44px/1 ui-monospace,monospace;color:#e7eaf2;letter-spacing:6px}
.gl::before,.gl::after{content:attr(data-t);position:absolute;inset:0;pointer-events:none}
.gl::before{color:#ff2e63;clip-path:inset(0 0 55% 0);animation:gl1 1.8s infinite steps(2)}
.gl::after{color:#22d3ee;clip-path:inset(55% 0 0 0);animation:gl2 2.1s infinite steps(2)}
@keyframes gl1{0%,100%{transform:translate(0)}25%{transform:translate(-4px,1px)}50%{transform:translate(4px,-1px)}75%{transform:translate(-2px,2px)}}
@keyframes gl2{0%,100%{transform:translate(0)}30%{transform:translate(4px,-1px)}60%{transform:translate(-4px,1px)}90%{transform:translate(2px,-2px)}}''')

    mk("08-text", "03-wave", "波浪文字", "wave-text",
       "每个字错峰上下跳动，活泼的标题或空状态提示。",
       "delay = 序号 × 0.09s; 0.9s ease-in-out",
       '<div class="wt"><span style="--i:0">跟</span><span style="--i:1">着</span><span style="--i:2">节</span><span style="--i:3">奏</span><span style="--i:4">摇</span><span style="--i:5">摆</span></div>',
       '''.wt{display:flex;gap:5px;font-size:40px;font-weight:800;color:#7c8cff}
.wt span{display:inline-block;animation:wt .9s ease-in-out infinite;animation-delay:calc(var(--i)*.09s)}
@keyframes wt{0%,100%{transform:translateY(0)}50%{transform:translateY(-16px)}}''')

    mk("08-text", "04-typewriter", "打字机效果", "typewriter",
       "文字逐字打出 + 光标闪烁，终端、引导语、Slogan 常见。",
       "steps(22); 4s infinite",
       '<div class="tw">你好，世界 Hello Motion!</div>',
       '''.tw{width:0;max-width:24ch;white-space:nowrap;overflow:hidden;border-right:2px solid #34d399;font:600 24px/1.4 ui-monospace,monospace;color:#34d399;animation:tw 4s steps(22) infinite,bl .7s step-end infinite}
@keyframes tw{0%{width:0}70%,100%{width:24ch}}
@keyframes bl{50%{border-color:transparent}}''')

    mk("08-text", "05-neon", "霓虹发光字", "neon-text",
       "霓虹灯管忽明忽暗的辉光，夜店风、酒吧招牌感。",
       "text-shadow 多层; 1.6s alternate",
       '<div class="ne">NEON</div>',
       '''.ne{font:800 50px/1 ui-monospace,monospace;color:#fff;animation:ne 1.6s ease-in-out infinite alternate}
@keyframes ne{0%{text-shadow:0 0 2px #fff,0 0 6px #e879f9}100%{text-shadow:0 0 4px #fff,0 0 14px #e879f9,0 0 30px #c084fc,0 0 60px #7c8cff}}''')

    mk("08-text", "06-scan", "扫描显字", "scan-text",
       "一道光把文字从左到右「刷」出来，科技感揭幕。",
       "伪元素 width 0→100%",
       '<div class="sc">SCAN ME</div>',
       '''.sc{position:relative;font:800 40px/1 ui-monospace,monospace;color:#2a3350;letter-spacing:3px;overflow:hidden}
.sc::after{content:"SCAN ME";position:absolute;left:0;top:0;color:#22d3ee;width:0;white-space:nowrap;overflow:hidden;letter-spacing:3px;animation:sc 2.4s ease-in-out infinite}
@keyframes sc{0%{width:0}50%{width:100%}100%{width:0}}''')

    mk("08-text", "07-letter-bounce", "逐字弹跳", "letter-bounce",
       "字逐个高高弹起再落回，品牌名、欢迎语常用。",
       "cubic-bezier(.3,1.4,.5,1); delay = 序号 × .08s",
       '<div class="lb"><span style="--i:0">B</span><span style="--i:1">O</span><span style="--i:2">U</span><span style="--i:3">N</span><span style="--i:4">C</span><span style="--i:5">E</span></div>',
       '''.lb{display:flex;gap:4px;font:800 40px/1 ui-monospace,monospace;color:#e879f9}
.lb span{display:inline-block;animation:lb .7s cubic-bezier(.3,1.4,.5,1) infinite;animation-delay:calc(var(--i)*.08s)}
@keyframes lb{0%,100%{transform:translateY(0)}40%{transform:translateY(-18px)}60%{transform:translateY(0)}70%{transform:translateY(-6px)}}''')

    mk("08-text", "08-blur-focus", "模糊聚焦", "blur-focus",
       "从模糊虚化到清晰聚焦，强调「看清真相」的揭晓感。",
       "filter blur 8px→0; letter-spacing 收拢",
       '<div class="bf">聚焦瞬间</div>',
       '''.bf{font-size:46px;font-weight:800;color:#e7eaf2;animation:bf 3s ease-in-out infinite}
@keyframes bf{0%,100%{filter:blur(8px);opacity:.35;letter-spacing:8px}45%,60%{filter:blur(0);opacity:1;letter-spacing:2px}}''')

    mk("08-text", "09-metallic", "金属质感字", "metallic-text",
       "银色高光扫过金属字，高端品牌、奢侈品海报质感。",
       "background-position 105° 渐变扫动",
       '<div class="mt">METAL</div>',
       '''.mt{font:900 48px/1 ui-monospace,monospace;background:linear-gradient(105deg,#6b7280 20%,#f8fafc 40%,#94a3b8 55%,#f8fafc 70%,#6b7280 90%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:mt 3s linear infinite}
@keyframes mt{to{background-position:-250% 0}}''')

    mk("08-text", "10-stroke", "描边揭示字", "stroke-reveal",
       "空心描边被实色逐字填满，logo 揭幕、章节标题。",
       "-webkit-text-stroke + clip-path 扫过",
       '<div class="st">DESIGN</div>',
       '''.st{position:relative;font:900 48px/1 ui-monospace,monospace;color:transparent;-webkit-text-stroke:1.5px #7c8cff;letter-spacing:4px}
.st::after{content:"DESIGN";position:absolute;inset:0;color:#7c8cff;-webkit-text-stroke:0;letter-spacing:4px;clip-path:inset(0 100% 0 0);animation:st 2.6s ease-in-out infinite}
@keyframes st{0%{clip-path:inset(0 100% 0 0)}55%,75%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 0 0 100%)}}''')

    # ==================== 09 悬停交互 ====================
    mk("09-hover", "01-magnetic", "磁吸按钮", "magnetic-button",
       "鼠标靠近时按钮被「吸」向指针，现代官网 CTA 常见。",
       "mousemove translate × 0.4; 回弹 0.25s",
       '<button class="mg">靠过来</button>',
       '''.mg{padding:16px 34px;border:1px solid var(--accent);border-radius:999px;background:#232b45;color:#dfe3ff;font-size:16px;font-weight:600;cursor:pointer;transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s}
.mg:hover{box-shadow:0 0 28px rgba(124,140,255,.5)}''',
       '''const b=document.querySelector('.mg');b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();const x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2;b.style.transform='translate('+x*.4+'px,'+y*.4+'px)'});b.addEventListener('mouseleave',()=>b.style.transform='');''')

    mk("09-hover", "02-ripple", "涟漪点击", "ripple-click",
       "点击处扩散一圈水波，Material 按钮的标准反馈。",
       "点击位置生成 span; scale 0→1",
       '<button class="rp">点我试试</button>',
       '''.rp{position:relative;padding:16px 34px;border:0;border-radius:12px;background:var(--accent);color:#0e1015;font-size:16px;font-weight:700;cursor:pointer;overflow:hidden}
.rp span{position:absolute;border-radius:50%;background:rgba(255,255,255,.55);transform:translate(-50%,-50%) scale(0);animation:rp .6s ease-out forwards;pointer-events:none}
@keyframes rp{to{transform:translate(-50%,-50%) scale(1);opacity:0}}''',
       '''document.querySelector('.rp').addEventListener('click',function(e){const r=this.getBoundingClientRect();const s=document.createElement('span');const d=Math.max(r.width,r.height)*2;s.style.width=s.style.height=d+'px';s.style.left=(e.clientX-r.left)+'px';s.style.top=(e.clientY-r.top)+'px';this.appendChild(s);setTimeout(()=>s.remove(),600)});''')

    mk("09-hover", "03-tilt-card", "3D 倾斜卡片", "tilt-card",
       "卡片随鼠标视角倾斜，作品集、商品卡的高级质感。",
       "rotateX/Y ±18deg; perspective 900px",
       '<div class="tw3"><div class="tc"><b>3D 倾斜</b><small>移动鼠标试试</small></div></div>',
       '''.tw3{perspective:900px}
.tc{width:190px;height:120px;border-radius:16px;background:linear-gradient(135deg,#313b66,#1b2030);border:1px solid #46557d;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;transform-style:preserve-3d;transition:transform .12s ease-out,box-shadow .2s;box-shadow:0 10px 30px rgba(0,0,0,.4);cursor:pointer}
.tc b{font-size:19px;color:#c7d0ff}.tc small{font-size:11px;color:#8fa0ff}
.tc:hover{box-shadow:0 24px 44px rgba(0,0,0,.6)}''',
       '''const c=document.querySelector('.tc');c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect();const x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform='rotateX('+(-y*18)+'deg) rotateY('+(x*18)+'deg)'});c.addEventListener('mouseleave',()=>c.style.transform='');''')

    mk("09-hover", "04-spotlight", "聚光灯卡片", "spotlight-card",
       "光斑与描边跟着鼠标走，暗色卡片瞬间有层次。",
       "radial-gradient at var(--x) var(--y)",
       '<div class="sp2"><b>聚光灯卡片</b><small>光跟着鼠标走</small></div>',
       '''.sp2{position:relative;width:210px;height:125px;border-radius:14px;background:#1a2030;border:1px solid #2b3450;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;overflow:hidden;--x:50%;--y:50%}
.sp2::before{content:"";position:absolute;inset:0;background:radial-gradient(220px circle at var(--x) var(--y),rgba(124,140,255,.35),transparent 65%);pointer-events:none}
.sp2::after{content:"";position:absolute;inset:0;border-radius:14px;padding:1px;background:radial-gradient(220px circle at var(--x) var(--y),#7c8cff,transparent 65%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.sp2 b,.sp2 small{position:relative;z-index:1}.sp2 b{font-size:18px;color:#c7d0ff}.sp2 small{font-size:11px;color:#8fa0ff}''',
       '''const c=document.querySelector('.sp2');c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',(e.clientX-r.left)+'px');c.style.setProperty('--y',(e.clientY-r.top)+'px')});''')

    mk("09-hover", "05-border-flow", "流光边框", "border-flow",
       "彩色渐变沿边框持续旋转，卡片/按钮瞬间高级。",
       "conic-gradient rotate 3s; mask 挖空",
       '<div class="bfd">流光边框</div>',
       '''.bfd{position:relative;padding:22px 40px;border-radius:14px;font-size:18px;font-weight:700;color:#dfe3ff;background:#1a1e2e;isolation:isolate}
.bfd::before{content:"";position:absolute;inset:-2px;border-radius:16px;background:conic-gradient(from 0deg,#7c8cff,#e879f9,#22d3ee,#7c8cff);animation:bfd 3s linear infinite;z-index:-2}
.bfd::after{content:"";position:absolute;inset:0;border-radius:14px;background:#1a1e2e;z-index:-1}
@keyframes bfd{to{transform:rotate(360deg)}}''')

    mk("09-hover", "06-slide-icon", "箭头滑动按钮", "slide-icon-button",
       "悬停时箭头滑出，明确「前往」的方向感。",
       "span translateX 8px; .25s",
       '<button class="si">了解更多 <span>→</span></button>',
       '''.si{padding:14px 26px;border:1px solid #3a4a6b;border-radius:999px;background:#232b45;color:#dfe3ff;font-size:15px;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:10px;transition:.25s}
.si span{display:inline-block;transition:transform .25s;color:var(--accent);font-size:18px}
.si:hover{border-color:var(--accent)}
.si:hover span{transform:translateX(8px)}''')

    mk("09-hover", "07-glow-button", "呼吸发光按钮", "glow-button",
       "按钮外发光规律呼吸，引导用户点击的主 CTA。",
       "box-shadow 8px↔26px; 2s",
       '<button class="gb">发光按钮</button>',
       '''.gb{padding:16px 34px;border:1px solid var(--accent);border-radius:12px;background:#26304a;color:#dfe3ff;font-size:16px;font-weight:600;cursor:pointer;animation:gbglow 2s ease-in-out infinite;transition:.2s}
.gb:hover{background:var(--accent);color:#0e1015}
@keyframes gbglow{0%,100%{box-shadow:0 0 8px rgba(124,140,255,.35)}50%{box-shadow:0 0 26px rgba(124,140,255,.8),0 0 50px rgba(124,140,255,.4)}}''')

    mk("09-hover", "08-zoom-image", "图片悬停放大", "zoom-image",
       "悬停时图片缓慢放大，图库、商品缩略图标配。",
       "transform scale 1.45; .5s ease",
       '<div class="zi"><div class="zii"></div></div>',
       '''.zi{width:220px;height:130px;border-radius:14px;overflow:hidden;cursor:zoom-in;border:1px solid #2b3450}
.zii{width:100%;height:100%;background:radial-gradient(circle at 30% 30%,#e879f9,transparent 45%),radial-gradient(circle at 70% 60%,#22d3ee,transparent 45%),linear-gradient(135deg,#2a1b4a,#0f2a3a);transition:transform .5s ease}
.zi:hover .zii{transform:scale(1.45) rotate(3deg)}''')

    mk("09-hover", "09-underline", "下划线滑动", "underline-slide",
       "悬停时下划线从左滑入，导航链接的克制反馈。",
       "scaleX 0→1; transform-origin 切换",
       '<span class="us">悬停看下划线</span>',
       '''.us{position:relative;font-size:22px;font-weight:700;color:#e7eaf2;cursor:pointer;padding-bottom:5px}
.us::after{content:"";position:absolute;left:0;bottom:0;width:100%;height:3px;border-radius:2px;background:linear-gradient(90deg,#7c8cff,#e879f9);transform:scaleX(0);transform-origin:right;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
.us:hover::after{transform:scaleX(1);transform-origin:left}''')

    mk("09-hover", "10-liquid", "液态按钮", "liquid-button",
       "按钮边缘像液体一样持续变形蠕动，活泼吸睛。",
       "border-radius 8值动画; 4s ease-in-out",
       '<button class="lq">液态按钮</button>',
       '''.lq{position:relative;padding:16px 36px;border:0;border-radius:20px 24px 18px 22px / 22px 18px 24px 20px;background:linear-gradient(135deg,#7c8cff,#c084fc);color:#fff;font-size:16px;font-weight:700;cursor:pointer;animation:lq 4s ease-in-out infinite;transition:box-shadow .3s}
.lq:hover{box-shadow:0 0 30px rgba(124,140,255,.6)}
@keyframes lq{0%,100%{border-radius:20px 24px 18px 22px / 22px 18px 24px 20px}33%{border-radius:26px 18px 24px 16px / 18px 24px 18px 26px}66%{border-radius:16px 28px 20px 24px / 26px 16px 28px 18px}}''')

    # ==================== 12 故障艺术 ====================
    mk("12-glitch", "01-chromatic", "色差分离故障", "chromatic-glitch",
       "红青双色错位抖动，赛博朋克、故障海报的标志性效果。",
       "mix-blend-mode:screen; steps(2)",
       '<div class="ch" data-t="SIGNAL">SIGNAL</div>',
       '''.ch{position:relative;font:800 46px/1 ui-monospace,monospace;color:#e7eaf2;letter-spacing:4px;animation:chj .25s steps(2) infinite}
.ch::before,.ch::after{content:attr(data-t);position:absolute;inset:0}
.ch::before{color:#ff004d;mix-blend-mode:screen;animation:ch1 2s steps(2) infinite}
.ch::after{color:#00e5ff;mix-blend-mode:screen;animation:ch2 2.3s steps(2) infinite}
@keyframes ch1{0%,100%{transform:translate(-3px,0)}50%{transform:translate(3px,1px)}}
@keyframes ch2{0%,100%{transform:translate(3px,0)}50%{transform:translate(-3px,-1px)}}
@keyframes chj{50%{transform:translate(1px,-1px)}}''')

    mk("12-glitch", "02-flash", "故障闪烁警报", "glitch-flash",
       "文字偶发抖动闪烁，错误提示、系统警报的紧张感。",
       "steps(1); 2.5s 间歇触发",
       '<div class="gf">SYSTEM ERROR</div>',
       '''.gf{font:800 36px/1 ui-monospace,monospace;color:#e7eaf2;padding:14px 20px;background:#161a26;border-left:3px solid #ff2e63;animation:gff 2.5s steps(1) infinite}
@keyframes gff{0%,92%,100%{opacity:1;transform:translate(0)}93%{opacity:.3;transform:translate(-4px,2px)}94%{opacity:1;transform:translate(4px,-2px)}96%{opacity:.5;transform:translate(-2px,0)}98%{opacity:1;transform:translate(0)}}''')

    mk("12-glitch", "03-crt", "CRT 扫描线", "crt-scanline",
       "老式显像管扫描线 + 轻微闪烁，复古游戏机质感。",
       "repeating-linear-gradient; 8s 滚动",
       '<div class="crt"><div class="crtc">RETRO CRT</div></div>',
       '''.crt{position:relative;width:250px;height:120px;background:#0b1a12;border-radius:10px;display:grid;place-items:center;overflow:hidden}
.crtc{font:800 28px/1 ui-monospace,monospace;color:#4ade80;text-shadow:0 0 8px #22c55e;animation:flick 3s infinite}
.crt::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.25) 0px,rgba(0,0,0,.25) 1px,transparent 1px,transparent 4px);pointer-events:none;animation:scanmove 8s linear infinite}
.crt::before{content:"";position:absolute;left:0;right:0;height:30px;background:linear-gradient(rgba(74,222,128,0),rgba(74,222,128,.12),rgba(74,222,128,0));animation:bar 2.5s linear infinite;z-index:1}
@keyframes scanmove{to{background-position:0 40px}}
@keyframes bar{0%{top:-30px}100%{top:120px}}
@keyframes flick{0%,95%,100%{opacity:1}96%{opacity:.6}97%{opacity:1}98%{opacity:.8}}''')

    mk("12-glitch", "04-noise", "信号干扰条", "signal-noise",
       "横向噪波条扫过屏幕，信号丢失、加载失败的氛围。",
       "3 条 span 不同延时横扫",
       '<div class="sn"><span></span><span></span><span></span><div>LOST SIGNAL</div></div>',
       '''.sn{position:relative;width:240px;height:120px;background:#141822;border:1px solid #2b3450;border-radius:10px;display:grid;place-items:center;overflow:hidden}
.sn div{font:700 22px ui-monospace,monospace;color:#94a3b8;letter-spacing:2px}
.sn span{position:absolute;left:0;width:100%;height:6px;background:rgba(255,255,255,.12);animation:snm 2s linear infinite}
.sn span:nth-child(1){top:20%;animation-delay:0s}.sn span:nth-child(2){top:50%;animation-delay:.6s;height:3px}.sn span:nth-child(3){top:75%;animation-delay:1.2s;height:9px}
@keyframes snm{0%{transform:translateX(-100%)}100%{transform:translateX(100%)}}''')

    mk("12-glitch", "05-tear", "数据撕裂", "data-tear",
       "文字被横向撕开错位，强烈的数据故障视觉。",
       "clip-path 分段 + steps(1)",
       '<div class="dt" data-t="DATA">DATA</div>',
       '''.dt{position:relative;font:900 50px/1 ui-monospace,monospace;color:#e7eaf2}
.dt::before,.dt::after{content:attr(data-t);position:absolute;inset:0}
.dt::before{color:#e879f9;animation:dt1 3s steps(1) infinite}
.dt::after{color:#22d3ee;animation:dt2 2.4s steps(1) infinite}
@keyframes dt1{0%,88%,100%{clip-path:inset(100% 0 0 0);transform:none}90%{clip-path:inset(20% 0 60% 0);transform:translateX(8px)}92%{clip-path:inset(60% 0 20% 0);transform:translateX(-8px)}94%{clip-path:inset(100% 0 0 0)}}
@keyframes dt2{0%,85%,100%{clip-path:inset(100% 0 0 0);transform:none}87%{clip-path:inset(40% 0 40% 0);transform:translateX(-10px)}90%{clip-path:inset(100% 0 0 0)}}''')

    mk("12-glitch", "06-pixel", "像素抖动", "pixel-jitter",
       "阶梯式缩放的像素感文字，复古像素游戏风。",
       "steps(6); contrast + drop-shadow",
       '<div class="px">PIXEL</div>',
       '''.px{font:900 48px/1 ui-monospace,monospace;color:#f472b6;image-rendering:pixelated;animation:px 2.4s steps(6) infinite}
@keyframes px{0%,100%{transform:scale(1);filter:contrast(1)}50%{transform:scale(.85);filter:contrast(2) drop-shadow(4px 4px 0 #7c8cff)}}''')

    # ==================== 10 粒子特效 ====================
    mk("10-particle", "01-starfield", "星空漫游", "starfield",
       "深邃星空缓慢漂移，官网首屏、加载背景常用。",
       "radial-gradient 星点 + translateY 循环",
       '<div class="sky"><div class="stars"></div><div class="stars s2"></div></div>',
       '''.sky{position:relative;width:100%;height:100%;background:#070b18;overflow:hidden}
.stars{position:absolute;inset:-50%;background-image:radial-gradient(1px 1px at 20px 30px,#fff,transparent),radial-gradient(1px 1px at 90px 120px,#9db4ff,transparent),radial-gradient(2px 2px at 160px 60px,#fff,transparent),radial-gradient(1px 1px at 220px 180px,#e879f9,transparent);background-size:260px 220px;animation:star 9s linear infinite}
.s2{background-size:180px 160px;opacity:.5;animation-duration:14s;animation-direction:reverse}
@keyframes star{to{transform:translateY(220px)}}''')

    mk("10-particle", "02-bubbles", "上升气泡", "floating-bubbles",
       "气泡从底部轻盈上浮，清新感、饮料/清洁产品常见。",
       "多 span 上浮 + 左右摆动",
       '<div class="bub"><i style="--x:20%;--d:0s;--s:14px"></i><i style="--x:40%;--d:1.2s;--s:22px"></i><i style="--x:62%;--d:.5s;--s:10px"></i><i style="--x:78%;--d:2s;--s:18px"></i><i style="--x:50%;--d:2.8s;--s:12px"></i></div>',
       '''.bub{position:relative;width:100%;height:100%;background:linear-gradient(#0a1a2a,#0d2840);overflow:hidden}
.bub i{position:absolute;bottom:-30px;left:var(--x);width:var(--s);height:var(--s);border:1px solid rgba(125,211,252,.7);border-radius:50%;background:rgba(125,211,252,.15);animation:bub 4s var(--d) linear infinite}
@keyframes bub{0%{transform:translate(0,0);opacity:0}15%{opacity:1}100%{transform:translate(18px,-220px);opacity:0}}''')

    mk("10-particle", "03-snowfall", "雪花飘落", "snowfall",
       "雪花旋转飘落，冬季主题、节日氛围页必备。",
       "translateY + rotate; 不同时长错落",
       '<div class="snow"><i style="--x:15%;--d:0s"></i><i style="--x:35%;--d:1s"></i><i style="--x:55%;--d:2s"></i><i style="--x:75%;--d:.5s"></i><i style="--x:90%;--d:1.5s"></i><i style="--x:25%;--d:2.5s"></i></div>',
       '''.snow{position:relative;width:100%;height:100%;background:linear-gradient(#0b1220,#1a2740);overflow:hidden}
.snow i{position:absolute;top:-20px;left:var(--x);width:8px;height:8px;border-radius:50%;background:#fff;box-shadow:0 0 6px #fff;opacity:.85;animation:snow 5s var(--d) linear infinite}
@keyframes snow{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(30px,230px) rotate(360deg)}}''')

    mk("10-particle", "04-fireflies", "萤火虫", "fireflies",
       "点点微光随机漂浮明灭，梦幻、自然系页面氛围。",
       "多光点漂移 + opacity 呼吸",
       '<div class="ff"><i style="--x:20%;--y:30%;--d:0s"></i><i style="--x:60%;--y:60%;--d:1s"></i><i style="--x:80%;--y:20%;--d:2s"></i><i style="--x:35%;--y:75%;--d:1.5s"></i><i style="--x:70%;--y:45%;--d:.7s"></i></div>',
       '''.ff{position:relative;width:100%;height:100%;background:radial-gradient(circle at 50% 40%,#132318,#070d0a);overflow:hidden}
.ff i{position:absolute;left:var(--x);top:var(--y);width:5px;height:5px;border-radius:50%;background:#bef264;box-shadow:0 0 10px 3px rgba(190,242,100,.7);animation:ff 3s var(--d) ease-in-out infinite alternate}
@keyframes ff{0%{transform:translate(0,0);opacity:.25}100%{transform:translate(22px,-18px);opacity:1}}''')

    mk("10-particle", "05-petals", "花瓣飘落", "petals",
       "花瓣边旋转边飘落，樱花、浪漫主题的经典氛围。",
       "translateY + rotateY 摆动",
       '<div class="pt"><i style="--x:10%;--d:0s"></i><i style="--x:30%;--d:1.4s"></i><i style="--x:50%;--d:.7s"></i><i style="--x:70%;--d:2.1s"></i><i style="--x:88%;--d:1s"></i></div>',
       '''.pt{position:relative;width:100%;height:100%;background:linear-gradient(#2a1526,#3d1f33);overflow:hidden}
.pt i{position:absolute;top:-16px;left:var(--x);width:12px;height:12px;background:#f9a8d4;border-radius:12px 0 12px 0;opacity:.9;animation:pt 5s var(--d) linear infinite}
@keyframes pt{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(40px,220px) rotate(540deg)}}''')

    mk("10-particle", "06-sparkles", "星光闪烁", "sparkles",
       "多点星光此起彼伏地闪，空状态、装饰点缀。",
       "opacity 呼吸 + scale",
       '<div class="spk"><i style="--x:25%;--y:40%;--d:0s"></i><i style="--x:50%;--y:65%;--d:.6s"></i><i style="--x:72%;--y:30%;--d:1.2s"></i><i style="--x:85%;--y:70%;--d:.3s"></i></div>',
       '''.spk{position:relative;width:100%;height:100%;background:#0d1020;overflow:hidden}
.spk i{position:absolute;left:var(--x);top:var(--y);width:14px;height:14px;background:#fff;clip-path:polygon(50% 0,60% 40%,100% 50%,60% 60%,50% 100%,40% 60%,0 50%,40% 40%);animation:spk 2s var(--d) ease-in-out infinite}
@keyframes spk{0%,100%{transform:scale(.3) rotate(0);opacity:.2}50%{transform:scale(1.2) rotate(90deg);opacity:1}}''')

    mk("10-particle", "07-burst", "粒子爆炸", "particle-burst",
       "点击处粒子四散炸开，点赞、庆祝、成功的爽感反馈。",
       "12 粒子放射 translate; 循环演示",
       '<div class="bst"><div class="core">BOOM</div>' + ''.join('<i style="--a:' + str(i*30) + 'deg"></i>' for i in range(12)) + '</div>',
       '''.bst{position:relative;width:100%;height:100%;display:grid;place-items:center}
.core{font:800 22px ui-monospace,monospace;color:#fde047;z-index:1}
.bst i{position:absolute;left:50%;top:50%;width:8px;height:8px;margin:-4px;border-radius:50%;background:hsl(calc(var(--a) + 200) 90% 65%);transform:rotate(var(--a)) translateX(0);animation:bst 2.4s ease-out infinite}
@keyframes bst{0%{transform:rotate(var(--a)) translateX(10px) scale(1);opacity:1}70%,100%{transform:rotate(var(--a)) translateX(95px) scale(0);opacity:0}}''')

    mk("10-particle", "08-fireworks", "烟花绽放", "fireworks",
       "Canvas 绘制的烟花绽放，节日、庆祝页的压轴效果。",
       "canvas + 重力/阻尼粒子",
       '<canvas class="fx"></canvas>',
       '''.fx{position:absolute;inset:0;width:100%;height:100%}''',
       '''const cv=document.querySelector('.fx'),x=cv.getContext('2d');cv.width=cv.innerWidth=cv.clientWidth;cv.height=cv.innerHeight=cv.clientHeight;let ps=[];
function boom(){const cx=cv.width/2,cy=cv.height*0.45,hue=Math.random()*360;for(let i=0;i<70;i++){const a=Math.PI*2*i/70,v=2+Math.random()*3;ps.push({x:cx,y:cy,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,h:hue})}}
function loop(){x.fillStyle='rgba(7,11,24,.25)';x.fillRect(0,0,cv.width,cv.height);ps.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.04;p.vx*=.99;p.vy*=.99;p.l-=.012;x.globalAlpha=Math.max(0,p.l);x.fillStyle='hsl('+p.h+' 90% 65%)';x.fillRect(p.x,p.y,2,2)});x.globalAlpha=1;ps=ps.filter(p=>p.l>0);requestAnimationFrame(loop)}
boom();loop();setInterval(boom,2600);''')

    mk("10-particle", "09-constellation", "星座连线", "constellation",
       "漂浮光点之间自动连线，科技感网络、数据关系隐喻。",
       "canvas + 距离阈值连线",
       '<canvas class="cx"></canvas>',
       '''.cx{position:absolute;inset:0;width:100%;height:100%}''',
       '''const cv=document.querySelector('.cx'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const pts=Array.from({length:28},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,vx:(Math.random()-.5)*.5,vy:(Math.random()-.5)*.5}));
function loop(){x.clearRect(0,0,cv.width,cv.height);pts.forEach(p=>{p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>cv.width)p.vx*=-1;if(p.y<0||p.y>cv.height)p.vy*=-1});
for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){const d=Math.hypot(pts[i].x-pts[j].x,pts[i].y-pts[j].y);if(d<70){x.strokeStyle='rgba(124,140,255,'+(1-d/70)*.5+')';x.lineWidth=1;x.beginPath();x.moveTo(pts[i].x,pts[i].y);x.lineTo(pts[j].x,pts[j].y);x.stroke()}}
pts.forEach(p=>{x.fillStyle='#a5b4fc';x.beginPath();x.arc(p.x,p.y,2,0,7);x.fill()});requestAnimationFrame(loop)}loop();''')

    mk("10-particle", "10-dust", "尘埃漂浮", "floating-dust",
       "微小颗粒缓慢无序漂浮，安静、沉浸的氛围背景。",
       "canvas + 慢速布朗运动",
       '<canvas class="ds"></canvas>',
       '''.ds{position:absolute;inset:0;width:100%;height:100%}''',
       '''const cv=document.querySelector('.ds'),x=cv.getContext('2d');cv.width=cv.clientWidth;cv.height=cv.clientHeight;const ps=Array.from({length:60},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,r:Math.random()*1.5+.3,a:Math.random()}));
function loop(){x.clearRect(0,0,cv.width,cv.height);ps.forEach(p=>{p.x+=(Math.random()-.5)*.3;p.y-=.15;p.a+=.02;if(p.y<-5)p.y=cv.height+5;x.fillStyle='rgba(200,215,255,'+(Math.sin(p.a)*.3+.4)+')';x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()});requestAnimationFrame(loop)}loop();''')

    # ==================== 11 3D 变换 ====================
    mk("11-3d", "01-flip-card", "3D 翻转卡片", "flip-card",
       "正反面翻转的卡片，成员介绍、背面详情、翻牌游戏。",
       "rotateY 180deg; backface-visibility",
       '<div class="fc"><div class="fc-in"><div class="fc-f">front · 点击翻转</div><div class="fc-b">back · 背面内容</div></div></div>',
       '''.fc{width:200px;height:130px;perspective:700px;cursor:pointer}
.fc-in{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.2,.8,.2,1);animation:fcauto 4s ease-in-out infinite}
.fc:hover .fc-in,.fc.flipped .fc-in{transform:rotateY(180deg);animation:none}
.fc-f,.fc-b{position:absolute;inset:0;display:grid;place-items:center;border-radius:14px;font-weight:700;font-size:15px;backface-visibility:hidden}
.fc-f{background:linear-gradient(135deg,#7c8cff,#4338ca);color:#fff}
.fc-b{background:linear-gradient(135deg,#0f766e,#115e59);color:#ccfbf1;transform:rotateY(180deg)}
@keyframes fcauto{0%,42%{transform:rotateY(0)}58%,100%{transform:rotateY(180deg)}}''',
       '''document.querySelector('.fc').addEventListener('click',function(){this.classList.toggle('flipped')});''')

    mk("11-3d", "02-carousel", "3D 旋转木马", "carousel-3d",
       "多面体绕中轴旋转，焦点图、3D 相册。",
       "rotateY + translateZ; preserve-3d",
       '<div class="car"><div class="car-in"><i>1</i><i>2</i><i>3</i><i>4</i><i>5</i><i>6</i></div></div>',
       '''.car{width:100%;height:100%;perspective:800px;display:grid;place-items:center}
.car-in{position:relative;width:90px;height:110px;transform-style:preserve-3d;animation:car 12s linear infinite}
.car-in i{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-weight:800;font-size:22px;color:#fff;border:1px solid rgba(255,255,255,.3);border-radius:12px;background:linear-gradient(135deg,rgba(124,140,255,.85),rgba(192,132,252,.85));backface-visibility:hidden}
.car-in i:nth-child(1){transform:rotateY(0deg) translateZ(140px)}.car-in i:nth-child(2){transform:rotateY(60deg) translateZ(140px)}.car-in i:nth-child(3){transform:rotateY(120deg) translateZ(140px)}.car-in i:nth-child(4){transform:rotateY(180deg) translateZ(140px)}.car-in i:nth-child(5){transform:rotateY(240deg) translateZ(140px)}.car-in i:nth-child(6){transform:rotateY(300deg) translateZ(140px)}
@keyframes car{to{transform:rotateY(-360deg)}}''')

    mk("11-3d", "03-cube", "3D 立方体", "cube-3d",
       "六面立方体匀速翻转，加载、3D 展示的酷炫元素。",
       "rotateX/Y; translateZ 半边长",
       '<div class="cb"><div class="cb-in"><i></i><i></i><i></i><i></i><i></i><i></i></div></div>',
       '''.cb{width:100%;height:100%;perspective:600px;display:grid;place-items:center}
.cb-in{position:relative;width:80px;height:80px;transform-style:preserve-3d;animation:cb 8s linear infinite}
.cb-in i{position:absolute;width:80px;height:80px;border:2px solid rgba(124,140,255,.8);background:rgba(124,140,255,.2)}
.cb-in i:nth-child(1){transform:translateZ(40px)}.cb-in i:nth-child(2){transform:rotateY(90deg) translateZ(40px)}.cb-in i:nth-child(3){transform:rotateY(180deg) translateZ(40px)}.cb-in i:nth-child(4){transform:rotateY(-90deg) translateZ(40px)}.cb-in i:nth-child(5){transform:rotateX(90deg) translateZ(40px)}.cb-in i:nth-child(6){transform:rotateX(-90deg) translateZ(40px)}
@keyframes cb{to{transform:rotateX(360deg) rotateY(360deg)}}''')

    mk("11-3d", "04-tunnel", "透视隧道", "perspective-tunnel",
       "层层方框向内纵深飞入，科幻穿越感。",
       "多层 scale + perspective",
       '<div class="tn"><i></i><i></i><i></i><i></i><i></i><i></i></div>',
       '''.tn{position:relative;width:100%;height:100%;background:#080b18;overflow:hidden;perspective:400px}
.tn i{position:absolute;left:50%;top:50%;width:160px;height:120px;margin:-60px 0 0 -80px;border:2px solid #7c8cff;border-radius:8px;animation:tn 3s linear infinite;opacity:.8}
.tn i:nth-child(2){animation-delay:.5s}.tn i:nth-child(3){animation-delay:1s}.tn i:nth-child(4){animation-delay:1.5s}.tn i:nth-child(5){animation-delay:2s}.tn i:nth-child(6){animation-delay:2.5s}
@keyframes tn{0%{transform:translateZ(-300px) rotate(0);opacity:0}30%{opacity:.9}100%{transform:translateZ(200px) rotate(45deg);opacity:0}}''')

    mk("11-3d", "05-text-rotate", "3D 文字旋转", "text-3d-rotate",
       "文字在 3D 空间翻转，片头、Hero 区吸睛标题。",
       "rotateX/Y; preserve-3d",
       '<div class="tr">MOTION</div>',
       '''.tr{font:900 46px ui-monospace,monospace;color:#7c8cff;perspective:500px;animation:tr 6s linear infinite;text-shadow:0 0 24px rgba(124,140,255,.5)}
@keyframes tr{0%{transform:rotateX(0) rotateY(0)}50%{transform:rotateX(20deg) rotateY(180deg)}100%{transform:rotateX(0) rotateY(360deg)}}''')

    mk("11-3d", "06-swing", "钟摆摇摆", "pendulum-swing",
       "物体像钟摆一样规律摆动，怀旧、催眠节奏感。",
       "transform-origin 顶端; rotate ±20deg",
       '<div class="sw"><div class="sw-line"></div><div class="sw-ball"></div></div>',
       '''.sw{position:relative;width:200px;height:200px;display:grid;place-items:start center;transform-origin:top center;animation:sw 2.4s ease-in-out infinite alternate}
.sw-line{width:2px;height:110px;background:linear-gradient(#7c8cff,#e879f9)}
.sw-ball{width:56px;height:56px;margin-top:-6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#c7d2fe,#7c8cff 60%,#4338ca);box-shadow:0 10px 24px rgba(0,0,0,.5)}
@keyframes sw{from{transform:rotate(-22deg)}to{transform:rotate(22deg)}}''')

    mk("11-3d", "07-accordion", "3D 手风琴", "accordion-3d",
       "多片扇形折叠展开，菜单、画廊的立体呈现。",
       "rotateY 依次错峰",
       '<div class="ac"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i></div>',
       '''.ac{position:relative;width:220px;height:140px;transform-style:preserve-3d;perspective:700px}
.ac i{position:absolute;left:50%;top:0;width:60px;height:140px;margin-left:-30px;background:linear-gradient(180deg,#7c8cff,#c084fc);border-radius:6px;transform-origin:bottom;transform:rotateY(calc((var(--i) - 2) * 22deg));animation:ac 3s ease-in-out infinite alternate;opacity:.9}
@keyframes ac{to{transform:rotateY(calc((var(--i) - 2) * 55deg))}}''')

    mk("11-3d", "08-perspective-grid", "透视网格地面", "perspective-grid",
       "网格向远方无限延伸流动，赛博空间、80s 复古未来感。",
       "linear-gradient 网格 + translateY",
       '<div class="pg"><div class="pg-g"></div></div>',
       '''.pg{position:relative;width:100%;height:100%;background:linear-gradient(#0a0a1a 40%,#1a0b2e);overflow:hidden;perspective:300px}
.pg-g{position:absolute;left:-50%;right:-50%;bottom:-40%;height:120%;background-image:linear-gradient(rgba(124,140,255,.5) 1px,transparent 1px),linear-gradient(90deg,rgba(124,140,255,.5) 1px,transparent 1px);background-size:40px 40px;transform:rotateX(70deg);animation:pg 1.6s linear infinite}
@keyframes pg{to{background-position:0 40px}}''')

    # ==================== 15 几何图形 ====================
    mk("15-geometric", "01-blob", "变形水滴", "blob-morph",
       "圆润色块像果冻一样变形蠕动，现代背景、聊天气泡。",
       "border-radius 8值动画",
       '<div class="bl">Blob</div>',
       '''.bl{width:170px;height:150px;display:grid;place-items:center;font-weight:800;color:#fff;background:linear-gradient(135deg,#7c8cff,#e879f9);animation:bl 6s ease-in-out infinite;box-shadow:0 20px 50px rgba(124,140,255,.4)}
@keyframes bl{0%,100%{border-radius:60% 40% 51% 49% / 58% 44% 56% 42%;transform:rotate(0)}33%{border-radius:42% 58% 43% 57% / 45% 55% 45% 55%}66%{border-radius:55% 45% 60% 40% / 42% 58% 42% 58%;transform:rotate(8deg)}}''')

    mk("15-geometric", "02-kaleidoscope", "万花筒", "kaleidoscope",
       "对称图形旋转绽放，装饰图案、视觉装置艺术。",
       "conic-gradient + rotate",
       '<div class="kl"></div>',
       '''.kl{width:180px;height:180px;border-radius:50%;background:conic-gradient(from 0deg,#7c8cff,#e879f9,#22d3ee,#34d399,#fbbf24,#7c8cff);animation:kl 10s linear infinite;mask:radial-gradient(circle,transparent 18%,#000 20%,#000 70%,transparent 72%)}
@keyframes kl{to{transform:rotate(360deg)}}''')

    mk("15-geometric", "03-concentric", "同心波纹", "concentric-wave",
       "同心圆一圈圈向外扩散，雷达、音频脉冲的视觉语言。",
       "多环 scale + opacity 衰减",
       '<div class="cw"><i></i><i></i><i></i><i></i><span></span></div>',
       '''.cw{position:relative;width:190px;height:190px;display:grid;place-items:center}
.cw i{position:absolute;width:60px;height:60px;border:2px solid #22d3ee;border-radius:50%;animation:cw 3s ease-out infinite;opacity:0}
.cw i:nth-child(2){animation-delay:.75s}.cw i:nth-child(3){animation-delay:1.5s}.cw i:nth-child(4){animation-delay:2.25s}
.cw span{width:22px;height:22px;border-radius:50%;background:#22d3ee;box-shadow:0 0 18px #22d3ee}
@keyframes cw{0%{transform:scale(.4);opacity:.9}100%{transform:scale(3);opacity:0}}''')

    mk("15-geometric", "04-grid-wave", "网格波动", "grid-wave",
       "点阵如波浪般起伏，数据场、律动背景。",
       "radial-gradient 点阵 + scale 波动",
       '<div class="gw"></div>',
       '''.gw{width:100%;height:100%;background-image:radial-gradient(circle,#7c8cff 2px,transparent 2.5px);background-size:24px 24px;animation:gw 2.4s ease-in-out infinite}
@keyframes gw{0%,100%{transform:scale(1);opacity:.8}50%{transform:scale(1.06);opacity:1;filter:drop-shadow(0 0 6px #7c8cff)}}''')

    mk("15-geometric", "05-spiral", "螺旋旋转", "spiral",
       "旋转的螺旋线，催眠、加载、抽象的视觉焦点。",
       "conic/repeating-conic rotate",
       '<div class="sp"></div>',
       '''.sp{width:170px;height:170px;border-radius:50%;background:repeating-conic-gradient(from 0deg,#7c8cff 0deg 12deg,transparent 12deg 30deg);mask:radial-gradient(circle,transparent 22%,#000 24%);animation:sp 6s linear infinite}
@keyframes sp{to{transform:rotate(360deg)}}''')

    mk("15-geometric", "06-hex", "六边形蜂巢", "hex-grid",
       "六边形网格呼吸点亮，科技、生物、区块链意象。",
       "clip-path 六边形 + 依次点亮",
       '<div class="hx">' + ''.join('<i style="--i:' + str(i) + '"></i>' for i in range(9)) + '</div>',
       '''.hx{display:grid;grid-template-columns:repeat(3,46px);gap:8px}
.hx i{width:46px;height:52px;background:#26304a;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);animation:hx 2.7s ease-in-out infinite;animation-delay:calc(var(--i)*.15s)}
@keyframes hx{0%,100%{background:#26304a;transform:scale(.92)}50%{background:#7c8cff;transform:scale(1);box-shadow:0 0 14px #7c8cff}}''')

    # ==================== 13 转场过渡 ====================
    mk("13-transition", "01-circle-reveal", "圆形揭示", "circle-reveal",
       "圆形从中心扩散揭开内容，图片查看器、场景切换。",
       "clip-path circle 0→150%",
       '<div class="cr"><div class="cr-bg">NEW WORLD</div><div class="cw2"></div></div>',
       '''.cr{position:relative;width:100%;height:100%;background:#0f172a;display:grid;place-items:center;overflow:hidden}
.cr-bg{font-size:26px;font-weight:800;color:#e7eaf2}
.cw2{position:absolute;inset:0;background:linear-gradient(135deg,#7c8cff,#e879f9);clip-path:circle(0 at 50% 50%);animation:cr 3s ease-in-out infinite;display:grid;place-items:center;color:#fff;font-weight:800;font-size:20px}
.cw2::after{content:"REVEAL"}
@keyframes cr{0%,10%{clip-path:circle(0 at 50% 50%)}45%,60%{clip-path:circle(150% at 50% 50%)}100%{clip-path:circle(0 at 50% 50%)}}''')

    mk("13-transition", "02-blinds", "百叶窗切换", "blinds-transition",
       "多条纹像百叶窗般依次翻转，图片轮播转场。",
       "多条 scaleY 依次延时",
       '<div class="bd">' + ''.join('<i style="--i:' + str(i) + '"></i>' for i in range(8)) + '</div>',
       '''.bd{display:flex;gap:4px;width:220px;height:130px}
.bd i{flex:1;background:linear-gradient(180deg,#7c8cff,#e879f9);transform-origin:top;animation:bd 3s ease-in-out infinite;animation-delay:calc(var(--i)*.08s);border-radius:3px}
@keyframes bd{0%,15%{transform:scaleY(0)}45%,60%{transform:scaleY(1)}90%,100%{transform:scaleY(0)}}''')

    mk("13-transition", "03-wipe", "斜切擦除", "diagonal-wipe",
       "斜向色块扫过画面，章节切换、画面转场。",
       "clip-path polygon 平移",
       '<div class="wp"><span>CONTENT</span><i></i></div>',
       '''.wp{position:relative;width:100%;height:100%;background:#141a2e;display:grid;place-items:center;overflow:hidden}
.wp span{font-size:24px;font-weight:800;color:#94a3b8}
.wp i{position:absolute;inset:-50%;background:linear-gradient(135deg,#22d3ee,#7c8cff);clip-path:polygon(0 40%,100% 0,100% 60%,0 100%);animation:wp 3s ease-in-out infinite}
@keyframes wp{0%{transform:translateX(-100%)}50%{transform:translateX(0)}100%{transform:translateX(100%)}}''')

    mk("13-transition", "04-morph-modal", "形变弹窗", "morph-modal",
       "小圆点放大变形成弹窗，FAB 展开、分享面板常见。",
       "border-radius + scale 联动",
       '<div class="mo"><div class="mo-card"><b>Hello Modal</b><small>从圆点形变而来</small></div></div>',
       '''.mo{width:100%;height:100%;display:grid;place-items:center}
.mo-card{width:60px;height:60px;border-radius:50%;background:linear-gradient(135deg,#7c8cff,#c084fc);display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;animation:mo 3.4s ease-in-out infinite}
.mo-card b,.mo-card small{white-space:nowrap;opacity:0;color:#fff;animation:moT 3.4s ease-in-out infinite}
.mo-card b{font-size:18px}.mo-card small{font-size:11px;margin-top:4px}
@keyframes mo{0%,12%,88%,100%{width:60px;height:60px;border-radius:50%}40%,60%{width:210px;height:120px;border-radius:16px}}
@keyframes moT{0%,35%,65%,100%{opacity:0;transform:translateY(8px)}45%,55%{opacity:1;transform:translateY(0)}}''')

    mk("13-transition", "05-page-curl", "翻页卷曲", "page-curl",
       "页面边角卷起翻开，电子书、相册翻页质感。",
       "transform skew + gradient 阴影",
       '<div class="pc"><div class="pc-p"><span>PAGE 01</span></div><div class="pc-fold"></div></div>',
       '''.pc{position:relative;width:200px;height:140px;perspective:800px}
.pc-p{width:100%;height:100%;background:linear-gradient(135deg,#f8fafc,#cbd5e1);border-radius:8px;display:grid;place-items:center;color:#334155;font-weight:800;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.pc-fold{position:absolute;right:0;bottom:0;width:0;height:0;background:linear-gradient(135deg,#fff,#94a3b8);box-shadow:-4px -4px 12px rgba(0,0,0,.3);animation:pc 3s ease-in-out infinite alternate}
@keyframes pc{from{width:0;height:0;border-radius:0}to{width:130px;height:100px;border-radius:60% 0 0 0}}''')

    mk("13-transition", "06-shutter", "快门开合", "shutter",
       "上下两片如相机快门开合，图片揭幕、惊喜呈现。",
       "两片 scaleY 开合",
       '<div class="sh"><div class="sh-top"></div><div class="sh-txt">REVEAL</div><div class="sh-bot"></div></div>',
       '''.sh{position:relative;width:100%;height:100%;background:#0f172a;display:grid;place-items:center;overflow:hidden}
.sh-txt{font-size:26px;font-weight:800;color:#e7eaf2;letter-spacing:4px}
.sh-top,.sh-bot{position:absolute;left:0;width:100%;height:50%;background:linear-gradient(#7c8cff,#4338ca)}
.sh-top{top:0;transform-origin:top;animation:sht 3s ease-in-out infinite}
.sh-bot{bottom:0;transform-origin:bottom;animation:sht 3s ease-in-out infinite}
@keyframes sht{0%,15%,85%,100%{transform:scaleY(1)}40%,60%{transform:scaleY(0)}}''')

    # ==================== 14 滚动动效 ====================
    mk("14-scroll", "01-parallax", "视差层叠", "parallax-layers",
       "多层以不同速度移动形成纵深感，滚动叙事的基础。",
       "多层 translateX 差速",
       '<div class="pxl"><div class="pxl-sky"></div><div class="pxl-mid">◢ ◤ ◢ ◤</div><div class="pxl-front">▲ ▲ ▲</div></div>',
       '''.pxl{position:relative;width:100%;height:100%;background:linear-gradient(#0c1440,#3b1d5e);overflow:hidden}
.pxl-mid{position:absolute;bottom:20%;left:0;width:200%;color:#6d28d9;font-size:36px;white-space:nowrap;animation:px1 12s linear infinite}
.pxl-front{position:absolute;bottom:8%;left:0;width:200%;color:#7c8cff;font-size:28px;white-space:nowrap;animation:px1 6s linear infinite}
@keyframes px1{to{transform:translateX(-50%)}}''')

    mk("14-scroll", "02-scroll-progress", "滚动进度环", "scroll-progress-ring",
       "环形进度随滚动增长，阅读进度、回到顶部指示。",
       "conic-gradient + JS 计算滚动比",
       '<div class="sprog"><svg viewBox="0 0 80 80"><circle class="bg" cx="40" cy="40" r="34"/><circle class="fg" cx="40" cy="40" r="34"/></svg><span>0%</span></div>',
       '''.sprog{position:relative;width:90px;height:90px;display:grid;place-items:center}
.sprog svg{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg)}
.sprog circle{fill:none;stroke-width:7}.sprog .bg{stroke:#26304a}.sprog .fg{stroke:#7c8cff;stroke-linecap:round;stroke-dasharray:213.6;stroke-dashoffset:213.6;transition:stroke-dashoffset .2s}
.sprog span{font-size:16px;font-weight:800;color:#e7eaf2}''',
       '''const fg=document.querySelector('.sprog .fg'),sp=document.querySelector('.sprog span');let p=0;setInterval(()=>{p=(p+2)%101;fg.style.strokeDashoffset=213.6*(1-p/100);sp.textContent=p+'%'},80);''')

    mk("14-scroll", "03-card-stack", "卡片堆叠", "card-stack",
       "卡片层层叠放并依次展开，轮播、消息堆叠。",
       "多层 translateY/rotate 错峰",
       '<div class="cs"><i style="--i:3"></i><i style="--i:2"></i><i style="--i:1"></i><i style="--i:0">TOP</i></div>',
       '''.cs{position:relative;width:180px;height:120px}
.cs i{position:absolute;inset:0;display:grid;place-items:center;border-radius:12px;font-weight:800;color:#fff;background:linear-gradient(135deg,hsl(calc(220 + var(--i)*25) 80% 60%),hsl(calc(280 + var(--i)*20) 80% 55%));animation:cs 3.4s ease-in-out infinite;animation-delay:calc(var(--i)*-.4s);box-shadow:0 8px 24px rgba(0,0,0,.4)}
@keyframes cs{0%,20%{transform:translateY(calc(var(--i)*-8px)) scale(calc(1 - var(--i)*.04))}60%,100%{transform:translateY(calc(var(--i)*-16px)) scale(calc(1 - var(--i)*.04))}}''')

    mk("14-scroll", "04-horizontal-marquee", "水平跑马灯", "horizontal-marquee",
       "文字无缝横向滚动，公告、标签云、logo 墙。",
       "两份内容 translateX -50% 无缝",
       '<div class="mq"><div class="mq-in"><span>NEW ARRIVAL ✦ HOT SALE ✦ JUST FOR YOU ✦&nbsp;</span><span>NEW ARRIVAL ✦ HOT SALE ✦ JUST FOR YOU ✦&nbsp;</span></div></div>',
       '''.mq{width:100%;overflow:hidden;padding:18px 0;background:#141a2e}
.mq-in{display:flex;width:max-content;animation:mq 12s linear infinite}
.mq span{font-size:20px;font-weight:800;color:#7c8cff;white-space:nowrap}
@keyframes mq{to{transform:translateX(-50%)}}''')

    mk("14-scroll", "05-scroll-hint", "滚动提示箭头", "scroll-hint",
       "底部箭头轻点提示「向下滚动」，首屏引导标配。",
       "mouse 滚动点 + 箭头下移",
       '<div class="sh2"><div class="mouse"><i></i></div><div class="down">↓</div></div>',
       '''.sh2{display:flex;flex-direction:column;align-items:center;gap:12px}
.mouse{width:26px;height:42px;border:2px solid #7c8cff;border-radius:14px;position:relative}
.mouse i{position:absolute;left:50%;top:8px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:#7c8cff;animation:mw 1.6s ease-in-out infinite}
.down{color:#7c8cff;font-size:20px;animation:dn 1.6s ease-in-out infinite}
@keyframes mw{0%{transform:translateY(0);opacity:1}70%,100%{transform:translateY(14px);opacity:0}}
@keyframes dn{0%,100%{transform:translateY(0);opacity:.4}50%{transform:translateY(8px);opacity:1}}''')

    # ==================== 16 反馈动效 ====================
    mk("16-feedback", "01-like-heart", "点赞爆心", "like-heart",
       "点赞时爱心弹出并放大，社交互动的即时爽感。",
       "scale 弹跳 + 粒子",
       '<button class="lk">♥ <span>128</span><i>+1</i></button>',
       '''.lk{position:relative;padding:14px 26px;border:1px solid #fb7185;border-radius:999px;background:#2a1520;color:#fb7185;font-size:20px;cursor:pointer}
.lk span{font-size:14px;color:#e7eaf2;margin-left:4px}
.lk i{position:absolute;right:-6px;top:-10px;font-size:13px;font-style:normal;color:#fde047;opacity:0}
.lk:hover{animation:lkb 1s ease}
.lk:hover i{animation:lkp 1s ease}
@keyframes lkb{0%,100%{transform:scale(1)}30%{transform:scale(1.25)}50%{transform:scale(.95)}70%{transform:scale(1.1)}}
@keyframes lkp{0%{opacity:0;transform:translateY(0) scale(.5)}30%{opacity:1;transform:translateY(-16px) scale(1.2)}100%{opacity:0;transform:translateY(-34px) scale(1)}}''')

    mk("16-feedback", "02-shake", "摇头否定", "shake",
       "表单校验失败时输入框左右摇头，清晰的错误反馈。",
       "translateX 交替衰减",
       '<div class="sk">✕ 输入有误，请重试</div>',
       '''.sk{padding:14px 24px;border:1px solid #f87171;border-radius:10px;background:#2a1618;color:#fca5a5;font-weight:700;animation:sk 2.6s ease-in-out infinite}
@keyframes sk{0%,70%,100%{transform:translateX(0)}74%{transform:translateX(-8px)}78%{transform:translateX(8px)}82%{transform:translateX(-6px)}86%{transform:translateX(6px)}90%{transform:translateX(0)}}''')

    mk("16-feedback", "03-toggle", "弹性开关", "spring-toggle",
       "开关切换带弹性回弹，设置页的状态控件。",
       "cubic-bezier 过冲",
       '<div class="tg"><i></i></div>',
       '''.tg{width:66px;height:36px;border-radius:999px;background:#374151;padding:4px;cursor:pointer;animation:tgbg 2.4s ease-in-out infinite}
.tg i{display:block;width:28px;height:28px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.4);animation:tgi 2.4s cubic-bezier(.3,1.5,.5,1) infinite}
@keyframes tgbg{0%,45%{background:#374151}55%,100%{background:#34d399}}
@keyframes tgi{0%,45%{transform:translateX(0)}55%,100%{transform:translateX(30px)}}''')

    mk("16-feedback", "04-success-check", "成功打勾", "success-check",
       "对勾沿路径被画出的成功确认，支付、提交完成。",
       "SVG stroke-dashoffset 递减",
       '<div class="ok"><svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="27"/><path d="M18 31 L27 40 L43 22"/></svg></div>',
       '''.ok svg{width:110px;height:110px}
.ok circle{fill:none;stroke:#34d399;stroke-width:3;stroke-dasharray:170;stroke-dashoffset:170;animation:draw 3s ease-out infinite}
.ok path{fill:none;stroke:#34d399;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:40;stroke-dashoffset:40;animation:draw 3s ease-out .5s infinite}
@keyframes draw{0%{stroke-dashoffset:170}40%,75%{stroke-dashoffset:0}100%{stroke-dashoffset:0}}''')

    mk("16-feedback", "05-notification", "通知弹跳", "notification-pop",
       "通知从顶部弹入并轻微回弹，消息提醒。",
       "translateY + cubic-bezier",
       '<div class="nt"><div class="nt-card"><b>新消息</b><small>你有 3 条未读通知</small></div></div>',
       '''.nt{width:100%;height:100%;display:grid;place-items:start center;padding-top:12px}
.nt-card{width:220px;padding:12px 16px;border-radius:12px;background:#1f2937;border:1px solid #374151;display:flex;flex-direction:column;gap:3px;animation:ntp 3s cubic-bezier(.2,1.3,.4,1) infinite;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.nt-card b{color:#e7eaf2;font-size:14px}.nt-card small{color:#9ca3af;font-size:12px}
@keyframes ntp{0%,15%{transform:translateY(-70px);opacity:0}25%,75%{transform:translateY(0);opacity:1}85%,100%{transform:translateY(-70px);opacity:0}}''')

    mk("16-feedback", "06-confetti", "彩纸礼花", "confetti",
       "五彩纸片从上方纷纷落下，庆祝、成功的巅峰反馈。",
       "多色纸片旋转飘落",
       '<div class="cf">' + ''.join('<i style="--x:' + str(i*9) + '%;--c:hsl(' + str(i*40) + ' 85% 60%);--d:' + str((i%5)*.4) + 's"></i>' for i in range(11)) + '</div>',
       '''.cf{position:relative;width:100%;height:100%;background:#0f172a;overflow:hidden}
.cf i{position:absolute;top:-20px;left:var(--x);width:9px;height:14px;background:var(--c);animation:cf 3.4s var(--d) linear infinite}
@keyframes cf{0%{transform:translateY(0) rotate(0);opacity:1}100%{transform:translateY(230px) rotate(720deg);opacity:.8}}''')

    mk("16-feedback", "07-balloons", "气球上升", "balloons",
       "气球缓缓升空，庆祝、生日、活动页的轻盈氛围。",
       "translateY 上升 + 摆动",
       '<div class="bln"><i style="--x:18%;--c:#f87171;--d:0s"></i><i style="--x:42%;--c:#fbbf24;--d:1s"></i><i style="--x:66%;--c:#34d399;--d:.5s"></i><i style="--x:85%;--c:#7c8cff;--d:1.5s"></i></div>',
       '''.bln{position:relative;width:100%;height:100%;background:linear-gradient(#0c1a2e,#153a4a);overflow:hidden}
.bln i{position:absolute;bottom:-60px;left:var(--x);width:34px;height:44px;border-radius:50% 50% 45% 45%;background:var(--c);animation:bln 5s var(--d) ease-in infinite}
.bln i::after{content:"";position:absolute;bottom:-30px;left:50%;width:1px;height:30px;background:rgba(255,255,255,.4)}
@keyframes bln{0%{transform:translateY(0) rotate(-6deg)}50%{transform:translateY(-130px) rotate(6deg)}100%{transform:translateY(-280px) rotate(-4deg);opacity:0}}''')

    # ==================== 17 光标特效 ====================
    mk("17-cursor", "01-custom-cursor", "自定义光标", "custom-cursor",
       "圆形光标环跟随鼠标，隐藏系统光标的高端官网感。",
       "JS 跟随 translate; 平滑插值",
       '<div class="cc"><div class="cc-ring"></div><div class="cc-dot"></div><p>在这个区域移动鼠标</p></div>',
       '''.cc{position:relative;width:100%;height:100%;background:#0f172a;cursor:none;display:grid;place-items:center;overflow:hidden}
.cc p{color:#475569;font-size:14px}
.cc-ring,.cc-dot{position:absolute;left:0;top:0;border-radius:50%;pointer-events:none;transform:translate(-50%,-50%)}
.cc-ring{width:36px;height:36px;border:1.5px solid #7c8cff;transition:width .2s,height .2s}
.cc-dot{width:6px;height:6px;background:#e879f9}''',
       '''const a=document.querySelector('.cc'),r=a.querySelector('.cc-ring'),d=a.querySelector('.cc-dot');let mx=innerWidth/2,my=innerHeight/2,rx=mx,ry=my;a.addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY;d.style.left=mx+'px';d.style.top=my+'px'});(function loop(){rx+=(mx-rx)*.15;ry+=(my-ry)*.15;r.style.left=rx+'px';r.style.top=ry+'px';requestAnimationFrame(loop)})();''')

    mk("17-cursor", "02-cursor-trail", "光标拖尾", "cursor-trail",
       "鼠标移动留下渐隐光点拖尾，炫酷的互动背景。",
       "JS 生成拖尾粒子渐隐",
       '<div class="ctl"><p>快速移动鼠标看看拖尾</p></div>',
       '''.ctl{position:relative;width:100%;height:100%;background:#0a0a1a;overflow:hidden}
.ctl p{position:relative;color:#475569;font-size:14px;display:grid;place-items:center;height:100%;margin:0}
.ctl i{position:absolute;border-radius:50%;pointer-events:none;transform:translate(-50%,-50%)}''',
       '''const a=document.querySelector('.ctl');a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect(),p=document.createElement('i'),s=6+Math.random()*8;p.style.width=p.style.height=s+'px';p.style.left=(e.clientX-r.left)+'px';p.style.top=(e.clientY-r.top)+'px';p.style.background='hsl('+(e.clientX%360)+' 90% 65%)';a.appendChild(p);p.animate([{opacity:.9,transform:'translate(-50%,-50%) scale(1)'},{opacity:0,transform:'translate(-50%,-50%) scale(0)'}],{duration:600,easing:'ease-out'}).onfinish=()=>p.remove()});''')

    mk("17-cursor", "03-magnetic-ring", "磁吸光标环", "magnetic-cursor",
       "光标环接近按钮时被吸附放大，交互暗示强烈。",
       "JS hover 放大 + 位置吸附",
       '<div class="mr"><button>靠近我</button><div class="mr-ring"></div></div>',
       '''.mr{position:relative;width:100%;height:100%;background:#0f172a;display:grid;place-items:center;cursor:none;overflow:hidden}
.mr button{padding:14px 30px;border:1px solid #7c8cff;border-radius:999px;background:#232b45;color:#dfe3ff;font-weight:600;cursor:none}
.mr-ring{position:absolute;width:34px;height:34px;border:1.5px solid #22d3ee;border-radius:50%;pointer-events:none;transform:translate(-50%,-50%);transition:width .2s,height .2s,background .2s}''',
       '''const a=document.querySelector('.mr'),r=a.querySelector('.mr-ring'),b=a.querySelector('button');let mx=0,my=0;a.addEventListener('mousemove',e=>{const q=a.getBoundingClientRect();mx=e.clientX-q.left;my=e.clientY-q.top;r.style.left=mx+'px';r.style.top=my+'px'});b.addEventListener('mouseenter',()=>{r.style.width='90px';r.style.height='90px';r.style.background='rgba(34,211,238,.12)'});b.addEventListener('mouseleave',()=>{r.style.width='34px';r.style.height='34px';r.style.background='transparent'});''')

    mk("17-cursor", "04-spotlight-follow", "聚光跟随", "spotlight-follow",
       "暗色区域中一团光跟着鼠标移动，聚焦阅读区域。",
       "radial-gradient mask 跟随",
       '<div class="sf"><div class="sf-text"> spotlight 跟随鼠标照亮内容区域，营造聚焦氛围</div></div>',
       '''.sf{position:relative;width:100%;height:100%;background:#050810;overflow:hidden;--x:50%;--y:50%}
.sf-text{position:absolute;inset:0;display:grid;place-items:center;padding:30px;color:#334155;font-size:15px;line-height:1.8;text-align:center}
.sf::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(140px circle at var(--x) var(--y),transparent 0%,rgba(5,8,16,.97) 100%)}''',
       '''const a=document.querySelector('.sf');a.addEventListener('mousemove',e=>{const r=a.getBoundingClientRect();a.style.setProperty('--x',(e.clientX-r.left)+'px');a.style.setProperty('--y',(e.clientY-r.top)+'px')});''')

    # ==================== 18 背景动效 ====================
    mk("18-background", "01-aurora", "极光渐变", "aurora-gradient",
       "大面积彩色光晕缓慢流动，现代落地页的梦幻背景。",
       "多个模糊色块漂移动画",
       '<div class="au"><i></i><i></i><i></i></div>',
       '''.au{position:relative;width:100%;height:100%;background:#0b1020;overflow:hidden;filter:blur(30px)}
.au i{position:absolute;border-radius:50%;filter:blur(10px)}
.au i:nth-child(1){width:220px;height:220px;left:0;top:-40px;background:#7c8cff;animation:au1 9s ease-in-out infinite alternate}
.au i:nth-child(2){width:260px;height:200px;right:-40px;top:20px;background:#e879f9;animation:au1 11s ease-in-out infinite alternate-reverse}
.au i:nth-child(3){width:200px;height:200px;left:30%;bottom:-80px;background:#22d3ee;animation:au1 8s ease-in-out infinite alternate}
@keyframes au1{to{transform:translate(60px,50px) scale(1.2)}}''')

    mk("18-background", "02-mesh", "流动网格背景", "mesh-gradient",
       "多色网格渐变缓缓流动，SaaS 官网常见的高级背景。",
       "radial-gradient 多点 + 位移动画",
       '<div class="ms"></div>',
       '''.ms{width:100%;height:100%;background:radial-gradient(at 20% 20%,#7c8cff 0,transparent 50%),radial-gradient(at 80% 30%,#e879f9 0,transparent 50%),radial-gradient(at 50% 80%,#22d3ee 0,transparent 50%),#0b1020;background-size:150% 150%;animation:ms 12s ease-in-out infinite alternate}
@keyframes ms{to{background-position:100% 50%}}''')

    mk("18-background", "03-noise", "动态噪点", "animated-noise",
       "细密噪点持续抖动，胶片质感、复古纹理叠加层。",
       "SVG feTurbulence + baseFrequency 动画",
       '<div class="nz"><svg><filter id="nzf"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3"/></filter><rect width="100%" height="100%" filter="url(#nzf)"/></svg><span>NOISE TEXTURE</span></div>',
       '''.nz{position:relative;width:100%;height:100%;background:#1a1a2e;display:grid;place-items:center;overflow:hidden}
.nz svg{position:absolute;inset:0;width:100%;height:100%;opacity:.18}
.nz rect{animation:nzf .6s steps(3) infinite}
.nz span{position:relative;color:#e7eaf2;font-weight:800;font-size:20px;letter-spacing:3px}
@keyframes nzf{0%{transform:translate(0,0)}33%{transform:translate(-5px,3px)}66%{transform:translate(4px,-4px)}}''')

    mk("18-background", "04-liquid-waves", "液态波浪", "liquid-waves",
       "多层波浪交叠起伏，落地页底部的分隔波浪。",
       "SVG path 平移 + 多层错速",
       '<div class="lw"><i></i><i></i><i></i></div>',
       '''.lw{position:relative;width:100%;height:100%;background:linear-gradient(#7c8cff,#4338ca);overflow:hidden}
.lw i{position:absolute;left:-50%;width:200%;height:80px;bottom:0;background:#0b1020;border-radius:45% 55% 0 0 / 100% 100% 0 0;animation:lw 4s ease-in-out infinite alternate}
.lw i:nth-child(2){background:#1a1e3a;bottom:-20px;animation-duration:5.5s;opacity:.8}
.lw i:nth-child(3){background:#0b1020;bottom:-40px;animation-duration:7s;opacity:.6}
@keyframes lw{to{transform:translateX(25%) rotate(3deg)}}''')

    mk("18-background", "05-metaballs", "黏液融合球", "metaballs",
       "多个圆球相互靠近时黏连融合，SVG 滤镜的经典玩法。",
       "SVG feGaussianBlur + feColorMatrix",
       '<div class="mb"><svg width="100%" height="100%"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="10" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 20 -10"/></filter><g filter="url(#goo)"><circle class="a" cx="0" cy="0" r="28"/><circle class="b" cx="0" cy="0" r="34"/></g></svg></div>',
       '''.mb{width:100%;height:100%;background:#0b1020}
.mb circle{fill:#7c8cff}
.mb .a{animation:mba 5s ease-in-out infinite alternate}
.mb .b{animation:mbb 5s ease-in-out infinite alternate}
@keyframes mba{from{transform:translate(90px,95px)}to{transform:translate(200px,95px)}}
@keyframes mbb{from{transform:translate(230px,95px)}to{transform:translate(120px,95px)}}''')

    mk("18-background", "06-rays", "放射光芒", "rotating-rays",
       "中心放射的光束缓缓旋转，焦点聚焦、背景装饰。",
       "conic-gradient 旋转",
       '<div class="ry"><div class="ry-in"></div><span>★</span></div>',
       '''.ry{position:relative;width:100%;height:100%;background:#0b1020;display:grid;place-items:center;overflow:hidden}
.ry-in{position:absolute;width:400px;height:400px;background:repeating-conic-gradient(from 0deg,rgba(124,140,255,.28) 0deg 8deg,transparent 8deg 20deg);animation:ry 24s linear infinite;mask:radial-gradient(circle,#000 10%,transparent 65%)}
.ry span{position:relative;color:#e879f9;font-size:36px;text-shadow:0 0 20px #e879f9}
@keyframes ry{to{transform:rotate(360deg)}}''')

    # ==================== 19 数据动效 ====================
    mk("19-data", "01-counter", "数字滚动", "number-counter",
       "数字从 0 快速累加到目标值，数据大屏、统计卡标配。",
       "JS requestAnimationFrame 缓动计数",
       '<div class="ct"><b id="num">0</b><span>位用户正在使用</span></div>',
       '''.ct{display:flex;flex-direction:column;align-items:center;gap:6px}
.ct b{font-size:52px;font-weight:800;color:#7c8cff;font-variant-numeric:tabular-nums}
.ct span{color:#94a3b8;font-size:14px}''',
       '''const el=document.getElementById('num'),target=128460;let t0=null;function step(t){if(!t0)t0=t;const p=Math.min((t-t0)/2000,1),ease=1-Math.pow(1-p,3);el.textContent=Math.floor(ease*target).toLocaleString();if(p<1)requestAnimationFrame(step)}requestAnimationFrame(step);setInterval(()=>{t0=null;requestAnimationFrame(step)},4000);''')

    mk("19-data", "02-bar-chart", "柱状图生长", "bar-chart-grow",
       "柱状图从底部依次生长，数据可视化入场动画。",
       "scaleY 0→1; transform-origin bottom",
       '<div class="bc"><i style="--h:40%;--i:0"></i><i style="--h:75%;--i:1"></i><i style="--h:55%;--i:2"></i><i style="--h:95%;--i:3"></i><i style="--h:68%;--i:4"></i><i style="--h:82%;--i:5"></i></div>',
       '''.bc{display:flex;align-items:flex-end;gap:10px;width:220px;height:130px;padding-bottom:10px;border-bottom:2px solid #334155}
.bc i{flex:1;height:var(--h);background:linear-gradient(#22d3ee,#7c8cff);border-radius:4px 4px 0 0;transform-origin:bottom;animation:bc 2.4s ease-out infinite;animation-delay:calc(var(--i)*.12s)}
@keyframes bc{0%{transform:scaleY(0)}50%,85%{transform:scaleY(1)}100%{transform:scaleY(0)}}''')

    mk("19-data", "03-line-chart", "折线图描绘", "line-chart-draw",
       "折线沿路径被一笔描绘出来，趋势图的优雅入场。",
       "SVG stroke-dashoffset 递减",
       '<div class="lc"><svg viewBox="0 0 240 120"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#22d3ee"/><stop offset="1" stop-color="#e879f9"/></linearGradient></defs><path d="M10 100 L50 70 L90 85 L130 40 L170 60 L210 20 L230 35"/></svg></div>',
       '''.lc svg{width:240px;height:120px}
.lc path{fill:none;stroke:url(#lg);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:320;stroke-dashoffset:320;animation:lc 3s ease-in-out infinite}
@keyframes lc{0%{stroke-dashoffset:320}60%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:320}}''')

    mk("19-data", "04-gauge", "仪表盘指针", "gauge-meter",
       "仪表指针平滑摆到读数，性能监控、速度表。",
       "rotate 指针 + conic 刻度",
       '<div class="gg"><div class="gg-arc"></div><div class="gg-needle"></div><span>78%</span></div>',
       '''.gg{position:relative;width:170px;height:100px;overflow:hidden}
.gg-arc{position:absolute;left:5px;top:5px;width:160px;height:160px;border-radius:50%;background:conic-gradient(from 270deg,#34d399 0deg 180deg,#26304a 180deg 220deg,transparent 220deg 360deg);mask:radial-gradient(circle,transparent 58%,#000 60%)}
.gg-needle{position:absolute;left:50%;bottom:0;width:3px;height:70px;background:#f8fafc;transform-origin:bottom center;border-radius:2px;animation:gg 3s ease-in-out infinite alternate}
.gg span{position:absolute;left:50%;bottom:8px;transform:translateX(-50%);font-size:20px;font-weight:800;color:#e7eaf2}
@keyframes gg{from{transform:translateX(-50%) rotate(-80deg)}to{transform:translateX(-50%) rotate(70deg)}}''')

    mk("19-data", "05-progress-fill", "进度条填充", "progress-fill",
       "进度条带流光填充，上传、任务进度的进度展示。",
       "width + 条纹流动",
       '<div class="pf"><div class="pf-bar"><i></i></div><span>正在处理…</span></div>',
       '''.pf{display:flex;flex-direction:column;gap:8px;width:220px}
.pf-bar{height:14px;border-radius:999px;background:#26304a;overflow:hidden}
.pf-bar i{display:block;height:100%;width:0;border-radius:999px;background:repeating-linear-gradient(45deg,#7c8cff,#7c8cff 10px,#a5b4fc 10px,#a5b4fc 20px);background-size:40px 40px;animation:pf 3s ease-in-out infinite}
.pf span{color:#94a3b8;font-size:12px}
@keyframes pf{0%{width:0;background-position:0 0}60%,85%{width:88%;background-position:40px 0}100%{width:0}}''')

    # ==================== 20 SVG 动效 ====================
    mk("20-svg", "01-path-draw", "SVG 路径描绘", "svg-path-draw",
       "线条像被一笔笔画出，logo 揭幕、签名动画的基础。",
       "pathLength=1 + stroke-dashoffset 1→0",
       '<div class="sv"><svg viewBox="0 0 200 120"><path pathLength="1" d="M20 90 C50 10,90 10,110 60 S170 110,185 30"/></svg></div>',
       '''.sv svg{width:220px;height:130px}
.sv path{fill:none;stroke:#7c8cff;stroke-width:4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:sv 3s ease-in-out infinite;filter:drop-shadow(0 0 6px #7c8cff)}
@keyframes sv{0%{stroke-dashoffset:1}55%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}''')

    mk("20-svg", "02-morph", "SVG 形变", "svg-morph",
       "图形在两种形状间平滑变形，图标切换、抽象装饰。",
       "CSS d 属性过渡（或 SMIL animate）",
       '<div class="sm"><svg viewBox="0 0 120 120"><path fill="#e879f9"><animate attributeName="d" dur="3s" repeatCount="indefinite" values="M60 15 L105 95 L15 95 Z;M60 10 A50 50 0 1 1 59 10 Z;M60 15 L105 95 L15 95 Z"/></path></svg></div>',
       '''.sm svg{width:150px;height:150px;filter:drop-shadow(0 0 12px rgba(232,121,249,.5))}''')

    mk("20-svg", "03-path-follow", "沿路径运动", "path-follow",
       "小点沿轨迹运动，导航指示、轨迹动画。",
       "offset-path + offset-distance",
       '<div class="pf2"><svg viewBox="0 0 240 100"><path id="track" d="M20 70 C70 10,170 10,220 70" fill="none" stroke="#26304a" stroke-width="2"/></svg><i></i></div>',
       '''.pf2{position:relative;width:240px;height:100px}
.pf2 svg{position:absolute;inset:0;width:100%;height:100%}
.pf2 i{position:absolute;left:0;top:0;width:14px;height:14px;border-radius:50%;background:#22d3ee;box-shadow:0 0 14px #22d3ee;offset-path:path('M20 70 C70 10,170 10,220 70');animation:pf2 3s ease-in-out infinite}
@keyframes pf2{to{offset-distance:100%}}''')

    mk("20-svg", "04-filter-goo", "黏连滤镜文字", "svg-goo-text",
       "文字与圆点黏连融合，液态加载、创意标题。",
       "feGaussianBlur + feColorMatrix 阈值",
       '<div class="gt2"><svg width="100%" height="100%"><defs><filter id="goo2"><feGaussianBlur in="SourceGraphic" stdDeviation="6" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 18 -8"/></filter></defs><g filter="url(#goo2)" fill="#7c8cff"><circle class="c1" r="22"/><circle class="c2" r="22"/><circle class="c3" r="22"/></g></svg></div>',
       '''.gt2{width:220px;height:120px}
.gt2 circle{fill:#7c8cff}
.gt2 .c1{animation:g1 3s ease-in-out infinite alternate}
.gt2 .c2{animation:g2 3s ease-in-out infinite alternate}
.gt2 .c3{animation:g3 3s ease-in-out infinite alternate}
@keyframes g1{from{transform:translate(60px,60px)}to{transform:translate(150px,60px)}}
@keyframes g2{from{transform:translate(110px,60px)}to{transform:translate(110px,60px) scale(1.2)}}
@keyframes g3{from{transform:translate(160px,60px)}to{transform:translate(70px,60px)}}''')

