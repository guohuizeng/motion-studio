# -*- coding: utf-8 -*-
"""第三批扩展：新增 31-40 十个分类（音频律动 / 图表动画 / 游戏化 / 电商营销 /
天气环境 / 终端代码 / 社交动态 / 地图轨迹 / 手绘线条 / 节日氛围）。"""

def get_items(mk):
    # ============ 31 音频律动 ============
    mk("31-audio", "01-ring-spectrum", "环形频谱", "ring spectrum",
       "音频可视化做成环形，条围绕圆心呼吸伸缩，适合音乐播放页主视觉。",
       "Canvas + requestAnimationFrame",
       '<canvas id="cv" width="340" height="340"></canvas>',
       'canvas{max-width:100%;height:auto}',
       '''const c=document.getElementById('cv'),x=c.getContext('2d');
const N=64;let t=0;
(function loop(){
  t+=0.03;x.clearRect(0,0,340,340);x.save();x.translate(170,170);
  for(let i=0;i<N;i++){
    const a=(i/N)*Math.PI*2;
    const v=0.5+0.5*Math.sin(i*0.55+t*2)*Math.sin(i*0.21-t*1.3);
    const r1=86,r2=r1+8+v*66;
    x.strokeStyle='hsl('+(210+v*80)+',85%,'+(58+v*14)+'%)';
    x.lineWidth=5;x.lineCap='round';x.globalAlpha=.9;
    x.beginPath();x.moveTo(Math.cos(a)*r1,Math.sin(a)*r1);
    x.lineTo(Math.cos(a)*r2,Math.sin(a)*r2);x.stroke();
  }
  x.restore();requestAnimationFrame(loop);})();''')

    mk("31-audio", "02-vinyl-groove", "黑胶律动", "vinyl groove",
       "唱片随节拍轻微摇摆、纹路旋转，播放中的氛围感。",
       "CSS 动画 + transform-origin",
       '<div class="vp"><div class="vinyl"><i></i><i></i><i></i><i></i><b></b></div><div class="arm"></div></div>',
       '''.vp{position:relative;width:220px;height:180px}
.vinyl{position:absolute;left:8px;top:10px;width:160px;height:160px;border-radius:50%;
  background:repeating-radial-gradient(circle,#1b2030 0 3px,#232a3f 3px 5px);
  border:2px solid #39415c;box-shadow:0 8px 24px rgba(0,0,0,.5);
  animation:spin 3.2s linear infinite, sway 1.9s ease-in-out infinite alternate}
.vinyl i{position:absolute;inset:0;border-radius:50%;
  background:conic-gradient(from 0deg,transparent 0 70deg,rgba(255,255,255,.05) 70deg 90deg,transparent 90deg 180deg,rgba(255,255,255,.05) 180deg 200deg,transparent 200deg 290deg,rgba(255,255,255,.05) 290deg 310deg,transparent 310deg)}
.vinyl b{position:absolute;left:50%;top:50%;width:46px;height:46px;margin:-23px;border-radius:50%;
  background:linear-gradient(135deg,#7c8cff,#e879f9);border:4px solid #121622}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes sway{from{translate:0 0}to{translate:0 -5px}}
.arm{position:absolute;right:16px;top:0;width:5px;height:120px;border-radius:4px;
  background:linear-gradient(#8b93ad,#5c647f);transform-origin:top;
  animation:arm 1.9s ease-in-out infinite alternate}
@keyframes arm{from{rotate:14deg}to{rotate:20deg}}''')

    mk("31-audio", "03-beat-pulse", "鼓点脉冲", "beat pulse",
       "圆形随节拍扩张收缩，两拍一个重音，适合播放按钮外圈。",
       "scale 脉冲 + 双环错拍",
       '<div class="bp"><span></span><span></span><button>♪</button></div>',
       '''.bp{position:relative;width:160px;height:160px;display:grid;place-items:center}
.bp span{position:absolute;inset:0;border-radius:50%;border:2px solid #7c8cff;animation:bp 1.15s cubic-bezier(.2,.6,.3,1) infinite}
.bp span:nth-child(2){animation-delay:.575s;border-color:#e879f9}
.bp button{width:76px;height:76px;border-radius:50%;border:0;cursor:pointer;font-size:26px;color:#fff;
  background:linear-gradient(135deg,#7c8cff,#c084fc);
  animation:core 1.15s ease-in-out infinite}
@keyframes bp{from{transform:scale(.55);opacity:.9}to{transform:scale(1.25);opacity:0}}
@keyframes core{0%,100%{transform:scale(1)}12%{transform:scale(1.12)}}''')

    mk("31-audio", "04-voice-ring", "声纹环", "voice ring",
       "说话时中心环随模拟音量变形，录音 / 语音输入状态指示。",
       "JS 随机音量 + border-radius 形变",
       '<div class="vr"></div>',
       '''.vr{width:96px;height:96px;background:linear-gradient(135deg,#22d3ee,#7c8cff);
  animation:vr .9s ease-in-out infinite alternate;box-shadow:0 0 28px rgba(34,211,238,.45)}
@keyframes vr{from{border-radius:58% 42% 55% 45%/55% 48% 52% 45%;transform:scale(.94) rotate(3deg)}
  to{border-radius:45% 55% 48% 52%/42% 58% 45% 55%;transform:scale(1.06) rotate(-3deg)}}''')

    mk("31-audio", "05-rhythm-grid", "律动网格", "rhythm grid",
       "小方块矩阵按行波次明暗，电子音乐封面常用背景。",
       "animation-delay 二维错峰",
       '<div class="rg"></div>',
       '''.rg{display:grid;grid-template-columns:repeat(8,22px);gap:7px}
.rg i{width:22px;height:22px;border-radius:5px;background:#7c8cff;animation:rg 1.4s ease-in-out infinite}
@keyframes rg{0%,100%{opacity:.16;transform:scale(.7)}50%{opacity:1;transform:scale(1)}}''',
       '''const g=document.querySelector('.rg');
for(let r=0;r<5;r++)for(let col=0;col<8;col++){
  const i=document.createElement('i');
  i.style.animationDelay=(r*.14+col*.09)+'s';
  i.style.filter='hue-rotate('+(r*26+col*6)+'deg)';
  g.appendChild(i);
}''')

    mk("31-audio", "06-wave-side", "双声道波", "stereo waves",
       "左右两组细线波相对流动，播放器底部声浪条。",
       "repeating-linear-gradient 平移",
       '<div class="sw"><span></span><span></span></div>',
       '''.sw{width:300px;display:flex;flex-direction:column;gap:10px}
.sw span{height:26px;border-radius:13px;overflow:hidden;background:#1a2030}
.sw span::before{content:"";display:block;height:100%;
  background:repeating-linear-gradient(90deg,#7c8cff 0 3px,transparent 3px 9px);
  animation:swl 1.6s linear infinite}
.sw span:nth-child(2)::before{animation-name:swr;background-color:#22d3ee}
@keyframes swl{to{background-position:90px 0}}
@keyframes swr{from{background-position:90px 0}to{background-position:0 0}}''')

    # ============ 32 图表动画 ============
    mk("32-chart", "01-pie-sweep", "饼图扫描", "pie sweep",
       "饼图按数据比例逐步扫出，中心留白显示合计。",
       "conic-gradient 角度动画（@property）",
       '<div class="pie"><b>87%</b></div>',
       '''@property --p{syntax:'<percentage>';inherits:false;initial-value:0%}
.pie{width:170px;height:170px;border-radius:50%;display:grid;place-items:center;
  background:conic-gradient(#7c8cff var(--p),#232a3f 0);
  animation:piesweep 1.6s cubic-bezier(.3,.7,.3,1) forwards}
.pie b{width:112px;height:112px;border-radius:50%;background:#121622;display:grid;place-items:center;
  font-size:24px;color:#dfe3ff}
@keyframes piesweep{to{--p:87%}}''')

    mk("32-chart", "02-donut-count", "环形计数", "donut counter",
       "环形进度与数字同步增长，任务完成度、达成率展示。",
       "SVG stroke-dashoffset + JS 计数",
       '<div class="dc"><svg viewBox="0 0 120 120"><circle class="bg" cx="60" cy="60" r="50"/><circle class="fg" cx="60" cy="60" r="50"/></svg><b>0</b></div>',
       '''.dc{position:relative;width:160px;height:160px}
.dc svg{width:100%;height:100%;transform:rotate(-90deg)}
.dc circle{fill:none;stroke-width:11;stroke-linecap:round}
.dc .bg{stroke:#232a3f}
.dc .fg{stroke:#34d399;stroke-dasharray:314;stroke-dashoffset:314;animation:dc 1.8s cubic-bezier(.3,.7,.3,1) forwards}
@keyframes dc{to{stroke-dashoffset:75.4}}
.dc b{position:absolute;inset:0;display:grid;place-items:center;font-size:30px;color:#dfe3ff}''',
       '''const b=document.querySelector('.dc b'),T=76,t0=performance.now();
(function tick(n){const p=Math.min(1,(n-t0)/1800);
  b.textContent=Math.round(T*(1-Math.pow(1-p,3)))+'%';
  if(p<1)requestAnimationFrame(tick)})(t0);''')

    mk("32-chart", "03-rank-swap", "排行榜换位", "rank swap",
       "名次变化时两行上下交换位置，比赛 / 销量榜实时感。",
       "FLIP 思路：transform 交换 + 颜色强调",
       '<div class="rk"><div class="row" style="--c:#fbbf24"><i>1</i><b>星尘队</b><s>1280</s></div><div class="row" style="--c:#7c8cff"><i>2</i><b>极光队</b><s>1265</s></div></div>',
       '''.rk{display:flex;flex-direction:column;gap:10px;width:300px}
.row{display:flex;align-items:center;gap:12px;background:#1a2030;border:1px solid #2b3140;
  border-radius:12px;padding:12px 16px;transition:transform .7s cubic-bezier(.6,0,.2,1),border-color .7s}
.row i{width:26px;height:26px;border-radius:50%;background:var(--c);color:#121622;
  display:grid;place-items:center;font-weight:700;font-style:normal}
.row b{flex:1}.row s{text-decoration:none;color:#8b93ad;font-variant-numeric:tabular-nums}
.row.lead{border-color:var(--c)}''',
       '''const rows=[...document.querySelectorAll('.row')];
setInterval(()=>{
  rows.reverse();
  rows[0].classList.add('lead');rows[1].classList.remove('lead');
  rows[0].style.transform='translateY('+(rows[0].offsetTop-rows[1].offsetTop)*-1+'px)';
  // FLIP：交换 DOM 顺序后复位
  const p1=rows[0].parentNode;
  p1.appendChild(rows[0]);
  rows.forEach(r=>r.style.transition='none');document.body.offsetHeight;
  rows.forEach(r=>{r.style.transition='';r.style.transform=''});
},2600);''')

    mk("32-chart", "04-radar-draw", "雷达图描绘", "radar draw",
       "多维能力值蛛网逐层点亮、多边形展开，属性对比页。",
       "SVG polygon + stroke 描绘",
       '<svg class="rd" viewBox="0 0 200 200"><g class="web"></g><polygon class="val" points="100,40 152,80 134,150 66,150 48,80"/><g class="pts"></g></svg>',
       '''.rd{width:220px;height:220px}
.rd .web line{stroke:#2b3140}
.rd .web polygon{fill:none;stroke:#2b3140}
.rd .val{fill:rgba(124,140,255,.22);stroke:#7c8cff;stroke-width:2.5;
  stroke-dasharray:660;stroke-dashoffset:660;animation:rdd 1.6s .3s ease forwards}
@keyframes rdd{to{stroke-dashoffset:0}}
.rd .pts circle{fill:#e879f9;opacity:0;animation:rdp .4s ease forwards}
@keyframes rdp{to{opacity:1;r:5}}''',
       '''const svg=document.querySelector('.rd'),web=svg.querySelector('.web'),pts=svg.querySelector('.pts');
const cx=100,cy=100,R=66,N=5;
for(let ring=1;ring<=3;ring++){const p=[];
  for(let i=0;i<N;i++){const a=Math.PI*2*i/N-Math.PI/2;
    p.push((cx+Math.cos(a)*R*ring/3)+','+(cy+Math.sin(a)*R*ring/3))}
  const pg=document.createElementNS('http://www.w3.org/2000/svg','polygon');
  pg.setAttribute('points',p.join(' '));web.appendChild(pg);
  const ln=document.createElementNS('http://www.w3.org/2000/svg','line');
  ln.setAttribute('x1',cx);ln.setAttribute('y1',cy);
  const a=Math.PI*2*0-Math.PI/2;ln.setAttribute('x2',cx+Math.cos(a)*R);ln.setAttribute('y2',cy+Math.sin(a)*R);
  web.appendChild(ln);}
[[100,40],[152,80],[134,150],[66,150],[48,80]].forEach((p,i)=>{
  const c=document.createElementNS('http://www.w3.org/2000/svg','circle');
  c.setAttribute('cx',p[0]);c.setAttribute('cy',p[1]);c.setAttribute('r',5);
  c.style.animationDelay=(.3+i*.16)+'s';pts.appendChild(c);});''')

    mk("32-chart", "05-funnel-fill", "漏斗填充", "funnel fill",
       "各层数据依次亮起并标注百分比，转化流程展示。",
       "clip-path 阶梯 + 依次动画",
       '<div class="fu"><div style="--w:100%;--d:0s"><b>访问 100%</b></div><div style="--w:72%;--d:.4s"><b>加购 72%</b></div><div style="--w:48%;--d:.8s"><b>下单 48%</b></div><div style="--w:26%;--d:1.2s"><b>复购 26%</b></div></div>',
       '''.fu{display:flex;flex-direction:column;gap:8px;width:300px;align-items:center}
.fu div{width:var(--w);padding:11px 0;text-align:center;border-radius:9px;color:#121622;font-weight:700;
  background:linear-gradient(90deg,#7c8cff,#22d3ee);
  clip-path:inset(0 100% 0 0);animation:fuf .8s var(--d) cubic-bezier(.3,.7,.3,1) forwards}
.fu div:nth-child(2){filter:hue-rotate(30deg)}.fu div:nth-child(3){filter:hue-rotate(60deg)}.fu div:nth-child(4){filter:hue-rotate(90deg)}
@keyframes fuf{to{clip-path:inset(0 0 0 0)}}''')

    mk("32-chart", "06-spark-pulse", "迷你趋势线", "sparkline pulse",
       "股票卡片里的小走势线：描绘 + 末端点脉冲。",
       "SVG polyline 描绘 + 圆点 pulse",
       '<svg class="sp" viewBox="0 0 220 80"><polyline points="0,62 26,54 52,58 78,40 104,46 130,26 156,34 182,16 208,22"/><circle cx="208" cy="22" r="5"/></svg>',
       '''.sp{width:260px;height:95px;background:#1a2030;border:1px solid #2b3140;border-radius:12px;padding:8px}
.sp polyline{fill:none;stroke:#4ade80;stroke-width:2.5;stroke-linecap:round;
  stroke-dasharray:420;stroke-dashoffset:420;animation:spl 1.5s ease forwards}
@keyframes spl{to{stroke-dashoffset:0}}
.sp circle{fill:#4ade80;animation:spp 1.2s 1.4s ease infinite}
@keyframes spp{0%{r:4}50%{r:6.5}100%{r:4}}''')

    mk("32-chart", "07-bar-race", "柱状条竞赛", "bar race",
       "多根柱子不同速度生长并错峰到目标值，数据对比页。",
       "width 过渡 + 错峰 delay",
       '<div class="br"><div style="--w:88%;--d:.1s"><b>华东</b></div><div style="--w:66%;--d:.3s"><b>华南</b></div><div style="--w:74%;--d:.5s"><b>华北</b></div><div style="--w:40%;--d:.7s"><b>西部</b></div></div>',
       '''.br{display:flex;flex-direction:column;gap:12px;width:300px}
.br div{height:30px;border-radius:8px;background:#1a2030;position:relative;overflow:hidden}
.br div::before{content:"";position:absolute;inset:0;width:var(--w);border-radius:8px;
  background:linear-gradient(90deg,#7c8cff,#c084fc);
  transform:scaleX(0);transform-origin:left;animation:brg 1.3s var(--d) cubic-bezier(.3,.7,.3,1) forwards}
.br b{position:absolute;left:10px;top:50%;translate:0 -50%;font-size:12px;color:#dfe3ff;z-index:1}
@keyframes brg{to{transform:scaleX(1)}}''')

    mk("32-chart", "08-candle-flicker", "K 线生长", "candle growth",
       "K 线逐根浮现并轻微浮动，行情 / 金融数据页氛围。",
       "依次 scaleY + 尾部浮动",
       '<div class="ck"></div>',
       '''.ck{display:flex;align-items:flex-end;gap:7px;height:150px;padding:10px 14px;
  background:#1a2030;border:1px solid #2b3140;border-radius:12px}
.ck i{width:16px;border-radius:3px;transform:scaleY(0);transform-origin:bottom;
  animation:ckg .5s var(--d) ease forwards,ckf 2.6s var(--d) ease-in-out infinite alternate}
.ck i.up{background:#e05656}.ck i.dn{background:#22b787}
@keyframes ckg{to{transform:scaleY(1)}}
@keyframes ckf{to{translate:0 -3px}}''',
       '''const box=document.querySelector('.ck');
const data=[[52,1],[70,-1],[44,1],[88,1],[60,-1],[100,1],[74,-1],[96,1],[58,-1],[110,1],[80,-1],[118,1]];
data.forEach(([h,up],i)=>{const s=document.createElement('i');
  s.className=up>0?'up':'dn';s.style.height=h+'px';
  s.style.setProperty('--d',(i*.12)+'s');box.appendChild(s);});''')

    # ============ 33 游戏化 ============
    mk("33-game", "01-xp-fill", "经验条填充", "xp bar fill",
       "经验条分格逐格点亮并溢出微光，升级体系必备。",
       "分段格 + 发光扫过",
       '<div class="xp"><div class="fill"></div><span>LV.7 · 62%</span></div>',
       '''.xp{position:relative;width:300px;height:30px;border-radius:15px;background:#1a2030;
  border:1px solid #3a4158;overflow:hidden}
.xp .fill{position:absolute;inset:3px;width:0;border-radius:12px;
  background:linear-gradient(90deg,#22d3ee,#7c8cff);animation:xpf 1.8s cubic-bezier(.3,.7,.3,1) forwards}
.xp .fill::after{content:"";position:absolute;inset:0;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.5),transparent);
  animation:xps 1.2s .4s linear infinite}
.xp span{position:absolute;inset:0;display:grid;place-items:center;font-size:12px;font-weight:700;color:#eef1ff;z-index:1;text-shadow:0 1px 3px rgba(0,0,0,.6)}
@keyframes xpf{to{width:62%}}
@keyframes xps{from{transform:translateX(-100%)}to{transform:translateX(100%)}}''')

    mk("33-game", "02-badge-pop", "成就徽章弹出", "badge pop",
       "达成成就时徽章带回弹弹出、光环扩散，奖励时刻。",
       "keyframes 回弹 + 环扩散",
       '<div class="bdp"><div class="badge">🏆</div><b>成就解锁</b><s>连续签到 7 天</s></div>',
       '''.bdp{text-align:center}
.badge{width:92px;height:92px;margin:0 auto 12px;border-radius:50%;display:grid;place-items:center;font-size:42px;
  background:linear-gradient(135deg,#fbbf24,#f59e0b);box-shadow:0 0 0 6px rgba(251,191,36,.18);
  animation:bdp 1s cubic-bezier(.2,1.6,.35,1) both}
@keyframes bdp{from{transform:scale(0) rotate(-30deg)}to{transform:scale(1) rotate(0)}}
.bdp b{display:block;font-size:17px;color:#ffe9a8}
.bdp s{text-decoration:none;font-size:12.5px;color:#8b93ad}
.badge::after{content:"";position:absolute;left:0;top:0;width:92px;height:92px;border-radius:50%;
  border:2px solid #fbbf24;animation:ring 1.6s .5s ease-out infinite}
.badge{position:relative}
@keyframes ring{from{transform:scale(1);opacity:1}to{transform:scale(1.7);opacity:0}}''')

    mk("33-game", "03-hp-bar", "血条抖动", "hp bar shake",
       "血量下降时血条红闪 + 容器抖动，战斗反馈。",
       "width 过渡 + shake + 危险色",
       '<div class="hpw"><div class="hp" style="--hp:28%"></div><span>HP 28/100</span></div>',
       '''.hpw{position:relative;width:300px;height:34px;border-radius:10px;background:#1a2030;
  border:2px solid #3a4158;overflow:hidden;animation:hps .5s .8s}
.hp{position:absolute;inset:3px auto 3px 3px;width:0;border-radius:7px;
  background:linear-gradient(90deg,#34d399,#a3e635);
  transition:width .9s cubic-bezier(.3,.7,.3,1),background .4s;
  animation:hpd .8s 1s forwards}
.hp span{position:absolute;inset:0;display:grid;place-items:center;font-size:12px;font-weight:700;color:#08110c}
.hpw span{position:absolute;inset:0;display:grid;place-items:center;font-size:12.5px;font-weight:700;color:#eef1ff;z-index:1}
@keyframes hpd{to{width:var(--hp);background:linear-gradient(90deg,#f87171,#fb923c)}}
@keyframes hps{0%,100%{translate:0}20%{translate:-5px}40%{translate:5px}60%{translate:-3px}80%{translate:3px}}''')

    mk("33-game", "04-combo-count", "连击计数", "combo counter",
       "连击数字逐级放大弹跳并变色，音游 / 动作游戏反馈。",
       "JS 计数 + scale 弹跳 + 色阶",
       '<div class="cb"><b>0</b><span>COMBO</span></div>',
       '''.cb{text-align:center;font-variant-numeric:tabular-nums}
.cb b{display:block;font-size:56px;font-weight:800;color:#7c8cff;line-height:1}
.cb span{font-size:13px;letter-spacing:.4em;color:#8b93ad}''',
       '''const b=document.querySelector('.cb b');let n=0;
const colors=['#7c8cff','#22d3ee','#34d399','#fbbf24','#fb7185','#e879f9'];
setInterval(()=>{n++;b.textContent=n;
  b.style.color=colors[Math.min(Math.floor(n/5),colors.length-1)];
  b.animate([{transform:'scale(1.45)'},{transform:'scale(1)'}],{duration:240,easing:'cubic-bezier(.2,1.6,.4,1)'});
},420);''')

    mk("33-game", "05-gacha-flip", "扭蛋翻开", "gacha reveal",
       "卡牌从扭蛋状态翻转为结果卡，抽卡 / 盲盒时刻。",
       "3D rotateY 翻转 + 光效",
       '<div class="gc"><div class="inner"><div class="face q">?</div><div class="face a">★<br><small>SSR 星辉之剑</small></div></div></div>',
       '''.gc{perspective:900px;cursor:pointer}
.gc .inner{position:relative;width:170px;height:230px;transform-style:preserve-3d;transition:transform .8s cubic-bezier(.3,.7,.3,1)}
.gc.flip .inner{transform:rotateY(180deg)}
.face{position:absolute;inset:0;border-radius:14px;display:grid;place-items:center;backface-visibility:hidden}
.face.q{font-size:64px;font-weight:800;color:#5b6478;background:repeating-linear-gradient(45deg,#1a2030 0 12px,#161b28 12px 24px);border:2px dashed #3a4158}
.face.a{transform:rotateY(180deg);background:linear-gradient(160deg,#2b2440,#1a2030);
  border:2px solid #e879f9;box-shadow:0 0 34px rgba(232,121,249,.4);
  font-size:40px;color:#ffe9a8;text-align:center;line-height:1.3}
.face.a small{font-size:14px;color:#e7eaf2}''',
       '''document.querySelector('.gc').addEventListener('click',function(){this.classList.toggle('flip')});''')

    mk("33-game", "06-quest-strike", "任务划线", "quest strike",
       "完成任务逐条划线打勾，清单式成就感。",
       "JS 依次触发 + line-through 动画",
       '<div class="qk"><label><input type="checkbox" checked>收集 10 个星星</label><label><input type="checkbox" checked>击败森林守护者</label><label><input type="checkbox">解锁隐藏洞穴</label></div>',
       '''.qk{display:flex;flex-direction:column;gap:12px;font-size:15px}
.qk label{display:flex;align-items:center;gap:11px;cursor:pointer;color:#e7eaf2}
.qk input{appearance:none;width:22px;height:22px;border-radius:7px;border:2px solid #3a4a6b;cursor:pointer;position:relative;transition:.25s}
.qk input:checked{background:#34d399;border-color:#34d399}
.qk input:checked::after{content:"✓";position:absolute;inset:0;display:grid;place-items:center;color:#0b1f16;font-weight:800;font-size:14px}
.qk label:has(input:checked){color:#6f778c;animation:qk .4s}
@keyframes qk{from{transform:translateX(0)}30%{transform:translateX(3px)}60%{transform:translateX(-2px)}}''')

    mk("33-game", "07-coin-fly", "金币飞入", "coin fly",
       "点击领取后金币沿弧线飞向余额，奖励收集反馈。",
       "JS 生成 + WAAPI 弧线运动",
       '<div class="cf"><button id="cfb">领取奖励 🪙</button><div class="wallet">💰 <b id="cfn">0</b></div></div>',
       '''.cf{position:relative;text-align:center}
.cf button{padding:14px 30px;border-radius:12px;border:0;cursor:pointer;font-size:15px;font-weight:700;color:#121622;background:linear-gradient(135deg,#fbbf24,#f59e0b)}
.wallet{margin-top:26px;font-size:20px;color:#ffe9a8;font-variant-numeric:tabular-nums}
.coin{position:fixed;width:26px;height:26px;border-radius:50%;z-index:9;
  background:radial-gradient(circle at 35% 35%,#ffe08a,#f59e0b 70%);border:2px solid #b45309;pointer-events:none}''',
       '''const btn=document.getElementById('cfb'),num=document.getElementById('cfn');
let total=0;
btn.addEventListener('click',e=>{
  const r=btn.getBoundingClientRect(),t=num.getBoundingClientRect();
  for(let i=0;i<6;i++){setTimeout(()=>{
    const c=document.createElement('div');c.className='coin';
    c.style.left=r.left+r.width/2-13+'px';c.style.top=r.top+'px';document.body.appendChild(c);
    const dx=t.left+t.width/2-(r.left+r.width/2),dy=t.top-r.top;
    c.animate([
      {transform:'translate(0,0) scale(1)'},
      {transform:'translate('+dx*.5+'px,'+(dy-90)+'px) scale(1.15)',offset:.55},
      {transform:'translate('+dx+'px,'+dy+'px) scale(.4)',opacity:.3}
    ],{duration:700,easing:'cubic-bezier(.3,.6,.4,1)'}).onfinish=()=>{c.remove();num.textContent=++total};
  },i*90)};});''')

    mk("33-game", "08-level-burst", "升级爆发", "level up burst",
       "升级瞬间光环扩散 + 粒子迸发 + 文字弹出，里程碑时刻。",
       "keyframes 组合 + JS 粒子",
       '<div class="lv"><div class="core">LV UP</div></div>',
       '''.lv{position:relative;width:240px;height:240px;display:grid;place-items:center}
.lv .core{padding:16px 34px;border-radius:999px;font-size:24px;font-weight:800;letter-spacing:.1em;color:#fff;
  background:linear-gradient(135deg,#7c8cff,#e879f9);animation:lvc 2.4s ease infinite}
@keyframes lvc{0%,100%{transform:scale(1)}10%{transform:scale(1.15)}}
.lv .core::before,.lv .core::after{content:"";position:absolute;inset:0;border-radius:999px;
  border:2px solid #7c8cff;animation:lvr 2.4s ease-out infinite}
.lv .core::after{animation-delay:1.2s;border-color:#e879f9}
@keyframes lvr{from{transform:scale(1);opacity:1}to{transform:scale(1.8);opacity:0}}
.spark{position:absolute;width:6px;height:6px;border-radius:50%;pointer-events:none}''',
       '''const lv=document.querySelector('.lv');
setInterval(()=>{
  for(let i=0;i<10;i++){const s=document.createElement('div');s.className='spark';
    s.style.background=['#7c8cff','#e879f9','#22d3ee','#fbbf24'][i%4];
    lv.appendChild(s);
    const a=Math.PI*2*Math.random(),d=60+Math.random()*70;
    s.animate([{transform:'translate(0,0) scale(1)',opacity:1},
      {transform:'translate('+Math.cos(a)*d+'px,'+Math.sin(a)*d+'px) scale(0)',opacity:0}],
      {duration:900+Math.random()*400,easing:'cubic-bezier(.2,.7,.4,1)'}).onfinish=()=>s.remove();}
},2400);''')

    # ============ 34 电商营销 ============
    mk("34-commerce", "01-price-flash", "价格闪降", "price flash",
       "价格数字翻牌闪降并盖章「限时」，促销氛围。",
       "数字翻滚 + 斜章",
       '<div class="pf"><s>￥299</s><b id="pfn">￥299</b><i>限时</i></div>',
       '''.pf{position:relative;text-align:center}
.pf s{font-size:15px;color:#6f778c}
.pf b{display:block;font-size:44px;color:#fb7185;font-variant-numeric:tabular-nums;animation:pfp .7s .5s cubic-bezier(.2,1.4,.4,1) both}
@keyframes pfp{from{transform:scale(1.6);opacity:0;filter:blur(6px)}to{transform:scale(1);opacity:1;filter:none}}
.pf i{position:absolute;right:-34px;top:-14px;padding:5px 12px;font-size:13px;font-style:normal;font-weight:700;
  color:#fff;background:#fb7185;transform:rotate(12deg);border-radius:6px;animation:pfi .4s 1s both}
@keyframes pfi{from{transform:rotate(12deg) scale(0)}to{transform:rotate(12deg) scale(1)}}''',
       '''const b=document.getElementById('pfn');
setTimeout(()=>{b.animate([{opacity:1},{opacity:.2,offset:.5},{opacity:1}],{duration:320,iterations:2});
  b.textContent='￥199';},900);''')

    mk("34-commerce", "02-coupon-tear", "优惠券撕开", "coupon tear",
       "点击撕开虚线取走优惠码，领券交互仪式感。",
       "两半位移 + 虚线锯齿",
       '<div class="cp2"><div class="half L"><b>￥50</b><small>满 299 可用</small></div><div class="half R"><b>带走</b><small>AU299-50</small></div></div>',
       '''.cp2{position:relative;width:320px;height:110px;cursor:pointer;display:flex;filter:drop-shadow(0 8px 20px rgba(0,0,0,.4))}
.half{flex:1;background:linear-gradient(135deg,#2b3348,#232b3e);border:1px solid #3a4158;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;transition:transform .6s cubic-bezier(.6,0,.3,1)}
.half b{font-size:30px;color:#ffe9a8}.half small{font-size:11px;color:#8b93ad}
.half.L{border-radius:12px 0 0 12px;border-right:2px dashed #4a5270}
.half.R{border-radius:0 12px 12px 0;border-left:2px dashed #4a5270}
.cp2.tear .L{transform:translateX(-14px) rotate(-3deg)}
.cp2.tear .R{transform:translateX(14px) rotate(3deg);background:linear-gradient(135deg,#3b2f4d,#2b2440)}''',
       '''document.querySelector('.cp2').addEventListener('click',function(){this.classList.toggle('tear')});''')

    mk("34-commerce", "03-flash-countdown", "秒杀倒计时", "flash countdown",
       " HH:MM:SS 翻牌倒计时，数字变化时上下翻页。",
       "JS 翻牌 + 3D flip",
       '<div class="fc"><div class="u" data-u="h"><b>01</b></div>:<div class="u" data-u="m"><b>04</b></div>:<div class="u" data-u="s"><b>59</b></div></div>',
       '''.fc{display:flex;align-items:center;gap:6px;font-size:26px;font-weight:800;color:#ffe9a8}
.fc .u{perspective:300px}
.fc .u b{display:block;width:58px;padding:10px 0;text-align:center;border-radius:9px;
  background:linear-gradient(#2b3348,#1e2434);border:1px solid #3a4158;transform-style:preserve-3d}
.fc .u b.roll{animation:fcr .5s ease}
@keyframes fcr{from{transform:rotateX(90deg);opacity:0}to{transform:rotateX(0);opacity:1}}''',
       '''const boxes={h:document.querySelector('[data-u=h] b'),m:document.querySelector('[data-u=m] b'),s:document.querySelector('[data-u=s] b')};
let t=1*3600+4*60+59;
const pad=n=>String(n).padStart(2,'0');
setInterval(()=>{t=t>0?t-1:2*3600+45*60+9;
  const v={h:pad(Math.floor(t/3600)),m:pad(Math.floor(t%3600/60)),s:pad(t%60)};
  for(const k in v){if(boxes[k].textContent!==v[k]){
    boxes[k].classList.remove('roll');void boxes[k].offsetWidth;
    boxes[k].textContent=v[k];boxes[k].classList.add('roll');}}},1000);''')

    mk("34-commerce", "04-cart-fly", "加入购物车", "cart fly",
       "点击购买后商品缩略图抛物线飞入购物车图标。",
       "WAPI 抛物线 + 徽标 +1",
       '<div class="cfw"><div class="goods"></div><button id="cfwb">加入购物车</button><div class="cart">🛒<i id="cfwn">0</i></div></div>',
       '''.cfw{position:relative;width:320px;display:flex;align-items:center;gap:16px}
.goods{width:64px;height:64px;border-radius:12px;background:linear-gradient(135deg,#7c8cff,#c084fc);
  box-shadow:0 6px 18px rgba(124,140,255,.4)}
.cfw button{flex:1;padding:14px;border-radius:12px;border:0;cursor:pointer;font-weight:700;color:#fff;
  background:linear-gradient(135deg,#fb7185,#e11d48)}
.cart{position:relative;font-size:28px}
.cart i{position:absolute;right:-8px;top:-8px;min-width:22px;height:22px;padding:0 5px;border-radius:11px;
  background:#fb7185;color:#fff;font-size:12px;font-style:normal;display:grid;place-items:center;font-weight:700}
.fly{position:fixed;width:26px;height:26px;border-radius:7px;z-index:9;pointer-events:none;
  background:linear-gradient(135deg,#7c8cff,#c084fc)}''',
       '''const btn=document.getElementById('cfwb'),g=document.querySelector('.goods'),badge=document.getElementById('cfwn');
let n=0;
btn.addEventListener('click',()=>{
  const a=g.getBoundingClientRect(),b=badge.getBoundingClientRect();
  const f=document.createElement('div');f.className='fly';
  f.style.left=a.left+19+'px';f.style.top=a.top+19+'px';document.body.appendChild(f);
  const dx=b.left-a.left-19,dy=b.top-a.top-19;
  f.animate([{transform:'translate(0,0) scale(1)',opacity:1},
    {transform:'translate('+dx*.5+'px,'+(dy-80)+'px) scale(.8)',offset:.55},
    {transform:'translate('+dx+'px,'+dy+'px) scale(.3)',opacity:.4}],
    {duration:650,easing:'cubic-bezier(.4,.1,.6,1)'}).onfinish=()=>{
      f.remove();badge.textContent=++n;
      badge.animate([{transform:'scale(1.6)'},{transform:'scale(1)'}],{duration:250});};});''')

    mk("34-commerce", "05-redpacket-open", "红包拆开", "redpacket open",
       "点击红包封盖弹开露出金额，节日营销名场面。",
       "3D 翻盖 + 金额弹出",
       '<div class="rp"><div class="lid"></div><div class="amt">￥<b>8.88</b></div><button class="open">拆红包</button></div>',
       '''.rp{position:relative;width:190px;height:240px;border-radius:16px;overflow:hidden;
  background:linear-gradient(#d63031,#a41313);box-shadow:0 14px 34px rgba(214,48,49,.35);text-align:center}
.rp .lid{position:absolute;inset:0 0 55% 0;background:linear-gradient(#e74c3c,#c0392b);
  transform-origin:top;transition:transform .7s cubic-bezier(.6,0,.3,1);z-index:2}
.rp .lid::after{content:"福";position:absolute;left:50%;bottom:-24px;translate:-50%;width:48px;height:48px;
  border-radius:50%;background:#f9ca24;color:#a41313;font-size:24px;font-weight:800;display:grid;place-items:center}
.rp.open .lid{transform:rotateX(165deg)}
.amt{position:absolute;left:0;right:0;top:40%;font-size:20px;color:#ffe9a8;font-weight:800;
  opacity:0;transform:translateY(26px) scale(.7);transition:.55s .35s cubic-bezier(.2,1.4,.4,1)}
.rp.open .amt{opacity:1;transform:translateY(0) scale(1)}
.open{position:absolute;left:50%;bottom:18px;translate:-50%;padding:9px 22px;border-radius:999px;border:0;cursor:pointer;
  background:#f9ca24;color:#a41313;font-weight:800;transition:.3s;z-index:3}
.rp.open .open{opacity:0;pointer-events:none}''',
       '''document.querySelector('.open').addEventListener('click',()=>document.querySelector('.rp').classList.add('open'));''')

    mk("34-commerce", "06-stock-urgency", "库存告急", "stock urgency",
       "库存条快速消耗 + 「仅剩 N 件」红色脉冲，紧迫感。",
       "width 动画 + 文字脉冲",
       '<div class="su"><div class="bar"><i></i></div><b>仅剩 7 件</b></div>',
       '''.su{width:280px}
.su .bar{height:12px;border-radius:6px;background:#1a2030;border:1px solid #3a4158;overflow:hidden}
.su .bar i{display:block;height:100%;width:8%;border-radius:6px;
  background:linear-gradient(90deg,#fb7185,#f97316);animation:su 2.6s cubic-bezier(.4,0,.6,1) infinite}
@keyframes su{0%{width:8%}55%{width:64%}70%{width:60%}100%{width:8%}}
.su b{display:block;margin-top:10px;font-size:13.5px;color:#fb7185;animation:sup 1s ease infinite}
@keyframes sup{0%,100%{opacity:1}50%{opacity:.45}}''')

    mk("34-commerce", "07-buy-shine", "购买高光扫过", "buy shine",
       "购买按钮每 3 秒一道高光扫过，暗示可点击。",
       "渐变高光平移",
       '<button class="bs">立即抢购</button>',
       '''.bs{position:relative;overflow:hidden;width:240px;padding:16px;border:0;border-radius:13px;cursor:pointer;
  font-size:16.5px;font-weight:800;color:#fff;background:linear-gradient(135deg,#f43f5e,#be123c)}
.bs::after{content:"";position:absolute;top:0;bottom:0;width:52px;transform:skewX(-22deg);
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.5),transparent);
  animation:bss 3s ease-in-out infinite}
@keyframes bss{0%,55%{left:-70px}75%,100%{left:110%}}
.bs:active{transform:scale(.97)}''')

    mk("34-commerce", "08-group-team", "拼团进度", "group team",
       "还差 1 人成团的头像队列 + 缺口呼吸提示，社交裂变。",
       "头像堆叠 + 虚位呼吸",
       '<div class="gt"><div class="av" style="background:#7c8cff">A</div><div class="av" style="background:#22d3ee">B</div><div class="av gap">?</div><b>仅差 1 人成团</b></div>',
       '''.gt{display:flex;align-items:center;gap:0}
.gt .av{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-weight:800;color:#fff;
  border:3px solid #121622;margin-left:-10px}
.gt .av:first-child{margin-left:0}
.gt .av.gap{background:#1a2030;border:3px dashed #fb7185;color:#fb7185;font-size:22px;
  animation:gtg 1.4s ease-in-out infinite}
.gt b{margin-left:14px;font-size:13.5px;color:#fb7185}
@keyframes gtg{0%,100%{transform:scale(1);box-shadow:0 0 0 0 rgba(251,113,133,.5)}
  50%{transform:scale(1.07);box-shadow:0 0 0 7px rgba(251,113,133,0)}}''')

    # ============ 35 天气环境 ============
    mk("35-weather", "01-rain-streak", "暴雨斜织", "rain streaks",
       "密集雨丝斜向坠落带速度线，暴雨氛围（区别于玻璃雨滴）。",
       "Canvas 线段雨",
       '<canvas id="rc" width="340" height="200" style="width:100%;max-width:340px"></canvas>',
       'canvas{display:block;border-radius:12px;background:#0d1420}',
       '''const c=document.getElementById('rc'),x=c.getContext('2d');
const drops=Array.from({length:90},()=>({x:Math.random()*340,y:Math.random()*200,l:9+Math.random()*13,v:7+Math.random()*6}));
(function loop(){x.clearRect(0,0,340,200);
  x.strokeStyle='rgba(140,180,255,.5)';x.lineWidth=1.4;x.lineCap='round';
  drops.forEach(d=>{x.beginPath();x.moveTo(d.x,d.y);x.lineTo(d.x-d.l*.28,d.y+d.l);x.stroke();
    d.y+=d.v;d.x-=d.v*.28;if(d.y>210){d.y=-18;d.x=Math.random()*360}});
  requestAnimationFrame(loop);})();''')

    mk("35-weather", "02-lightning", "闪电风暴", "lightning storm",
       "随机间隔整屏闪白 + 分叉闪电轮廓，雷雨夜氛围。",
       "Canvas 分叉折线 + 闪屏",
       '<canvas id="lc" width="340" height="200" style="width:100%;max-width:340px"></canvas>',
       'canvas{display:block;border-radius:12px;background:#0a0f1a}',
       '''const c=document.getElementById('lc'),x=c.getContext('2d');
let flash=0,bolt=null,next=1200;
function makeBolt(){const pts=[[80+Math.random()*180,0]];let px=pts[0][0],py=0;
  while(py<200){py+=12+Math.random()*22;px+=(Math.random()-.5)*46;pts.push([px,py])}
  return pts}
(function loop(t){requestAnimationFrame(loop);
  x.clearRect(0,0,340,200);
  if(!bolt&&t>next){bolt=makeBolt();flash=1}
  if(bolt){x.strokeStyle='rgba(190,210,255,.9)';x.lineWidth=2.2;x.shadowColor='#9db8ff';x.shadowBlur=12;
    x.beginPath();bolt.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();
    if(flash>0){x.fillStyle='rgba(150,180,255,'+(flash*.12)+')';x.fillRect(0,0,340,200);flash-=.06}
    else if(flash<=0){bolt=null;next=t+1500+Math.random()*2500}}
})(0);''')

    mk("35-weather", "03-clouds-drift", "云层漂移", "clouds drift",
       "多层云朵不同速度横向漂移，视差感天空。",
       "纯 CSS 多层 keyframes",
       '<div class="sky"><i></i><i></i><i></i><b class="sun"></b></div>',
       '''.sky{position:relative;width:320px;height:190px;border-radius:12px;overflow:hidden;
  background:linear-gradient(#16203a,#1d2c4e)}
.sun{position:absolute;right:44px;top:30px;width:52px;height:52px;border-radius:50%;
  background:#ffd166;box-shadow:0 0 34px rgba(255,209,102,.55);animation:sung 5s ease-in-out infinite alternate}
@keyframes sung{to{box-shadow:0 0 52px rgba(255,209,102,.85)}}
.sky i{position:absolute;width:110px;height:34px;border-radius:20px;background:rgba(190,205,235,.22);
  animation:cl linear infinite}
.sky i::before,.sky i::after{content:"";position:absolute;border-radius:50%;background:inherit}
.sky i::before{width:44px;height:44px;left:16px;top:-20px}
.sky i::after{width:30px;height:30px;left:56px;top:-13px}
.sky i:nth-child(1){top:34px;animation-duration:14s}
.sky i:nth-child(2){top:78px;transform:scale(.72);opacity:.7;animation-duration:20s;animation-delay:-8s}
.sky i:nth-child(3){top:118px;transform:scale(1.25);opacity:.5;animation-duration:26s;animation-delay:-16s}
@keyframes cl{from{left:-130px}to{left:340px}}''')

    mk("35-weather", "04-sun-rays", "阳光光束", "sun rays",
       "太阳旋转放射光束缓缓扫过，明亮温暖的氛围背景。",
       "conic-gradient 旋转",
       '<div class="sr"><div class="rays"></div><div class="core"></div></div>',
       '''.sr{position:relative;width:220px;height:220px}
.rays{position:absolute;inset:0;border-radius:50%;
  background:repeating-conic-gradient(rgba(255,209,102,.24) 0 9deg,transparent 9deg 24deg);
  animation:srr 22s linear infinite;mask:radial-gradient(circle,transparent 30%,#000 31%)}
.core{position:absolute;left:50%;top:50%;width:74px;height:74px;margin:-37px;border-radius:50%;
  background:radial-gradient(circle at 36% 34%,#ffe9a8,#ffd166 60%,#f59e0b);
  box-shadow:0 0 44px rgba(255,209,102,.6);animation:src 3.4s ease-in-out infinite alternate}
@keyframes srr{to{transform:rotate(360deg)}}
@keyframes src{to{box-shadow:0 0 66px rgba(255,209,102,.85)}}''')

    mk("35-weather", "05-heat-shimmer", "热浪扭曲", "heat shimmer",
       "地平线上方空气扭曲波动，夏日正午的焦灼感。",
       "SVG turbulence 位移",
       '<svg class="hs" viewBox="0 0 320 160"><rect width="320" height="160" fill="#1d2a3f"/><circle cx="240" cy="46" r="30" fill="#ffd166" opacity=".9"/><g filter="url(#hm)"><rect x="0" y="105" width="320" height="55" fill="#2b3148"/><rect x="30" y="72" width="60" height="40" fill="#3a4664"/><rect x="200" y="60" width="80" height="52" fill="#3a4664"/></g><filter id="hm"><feTurbulence type="fractalNoise" baseFrequency="0.02 0.16" numOctaves="2" result="n"><animate attributeName="baseFrequency" values="0.02 0.16;0.024 0.2;0.02 0.16" dur="4s" repeatCount="indefinite"/></feTurbulence><feDisplacementMap in="SourceGraphic" in2="n" scale="9"/></filter></svg>',
       '.hs{width:340px;border-radius:12px;display:block}',
       '')

    mk("35-weather", "06-fog-layers", "雾层流动", "fog layers",
       "多层半透明雾带错速平移，清晨山谷的静谧。",
       "大圆角椭圆 + keyframes",
       '<div class="fg2"><i></i><i></i><i></i><b></b></div>',
       '''.fg2{position:relative;width:320px;height:190px;border-radius:12px;overflow:hidden;
  background:linear-gradient(#141c30,#1c2438)}
.fg2 b{position:absolute;bottom:0;left:0;right:0;height:70px;
  background:linear-gradient(#1a2334,#232d44);clip-path:polygon(0 40%,12% 18%,26% 42%,42% 10%,58% 38%,74% 16%,88% 40%,100% 24%,100% 100%,0 100%)}
.fg2 i{position:absolute;width:180%;height:46px;border-radius:50%;
  background:rgba(196,208,235,.13);filter:blur(6px);animation:fgl linear infinite}
.fg2 i:nth-child(1){bottom:52px;animation-duration:16s}
.fg2 i:nth-child(2){bottom:26px;height:56px;opacity:.8;animation-duration:22s;animation-delay:-9s}
.fg2 i:nth-child(3){bottom:76px;height:36px;opacity:.6;animation-duration:28s;animation-delay:-18s}
@keyframes fgl{from{left:0}to{left:-180%}}''')

    mk("35-weather", "07-wind-grass", "风吹草动", "wind grass",
       "一排草叶按风势周期性倒伏回弹，自然场景点缀。",
       "rotate 错峰 + 缓动",
       '<div class="wg"></div>',
       '''.wg{display:flex;align-items:flex-end;gap:9px;height:110px;padding:0 10px}
.wg i{width:7px;border-radius:4px 4px 0 0;background:linear-gradient(#4ade80,#166534);
  transform-origin:bottom;animation:wgs 2.6s ease-in-out infinite}
@keyframes wgs{0%,100%{transform:rotate(0)}40%{transform:rotate(17deg)}65%{transform:rotate(-4deg)}}''',
       '''const box=document.querySelector('.wg');
for(let i=0;i<16;i++){const s=document.createElement('i');
  s.style.height=(38+Math.sin(i*1.1)*16+Math.random()*10)+'px';
  s.style.animationDelay=(i*.12)+'s';
  s.style.filter='hue-rotate('+(i*5)+'deg)';
  box.appendChild(s);}''')

    mk("35-weather", "08-aurora-ribbon", "彩带气辉", "aurora ribbon",
       "多条彩色光带纵向波动，区别于面状极光的丝带感。",
       "CSS 渐变带 + rotate 波动",
       '<div class="ar"><i></i><i></i><i></i></div>',
       '''.ar{position:relative;width:320px;height:190px;border-radius:12px;overflow:hidden;background:#0a0f1e}
.ar i{position:absolute;left:-20%;width:140%;height:34px;filter:blur(11px);opacity:.75;
  border-radius:50%;animation:arw 5.2s ease-in-out infinite alternate}
.ar i:nth-child(1){top:26px;background:linear-gradient(90deg,transparent,#34d399,#22d3ee,transparent)}
.ar i:nth-child(2){top:72px;background:linear-gradient(90deg,transparent,#7c8cff,#e879f9,transparent);animation-delay:-1.8s}
.ar i:nth-child(3){top:116px;background:linear-gradient(90deg,transparent,#4ade80,#7c8cff,transparent);animation-delay:-3.4s}
@keyframes arw{from{transform:rotate(-4deg) scaleX(1)}to{transform:rotate(4deg) scaleX(1.12);translate:0 -12px}}''')

    # ============ 36 终端代码 ============
    mk("36-terminal", "01-matrix-rain", "代码雨", "matrix rain",
       "绿色字符瀑布首尾闪，黑客帝国经典氛围。",
       "Canvas 字符列",
       '<canvas id="mx" width="340" height="200" style="width:100%;max-width:340px"></canvas>',
       'canvas{display:block;border-radius:12px;background:#030a04}',
       '''const c=document.getElementById('mx'),x=c.getContext('2d');
const cols=Math.floor(340/15),ys=Array(cols).fill(0);
const chars='アイウエオカキクケコサシスセソ0123456789ABCDEF'.split('');
(function loop(){x.fillStyle='rgba(3,10,4,.12)';x.fillRect(0,0,340,200);
  x.font='15px monospace';
  ys.forEach((y,i)=>{x.fillStyle=Math.random()<.06?'#c8ffc8':'#26c281';
    x.fillText(chars[Math.random()*chars.length|0],i*15,y);
    ys[i]=y>190&&Math.random()>.97?0:y+15});
  requestAnimationFrame(loop);})();''')

    mk("36-terminal", "02-crt-scanline", "CRT 扫描线", "crt scanline",
       "老式显示器扫描线 + 轻微闪烁，复古终端质感。",
       "repeating-gradient + flicker",
       '<div class="crt"><pre>$ run motion.exe\n> loading modules...\n> OK (0.32s)\n$ _</pre></div>',
       '''.crt{position:relative;padding:22px 26px;border-radius:14px;overflow:hidden;
  background:#0a140a;border:2px solid #1e3a1e;box-shadow:inset 0 0 44px rgba(0,60,0,.5)}
.crt pre{margin:0;font:14px/1.7 ui-monospace,Consolas,monospace;color:#53f077;text-shadow:0 0 8px rgba(83,240,119,.7)}
.crt::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:repeating-linear-gradient(0deg,rgba(0,0,0,.28) 0 2px,transparent 2px 4px);
  animation:crtf 90ms steps(2) infinite}
@keyframes crtf{50%{opacity:.86}}''')

    mk("36-terminal", "03-deploy-log", "部署日志滚动", "deploy log",
       "CI 部署日志逐行滚动打印，状态色区分成功警告。",
       "JS 逐行 + 颜色标记",
       '<div class="dl"><div class="bar"><i></i></div><pre id="dlo"></pre></div>',
       '''.dl{width:330px;background:#0d1117;border:1px solid #2b3140;border-radius:12px;overflow:hidden}
.dl .bar{height:5px;background:#1a2030}
.dl .bar i{display:block;height:100%;width:30%;background:linear-gradient(90deg,#7c8cff,#22d3ee);
  animation:dlb 3.4s linear infinite}
@keyframes dlb{from{width:5%}to{width:100%}}
.dl pre{margin:0;padding:13px 15px;height:132px;overflow:hidden;
  font:12px/1.75 ui-monospace,Consolas,monospace;color:#9aa5b8}
.dl .ok{color:#34d399}.dl .wr{color:#fbbf24}.dl .in{color:#7c8cff}''',
       '''const out=document.getElementById('dlo');
const lines=[['cloning repository…','in'],['installing 214 packages…','in'],['bundling assets…','in'],
  ['[warn] chunk > 500kb, consider splitting','wr'],['build finished in 8.2s','ok'],['deploying to edge…','in'],['✓ live at /','ok']];
let i=0;
setInterval(()=>{const [t,c]=lines[i%lines.length];
  const s=document.createElement('div');s.className=c;s.textContent='▸ '+t;
  out.appendChild(s);while(out.children.length>7)out.firstChild.remove();i++;},700);''')

    mk("36-terminal", "04-git-graph", "提交图谱生长", "git graph",
       "提交节点逐个点亮、分支线延伸，版本历史可视化。",
       "SVG 路径描绘 + 节点",
       '<svg class="gg" viewBox="0 0 320 170"><path class="line" d="M20,140 C60,140 60,110 100,110 S150,70 190,70 S250,40 290,40"/><path class="line l2" d="M100,110 C130,110 130,140 165,140 S230,150 295,148"/><g class="dots"></g></svg>',
       '''.gg{width:340px;background:#0d1117;border:1px solid #2b3140;border-radius:12px}
.gg .line{fill:none;stroke:#7c8cff;stroke-width:3;stroke-linecap:round;
  stroke-dasharray:420;stroke-dashoffset:420;animation:ggd 2s ease forwards}
.gg .l2{stroke:#e879f9;animation-delay:.6s}
@keyframes ggd{to{stroke-dashoffset:0}}
.gg circle{fill:#121622;stroke-width:3;opacity:0;animation:ggp .4s ease forwards}
.gg circle.c1{stroke:#7c8cff}.gg circle.c2{stroke:#e879f9}''',
       '''const svg=document.querySelector('.gg'),g=svg.querySelector('.dots');
[[20,140,0,'c1'],[100,110,.5,'c1'],[165,140,1,'c2'],[190,70,1.1,'c1'],[290,40,1.6,'c1'],[295,148,1.9,'c2']]
.forEach(([x,y,d,c])=>{const n=document.createElementNS('http://www.w3.org/2000/svg','circle');
  n.setAttribute('cx',x);n.setAttribute('cy',y);n.setAttribute('r',7);
  n.setAttribute('class',c);n.style.animationDelay=d+'s';g.appendChild(n);});''')

    mk("36-terminal", "05-terminal-type", "终端命令输入", "terminal typing",
       "命令逐字打出 + 光标闪烁 + 输出出现，演示 CLI 工具。",
       "JS 打字 + 光标 CSS",
       '<div class="tt"><pre id="ttp"></pre></div>',
       '''.tt{width:330px;background:#0d1117;border:1px solid #2b3140;border-radius:12px;padding:16px 18px}
.tt pre{margin:0;font:13.5px/1.8 ui-monospace,Consolas,monospace;color:#e7eaf2;white-space:pre-wrap}
.tt pre::after{content:"█";color:#7c8cff;animation:ttb 1s steps(2) infinite}
@keyframes ttb{50%{opacity:0}}
.tt .cm{color:#7c8cff}.tt .out{color:#34d399}''',
       '''const el=document.getElementById('ttp');
const script=[['$ ','motion deploy --prod','cm'],['','  ✓ built in 8.2s','out'],['','  ✓ deployed to 12 edge nodes','out'],['$ ','','cm']];
let si=0,ci=0;
(function type(){
  const [p,txt,cls]=script[si];
  let cur=el.dataset.done||'';
  if(ci<=txt.length){
    el.innerHTML=(cur||'')+'<span class="'+cls+'">'+p+txt.slice(0,ci)+'</span>';
    ci++;setTimeout(type,txt?46:300);
  }else{
    el.dataset.done=(cur||'')+'<span class="'+cls+'">'+p+txt+'</span>\\n';
    si=(si+1)%script.length;ci=0;
    if(si===0)setTimeout(()=>{el.dataset.done='';type()},1800);else type();
  }})();''')

    mk("36-terminal", "06-code-highlight-sweep", "语法高亮扫过", "highlight sweep",
       "代码块逐段点亮着色，像被编译器逐行解析。",
       "渐变 mask 平移",
       '<pre class="hs2"><span>const</span> app = <span>createApp</span>({\n  mount(el) { <span>render</span>(el) }\n})</pre>',
       '''.hs2{position:relative;margin:0;padding:18px 22px;border-radius:12px;background:#0d1117;
  font:13.5px/1.9 ui-monospace,Consolas,monospace;color:#5b6478;white-space:pre-wrap}
.hs2 span{color:#7c8cff}
.hs2::after{content:"";position:absolute;inset:0;
  background:linear-gradient(90deg,transparent 0 40%,rgba(124,140,255,.16) 50%,transparent 60% 100%);
  background-size:240% 100%;animation:hss 2.8s linear infinite}
@keyframes hss{from{background-position:120% 0}to{background-position:-120% 0}}''')

    mk("36-terminal", "07-boot-sequence", "开机自检", "boot sequence",
       "POST 自检逐项 OK 弹出 + 进度跑满，系统启动仪式感。",
       "JS 逐项 + 进度条",
       '<div class="bt"><pre id="btp"></pre><div class="pb"><i></i></div></div>',
       '''.bt{width:330px;background:#04060c;border:1px solid #1e2a44;border-radius:12px;padding:16px 18px}
.bt pre{margin:0 0 12px;font:12.5px/1.8 ui-monospace,Consolas,monospace;color:#7dd3fc;min-height:96px}
.bt .pb{height:7px;border-radius:4px;background:#0d1626;overflow:hidden}
.bt .pb i{display:block;height:100%;width:0;background:#38bdf8;transition:width .3s}
.bt .ok{color:#34d399}''',
       '''const el=document.getElementById('btp'),pb=document.querySelector('.pb i');
const checks=['CPU x86_64 ................ OK','MEMORY 32768MB .......... OK','GPU RENDER PIPELINE ..... OK','NEURAL ENGINE ........... OK','MOTION SUBSYSTEM ........ OK'];
let i=0;
const tm=setInterval(()=>{if(i>=checks.length){clearInterval(tm);return}
  el.innerHTML+='<span class="ok">[PASS]</span> '+checks[i]+'\\n';
  pb.style.width=((i+1)/checks.length*100)+'%';i++;},520);''')

    # ============ 37 社交动态 ============
    mk("37-social", "01-typing-bubble", "输入中气泡", "typing indicator",
       "聊天气泡里三点跳动，对方正在输入的等待感。",
       "三点跳动 + 气泡出现",
       '<div class="tb"><div class="ava">A</div><div class="bub"><i></i><i></i><i></i></div></div>',
       '''.tb{display:flex;align-items:center;gap:10px}
.tb .ava{width:40px;height:40px;border-radius:50%;background:#7c8cff;color:#fff;font-weight:700;display:grid;place-items:center}
.tb .bub{display:flex;gap:5px;padding:13px 16px;border-radius:4px 16px 16px 16px;background:#1a2030;
  animation:bub .3s ease both}
.tb .bub i{width:8px;height:8px;border-radius:50%;background:#8b93ad;animation:tbd 1.1s ease-in-out infinite}
.tb .bub i:nth-child(2){animation-delay:.18s}.tb .bub i:nth-child(3){animation-delay:.36s}
@keyframes tbd{0%,60%,100%{transform:translateY(0);opacity:.45}30%{transform:translateY(-6px);opacity:1}}
@keyframes bub{from{transform:translateY(8px);opacity:0}}''')

    mk("37-social", "02-story-ring", "故事进度环", "story ring",
       "头像外圈分段进度环依次点亮， stories 阅读进度。",
       "conic-gradient 旋转分段",
       '<div class="sr2"><i></i><b>A</b></div>',
       '''@property --sp{syntax:'<percentage>';inherits:false;initial-value:0%}
.sr2{position:relative;width:76px;height:76px;border-radius:50%;display:grid;place-items:center;
  background:conic-gradient(#7c8cff var(--sp),#2b3140 0);animation:srg 3.2s linear infinite}
.sr2 i{position:absolute;inset:4px;border-radius:50%;background:#121622}
.sr2 b{position:relative;width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,#7c8cff,#c084fc);
  color:#fff;font-weight:800;display:grid;place-items:center;font-size:19px}
@keyframes srg{0%{--sp:0%}33%{--sp:33%}66%{--sp:66%}100%{--sp:100%}}''')

    mk("37-social", "03-msg-stack", "消息堆叠", "message stack",
       "新消息从底部弹入把旧消息顶上去，通知流。",
       "JS 入栈 + CSS transition",
       '<div class="ms" id="msbox"></div>',
       '''.ms{display:flex;flex-direction:column-reverse;gap:8px;width:290px;min-height:190px;justify-content:flex-start}
.msg{display:flex;gap:9px;align-items:center;background:#1a2030;border:1px solid #2b3140;border-radius:12px;
  padding:10px 13px;animation:msin .45s cubic-bezier(.2,1.2,.4,1)}
.msg .mava{width:32px;height:32px;border-radius:50%;color:#fff;font-weight:700;font-size:13px;display:grid;place-items:center;flex-shrink:0}
.msg b{font-size:13px}.msg small{color:#8b93ad;font-size:11.5px;margin-left:auto}
@keyframes msin{from{transform:translateY(-16px) scale(.92);opacity:0}}''',
       '''const box=document.getElementById('msbox');
const data=[['阿岚','#7c8cff','赞了你的动态'],['小柯','#22d3ee','评论：太强了！'],['Momo','#e879f9','转发了你的作品'],['老周','#fbbf24','关注了你'],['Nina','#34d399','收藏了歌单']];
let i=0;
setInterval(()=>{const [n,c,t]=data[i%data.length];
  const d=document.createElement('div');d.className='msg';
  d.innerHTML='<div class="mava" style="background:'+c+'">'+n[0]+'</div><b>'+n+'</b><small>'+t+'</small>';
  box.prepend(d);while(box.children.length>4)box.lastChild.remove();i++;},1100);''')

    mk("37-social", "04-notif-badge", "通知徽标弹跳", "notif badge",
       "铃铛摇晃 + 徽标数字弹出，提醒用户查看。",
       "rotate 摇晃 + scale 弹出",
       '<div class="nb"><span>🔔</span><i id="nbn">3</i></div>',
       '''.nb{position:relative;font-size:38px;display:inline-block;animation:nbs 2.6s ease infinite;transform-origin:top center}
.nb i{position:absolute;right:-10px;top:-6px;min-width:24px;height:24px;padding:0 6px;border-radius:12px;
  background:#fb7185;color:#fff;font-size:13px;font-style:normal;font-weight:700;display:grid;place-items:center;
  animation:nbp 2.6s ease infinite}
@keyframes nbs{0%,84%,100%{transform:rotate(0)}87%{transform:rotate(14deg)}90%{transform:rotate(-12deg)}93%{transform:rotate(8deg)}96%{transform:rotate(-5deg)}}
@keyframes nbp{0%,84%,100%{transform:scale(1)}88%{transform:scale(1.45)}93%{transform:scale(1)}}''')

    mk("37-social", "05-emoji-float", "表情浮起", "emoji float",
       "长按点赞后表情符号从底部漂浮上升消散，直播互动。",
       "JS 生成 + 上浮动画",
       '<div class="ef"><button id="efb">👍 赞一个</button><div class="efstage"></div></div>',
       '''.ef{text-align:center}
.ef button{padding:13px 26px;border-radius:999px;border:1px solid #3a4a6b;background:#232b45;color:#dfe3ff;font-size:14.5px;cursor:pointer}
.efstage{position:relative;height:150px;margin-top:6px}
.em{position:absolute;bottom:0;font-size:24px;pointer-events:none}''',
       '''const stage=document.querySelector('.efstage');
const pool=['👍','❤️','🎉','🔥','😮','👏'];
document.getElementById('efb').addEventListener('click',()=>{
  const e=document.createElement('div');e.className='em';
  e.textContent=pool[Math.random()*pool.length|0];
  e.style.left=(20+Math.random()*60)+'%';stage.appendChild(e);
  e.animate([{transform:'translateY(0) scale(.7)',opacity:0},
    {opacity:1,offset:.15},
    {transform:'translateY(-120px) translateX('+(Math.random()*60-30)+'px) scale(1.2) rotate('+(Math.random()*40-20)+'deg)',opacity:0}],
    {duration:1600+Math.random()*600,easing:'cubic-bezier(.3,.6,.4,1)'}).onfinish=()=>e.remove();});''')

    mk("37-social", "06-live-count", "直播人气", "live count",
       "「LIVE」徽标脉冲 + 观看人数滚动上涨，直播间氛围。",
       "JS 计数 + pulse",
       '<div class="lvc"><i>LIVE</i><b id="lvcn">1,024</b><span>观看中</span></div>',
       '''.lvc{display:flex;align-items:center;gap:10px;font-variant-numeric:tabular-nums}
.lvc i{font-style:normal;font-size:11px;font-weight:800;color:#fff;background:#e11d48;border-radius:5px;padding:3px 8px;
  animation:lvcp 1.6s ease infinite}
.lvc b{font-size:20px;color:#ffe9a8}
.lvc span{font-size:12px;color:#8b93ad}
@keyframes lvcp{0%,100%{box-shadow:0 0 0 0 rgba(225,29,72,.55)}55%{box-shadow:0 0 0 8px rgba(225,29,72,0)}}''',
       '''const n=document.getElementById('lvcn');let v=1024;
setInterval(()=>{v+=Math.random()<.6?1+Math.random()*4|0:-(1+Math.random()*2|0);
  n.textContent=v.toLocaleString();},800);''')

    mk("37-social", "07-danmaku-track", "弹幕滑过", "danmaku track",
       "评论横向滑过屏幕、速度错开，视频互动氛围。",
       "keyframes 平移 + delay 队列",
       '<div class="dm" id="dmbox"></div>',
       '''.dm{position:relative;width:330px;height:130px;border-radius:12px;overflow:hidden;
  background:linear-gradient(#141c30,#0d1420)}
.dan{position:absolute;white-space:nowrap;font-size:13px;color:#cdd6ea;background:rgba(13,20,32,.6);
  padding:5px 12px;border-radius:999px;border:1px solid rgba(124,140,255,.3);
  animation:dmv linear forwards}
@keyframes dmv{from{left:100%}to{left:-260px}}''',
       '''const box=document.getElementById('dmbox');
const pool=['前方高能预警！','这特效绝了','学到了学到了','打卡~','AI 组装太方便了吧','二刷','收藏 = 学会','UP 主加油！'];
let i=0;
setInterval(()=>{const d=document.createElement('div');d.className='dan';
  d.textContent=pool[i%pool.length];
  d.style.top=(8+Math.random()*4*28)+'px';
  d.style.animationDuration=(4.5+Math.random()*3)+'s';
  box.appendChild(d);setTimeout(()=>d.remove(),8000);i++;},900);''')

    # ============ 38 地图轨迹 ============
    mk("38-map", "01-radar-sweep", "雷达扫描", "radar sweep",
       "扇形扫描线旋转 + 目标点闪烁，监控 / 搜索氛围。",
       "conic-gradient 旋转 + blink",
       '<div class="rd2"><div class="sweep"></div><b style="--x:30%;--y:36%"></b><b style="--x:66%;--y:62%;--d:.9s"></b><b style="--x:48%;--y:22%;--d:1.7s"></b></div>',
       '''.rd2{position:relative;width:200px;height:200px;border-radius:50%;overflow:hidden;
  background:radial-gradient(circle,#13203a 0 58%,#0d1626 58.5%);border:2px solid #2b3a5c}
.rd2::before{content:"";position:absolute;inset:12%;border:1px dashed #24314e;border-radius:50%}
.rd2::after{content:"";position:absolute;inset:34%;border:1px dashed #24314e;border-radius:50%}
.sweep{position:absolute;inset:0;background:conic-gradient(from 0deg,rgba(52,211,153,.5),transparent 72deg);
  animation:rds 2.6s linear infinite}
.rd2 b{position:absolute;left:var(--x);top:var(--y);width:9px;height:9px;border-radius:50%;background:#34d399;
  box-shadow:0 0 10px #34d399;animation:rdb 2.6s var(--d,0s) infinite}
@keyframes rds{to{transform:rotate(360deg)}}
@keyframes rdb{0%,12%{opacity:1}55%{opacity:.15}100%{opacity:1}}''')

    mk("38-map", "02-route-draw", "路线描绘", "route draw",
       "地图上的行程路线逐段描绘 + 小车沿路走，打车 / 外卖轨迹。",
       "SVG 描绘 + offset-path",
       '<div class="rtw"><svg class="rt" viewBox="0 0 320 170"><rect width="320" height="170" rx="12" fill="#101a2e"/><g stroke="#1d2a44" stroke-width="10"><path d="M0,50 H320 M0,110 H320 M60,0 V170 M160,0 V170 M250,0 V170"/></g><path id="rtp" d="M30,140 L60,140 L60,110 L160,110 L160,50 L250,50 L250,20" fill="none"/><circle cx="30" cy="140" r="7" fill="#34d399"/><circle cx="250" cy="20" r="7" fill="#fb7185"/></svg><div class="car">🚗</div></div>',
       '''.rtw{position:relative;width:340px}
.rt{width:340px;border-radius:12px;display:block}
#rtp{stroke:#7c8cff;stroke-width:5;stroke-linecap:round;stroke-dasharray:520;stroke-dashoffset:520;
  animation:rtd 3.4s cubic-bezier(.4,.1,.4,1) forwards}
@keyframes rtd{to{stroke-dashoffset:0}}
.car{position:absolute;left:0;top:0;font-size:22px;animation:carp 3.4s cubic-bezier(.4,.1,.4,1) forwards}
@keyframes carp{0%{transform:translate(22px,138px)}100%{transform:translate(242px,12px)}}''')

    mk("38-map", "03-pin-drop", "图钉落点", "pin drop",
       "定位 pin 从空中落下压弹 + 涟漪扩散，标记地点。",
       "translateY 落体 + 涟漪",
       '<div class="pd"><div class="pin">📍</div><i></i></div>',
       '''.pd{position:relative;text-align:center;padding-top:10px}
.pin{font-size:40px;display:inline-block;animation:pdp .8s cubic-bezier(.3,.9,.4,1.3) both, pdb 2.4s 1s ease-in-out infinite}
@keyframes pdp{from{transform:translateY(-70px);opacity:0}to{transform:translateY(0);opacity:1}}
@keyframes pdb{0%,100%{translate:0 0}50%{translate:0 -7px}}
.pd i{position:absolute;left:50%;bottom:-4px;width:60px;height:14px;margin-left:-30px;border-radius:50%;
  background:rgba(124,140,255,.4);animation:pdr 2s 1.1s ease-out infinite}
@keyframes pdr{0%{transform:scale(.3);opacity:1}100%{transform:scale(1.6);opacity:0}}''')

    mk("38-map", "04-hot-spot", "热点脉冲", "hot spot pulse",
       "地图热点多圈扩散，人流 / 事件聚集地标注。",
       "多层 scale 涟漪",
       '<div class="hs3"><b></b><i></i><i></i><i></i></div>',
       '''.hs3{position:relative;width:80px;height:80px}
.hs3 b{position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px;border-radius:50%;
  background:#fb7185;box-shadow:0 0 14px #fb7185;z-index:1}
.hs3 i{position:absolute;inset:0;border-radius:50%;border:2px solid #fb7185;
  animation:hsp 2.4s ease-out infinite}
.hs3 i:nth-child(2){animation-delay:.8s}.hs3 i:nth-child(3){animation-delay:1.6s}
@keyframes hsp{from{transform:scale(.2);opacity:1}to{transform:scale(1.15);opacity:0}}''')

    mk("38-map", "05-sat-orbit", "卫星环绕", "satellite orbit",
       "小卫星沿椭圆轨道环绕目标并渐远渐近，航天感。",
       "offset-path 椭圆 + 透视缩放",
       '<div class="so"><div class="earth"></div><div class="sat">🛰️</div></div>',
       '''.so{position:relative;width:200px;height:170px}
.earth{position:absolute;left:70px;top:65px;width:60px;height:60px;border-radius:50%;
  background:radial-gradient(circle at 34% 32%,#3b82f6,#1e3a8a 62%,#0b1c46);
  box-shadow:0 0 26px rgba(59,130,246,.5),inset -8px -8px 18px rgba(0,0,0,.5)}
.sat{position:absolute;left:0;top:0;font-size:21px;animation:sop 4.6s linear infinite}
@keyframes sop{0%{transform:translate(170px,85px) scale(.7);z-index:1}25%{transform:translate(100px,0) scale(1.05);z-index:3}50%{transform:translate(30px,85px) scale(.7)}75%{transform:translate(100px,170px) scale(1.05);z-index:1}100%{transform:translate(170px,85px) scale(.7)}}''')

    mk("38-map", "06-compass-swing", "指南针摆动", "compass swing",
       "指针受磁场扰动摆动后回正，导航校准状态。",
       "rotate 弹簧回正",
       '<div class="cp3"><div class="needle"></div><s>N</s></div>',
       '''.cp3{position:relative;width:130px;height:130px;border-radius:50%;background:#101a2e;
  border:3px solid #2b3a5c;box-shadow:inset 0 0 22px rgba(0,0,0,.5)}
.cp3 s{position:absolute;left:50%;top:9px;translate:-50%;font-size:12px;font-weight:800;color:#fb7185;text-decoration:none}
.needle{position:absolute;left:50%;top:50%;width:5px;height:92px;margin:-46px -2.5px;border-radius:4px;
  background:linear-gradient(#fb7185 50%,#e7eaf2 50%);transform-origin:center;
  animation:cps 3.6s cubic-bezier(.2,.8,.3,1) infinite}
@keyframes cps{0%{transform:rotate(38deg)}30%{transform:rotate(-14deg)}55%{transform:rotate(9deg)}75%{transform:rotate(-4deg)}90%,100%{transform:rotate(0)}}''')

    # ============ 39 手绘线条 ============
    mk("39-draw", "01-squiggle-underline", "涂鸦下划线", "squiggle underline",
       "波浪手绘线在文字下逐渐画出，重点标注。",
       "SVG 波浪路径描绘",
       '<span class="sq">重点内容</span>',
       '''.sq{position:relative;font-size:24px;color:#e7eaf2;padding-bottom:12px}
.sq svg{position:absolute;left:0;bottom:0;width:100%;height:12px;overflow:visible}
.sq path{fill:none;stroke:#fbbf24;stroke-width:3.5;stroke-linecap:round;
  stroke-dasharray:300;stroke-dashoffset:300;animation:sqd 1.4s .3s ease forwards}
@keyframes sqd{to{stroke-dashoffset:0}}''',
       '''const sp=document.querySelector('.sq');
const w=sp.clientWidth-8;let d='M4,8';
for(let x=12;x<=w;x+=12)d+=' Q'+(x-6)+',2 '+x+',8';
sp.innerHTML+='<svg viewBox="0 0 '+w+' 12" preserveAspectRatio="none"><path d="'+d+'"/></svg>';''')

    mk("39-draw", "02-signature", "手写签名", "signature draw",
       "签名笔迹逐渐写出，落款 / 协议签署仪式感。",
       "SVG 路径描绘多段",
       '<svg class="sg" viewBox="0 0 260 90"><path d="M12,66 C30,18 44,14 40,44 C37,64 52,66 66,40 C74,26 82,28 78,44 C75,58 86,62 100,44 M108,30 C104,50 106,60 118,52 C130,44 128,30 120,36 C114,42 122,58 138,50 M150,26 C146,48 148,60 158,50 M170,34 C182,20 196,24 190,40 C185,53 200,58 216,44 M228,52 L244,40"/></svg>',
       '''.sg{width:280px;background:#0d1117;border:1px solid #2b3140;border-radius:12px;padding:10px}
.sg path{fill:none;stroke:#e7eaf2;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;
  stroke-dasharray:520;stroke-dashoffset:520;animation:sgd 2.6s ease forwards}
@keyframes sgd{to{stroke-dashoffset:0}}''')

    mk("39-draw", "03-marker-highlight", "荧光笔划线", "marker highlight",
       "荧光笔粗划过文字，宽度从 0 到 100%，重点强调。",
       "background-size 动画",
       '<p class="mk">这是一段<mark>特别重要</mark>的内容。</p>',
       '''.mk{font-size:17px;color:#cdd6ea;line-height:2}
.mk mark{color:#e7eaf2;padding:2px 6px;border-radius:4px;
  background:linear-gradient(120deg,rgba(251,191,36,.85),rgba(245,158,11,.75)) no-repeat;
  background-size:0 62%;background-position:0 62%;
  animation:mkm .9s .5s cubic-bezier(.3,.7,.3,1) forwards}
@keyframes mkm{to{background-size:100% 62%}}''')

    mk("39-draw", "04-doodle-arrow", "涂鸦箭头", "doodle arrow",
       "手绘箭头画出并轻微弹跳指向目标，引导视线。",
       "SVG 描绘 + 弹跳",
       '<svg class="da" viewBox="0 0 120 80"><path d="M10,15 C40,10 78,18 96,52"/><path d="M84,50 L96,52 L92,38"/></svg>',
       '''.da{width:130px}
.da path{fill:none;stroke:#e879f9;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;
  stroke-dasharray:200;stroke-dashoffset:200;animation:dad 1.3s ease forwards}
.da path:nth-child(2){stroke-dasharray:60;stroke-dashoffset:60;animation-delay:.8s}
@keyframes dad{to{stroke-dashoffset:0}}
@keyframes dab{0%,100%{translate:0 0}50%{translate:4px 2px}}''')

    mk("39-draw", "05-sketch-border", "草图边框", "sketch border",
       "边框像手绘一样歪歪扭扭并轻微抖动，涂鸦风卡片。",
       "border-radius 不规则 + 微晃",
       '<div class="sk">手绘卡片</div>',
       '''.sk{width:220px;padding:26px;text-align:center;font-size:17px;color:#e7eaf2;
  background:#1a2030;border:3px solid #e7eaf2;
  border-radius:14px 255px 16px 255px/255px 14px 255px 16px;
  animation:sks .18s steps(2) infinite}
@keyframes sks{50%{transform:rotate(.5deg) translateY(.6px)}}''')

    mk("39-draw", "06-ink-spread", "墨迹晕开", "ink spread",
       "墨滴落下晕染成一团并微微颤动，水墨开场。",
       "scale + border-radius 抖动",
       '<div class="ink"></div>',
       '''.ink{width:0;height:0;border-radius:50%;background:radial-gradient(circle at 42% 40%,#4b5675,#1b2233 68%);
  animation:ink 1.8s cubic-bezier(.2,.7,.3,1) forwards}
@keyframes ink{0%{width:8px;height:8px;opacity:0}25%{opacity:1}
  100%{width:150px;height:130px;border-radius:53% 47% 58% 42%/48% 55% 45% 52%;
  box-shadow:0 0 44px rgba(75,86,117,.5)}}''')

    # ============ 40 节日氛围 ============
    mk("40-festive", "01-lantern-swing", "灯笼摇曳", "lantern swing",
       "红灯笼随风轻摆、内光呼吸，春节氛围必备。",
       "rotate 摆动 + glow",
       '<div class="lt"><div class="l2"><b>福</b></div><div class="l2 l3"><b>春</b></div></div>',
       '''.lt{display:flex;gap:34px;padding-top:20px}
.l2{position:relative;width:64px;height:78px;transform-origin:top center;
  background:radial-gradient(circle at 50% 42%,#ff6b5e,#d63031 66%);
  border-radius:50%/42% 42% 50% 50%;
  box-shadow:0 0 26px rgba(255,107,94,.55),inset 0 -8px 16px rgba(0,0,0,.28);
  animation:lts 3s ease-in-out infinite alternate, ltg 2s ease-in-out infinite}
.l2::before,.l2::after{content:"";position:absolute;left:50%;translate:-50%;width:22px;height:9px;background:#c0392b;border-radius:3px}
.l2::before{top:-7px}.l2::after{bottom:-7px}
.l2 b{position:absolute;inset:0;display:grid;place-items:center;color:#ffe9a8;font-size:26px;font-weight:800}
.l3{animation-delay:-1.2s, -.7s;height:70px}
@keyframes lts{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}
@keyframes ltg{0%,100%{box-shadow:0 0 18px rgba(255,107,94,.4),inset 0 -8px 16px rgba(0,0,0,.28)}50%{box-shadow:0 0 34px rgba(255,140,90,.75),inset 0 -8px 16px rgba(0,0,0,.2)}}''')

    mk("40-festive", "02-firecracker", "鞭炮串响", "firecracker pop",
       "鞭炮串依次炸开缩放消失 + 纸屑，节日互动。",
       "JS 依次触发 + scale 消散",
       '<div class="fc2"><button id="fc2b">🧨 点炮</button><div class="fstage"></div></div>',
       '''.fc2{text-align:center}
.fc2 button{padding:13px 28px;border-radius:12px;border:0;cursor:pointer;font-size:15px;font-weight:700;color:#fff;background:linear-gradient(135deg,#d63031,#a41313)}
.fstage{position:relative;height:140px;margin-top:8px}
.pop{position:absolute;bottom:0;font-size:30px;pointer-events:none}
.conf{position:absolute;width:7px;height:10px;border-radius:2px;pointer-events:none}''',
       '''const st=document.querySelector('.fstage'),btn=document.getElementById('fc2b');
const cols=['#fbbf24','#fb7185','#34d399','#7c8cff','#e879f9'];
btn.addEventListener('click',()=>{
  for(let i=0;i<5;i++){setTimeout(()=>{
    const p=document.createElement('div');p.className='pop';p.textContent='💥';
    p.style.left=(18+i*16)+'%';st.appendChild(p);
    p.animate([{transform:'scale(0) rotate(-20deg)'},{transform:'scale(1.3) rotate(8deg)',opacity:1,offset:.4},{transform:'scale(1.5) rotate(0)',opacity:0}],
      {duration:520,easing:'ease-out'}).onfinish=()=>{p.remove();
      for(let k=0;k<6;k++){const cf=document.createElement('div');cf.className='conf';
        cf.style.background=cols[k%5];cf.style.left=(18+i*16+Math.random()*8)+'%';cf.style.bottom='30px';st.appendChild(cf);
        cf.animate([{transform:'translate(0,0) rotate(0)'},{transform:'translate('+(Math.random()*70-35)+'px,-'+(40+Math.random()*60)+'px) rotate('+(Math.random()*360)+'deg)',opacity:0}],
        {duration:700+Math.random()*400,easing:'ease-out'}).onfinish=()=>cf.remove();}};
  },i*160)}});''')

    mk("40-festive", "03-moon-phase", "月相轮转", "moon phase",
       "月亮圆缺渐变循环，中秋 / 夜晚主题氛围。",
       "双层圆 + box-shadow 相位",
       '<div class="mp"><div class="moon"></div><b>月相 · 望</b></div>',
       '''.mp{text-align:center}
.moon{position:relative;width:110px;height:110px;margin:0 auto 14px;border-radius:50%;
  background:#f4e9c8;box-shadow:0 0 34px rgba(244,233,200,.4);
  animation:mph 8s ease-in-out infinite}
.moon::after{content:"";position:absolute;inset:0;border-radius:50%;background:#0d1420;
  animation:msh 8s ease-in-out infinite}
@keyframes msh{0%,100%{transform:translateX(0);border-radius:50%}
  25%{transform:translateX(-34%);border-radius:50% 6% 8% 50%/50% 6% 8% 50%}
  50%{transform:translateX(-102%);border-radius:50%}
  75%{transform:translateX(34%);border-radius:6% 50% 50% 8%/6% 50% 50% 8%}}
.mp b{font-size:13px;color:#8b93ad;letter-spacing:.2em}''')

    mk("40-festive", "04-candle-flicker", "烛光闪烁", "candle flicker",
       "烛焰无规律摆动、光影呼吸，生日 / 祈愿氛围。",
       "多层 keyframes 不规则",
       '<div class="cd"><div class="flame"></div><div class="wax"></div></div>',
       '''.cd{position:relative;text-align:center}
.flame{position:relative;width:26px;height:56px;margin:0 auto -8px;
  background:radial-gradient(circle at 50% 78%,#fff7d6 8%,#ffd166 36%,#f59e0b 64%,transparent 74%);
  border-radius:50% 50% 50% 50%/62% 62% 38% 38%;
  transform-origin:bottom;animation:cfl 1.8s ease-in-out infinite}
@keyframes cfl{0%,100%{transform:scale(1) rotate(-3deg)}22%{transform:scale(.94,1.07) rotate(4deg)}
  45%{transform:scale(1.05,.95) rotate(-5deg)}70%{transform:scale(.97,1.04) rotate(2deg)}}
.wax{width:44px;height:74px;margin:0 auto;border-radius:8px 8px 5px 5px;
  background:linear-gradient(#f4e9c8,#e2d3a8);box-shadow:0 10px 26px rgba(255,209,102,.22)}''')

    mk("40-festive", "05-gift-unbox", "礼物盒弹开", "gift unbox",
       "盒盖弹飞、彩带粒子喷出，开箱惊喜。",
       "3D 盖 + JS 粒子",
       '<div class="gb"><div class="box"><i class="lid"></i><i class="bd"></i><i class="rb"></i></div></div>',
       '''.gb{perspective:700px}
.box{position:relative;width:110px;height:96px;cursor:pointer}
.bd{position:absolute;bottom:0;left:0;right:0;height:66px;border-radius:0 0 10px 10px;
  background:linear-gradient(#7c8cff,#5b6bd6)}
.bd::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:16px;translate:-50%;background:#e879f9}
.lid{position:absolute;left:-6px;right:-6px;top:22px;height:22px;border-radius:6px;
  background:linear-gradient(#8b9aff,#6b7be6);transform-origin:left bottom;transition:transform .6s cubic-bezier(.3,1.4,.4,1);z-index:2}
.lid::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:16px;translate:-50%;background:#f472b6}
.rb{position:absolute;left:50%;top:-14px;width:26px;height:26px;translate:-50%;border-radius:50% 50% 50% 4px;
  background:#f472b6;transition:.6s;z-index:2}
.gb.open .lid{transform:rotate(-118deg) translateZ(6px)}
.gb.open .rb{transform:translateY(-34px) rotate(16deg)}''',
       '''const gb=document.querySelector('.gb');
gb.addEventListener('click',()=>{
  gb.classList.toggle('open');
  if(!gb.classList.contains('open'))return;
  for(let i=0;i<14;i++){const s=document.createElement('div');
    s.style.cssText='position:fixed;width:8px;height:12px;border-radius:2px;z-index:9;pointer-events:none;'+
      'background:'+['#fbbf24','#fb7185','#34d399','#7c8cff','#e879f9'][i%5];
    const r=gb.getBoundingClientRect();s.style.left=r.left+55+'px';s.style.top=r.top+30+'px';
    document.body.appendChild(s);
    const a=Math.PI*(0.25+Math.random()*0.5);
    s.animate([{transform:'translate(0,0)',opacity:1},
      {transform:'translate('+Math.cos(a)*(70+Math.random()*90)*(Math.random()<.5?1:-1)*-1+'px,-'+(60+Math.random()*110)+'px) rotate('+(Math.random()*540)+'deg)',opacity:0}],
      {duration:900+Math.random()*500,easing:'cubic-bezier(.2,.6,.4,1)'}).onfinish=()=>s.remove();}});''')

    mk("40-festive", "06-paper-cut", "剪纸展开", "paper-cut unfold",
       "窗花剪纸对称展开 + 镂空光影，国风开场。",
       "scaleX 镜像展开",
       '<div class="pc"><div class="half"></div><div class="half mir"></div></div>',
       '''.pc{position:relative;width:190px;height:190px;display:flex;filter:drop-shadow(0 0 18px rgba(232,121,249,.35))}
.half{flex:1;background:#e879f9;
  clip-path:polygon(50% 0,72% 12%,66% 30%,92% 26%,84% 48%,100% 60%,78% 74%,86% 92%,50% 100%,
    22% 88%,26% 66%,8% 56%,18% 34%,10% 20%,34% 14%);
  animation:pcu 1.1s cubic-bezier(.3,.7,.3,1) both}
.half.mir{transform:scaleX(-1);animation-delay:.08s}
@keyframes pcu{from{clip-path:polygon(50% 0,50% 0,50% 0,50% 0,50% 0,50% 0,50% 0,50% 0,50% 100%,50% 0,50% 0,50% 0,50% 0,50% 0,50% 0)}
  to{clip-path:polygon(50% 0,72% 12%,66% 30%,92% 26%,84% 48%,100% 60%,78% 74%,86% 92%,50% 100%,22% 88%,26% 66%,8% 56%,18% 34%,10% 20%,34% 14%)}}''')
