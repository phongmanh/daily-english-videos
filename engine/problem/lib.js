const W=1080,H=1920,cv=document.getElementById('c'),c=cv.getContext('2d',{willReadFrequently:true});
const INK='#1c1830',CREAM='#fff6df',RED='#e2352b',YEL='#ffc933';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-(1-cl(x))**3,eio=x=>{x=cl(x);return x*x*(3-2*x)},back=x=>{x=cl(x);const s=1.9;return 1+(s+1)*(x-1)**3+s*(x-1)**2};
const ramp=(t,a,d)=>cl((t-a)/d);
const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mix=(a,b,k)=>{a=hex(a);b=hex(b);return '#'+a.map((v,i)=>Math.round(lerp(v,b[i],k)).toString(16).padStart(2,'0')).join('')};
function rr(x,y,w,h,r,f){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}}
function el(x,y,a,b,f){c.beginPath();c.ellipse(x,y,a,b,0,0,7);c.fillStyle=f;c.fill()}
function poly(p,f){c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.fillStyle=f;c.fill()}
function line(p,w,s,cap='round'){c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.lineWidth=w;c.strokeStyle=s;c.lineCap=cap;c.lineJoin='round';c.stroke()}
function at(x,y,s,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);fn();c.restore()}
// text: centred line, shrinks to fit; returns its width
function txt(s,x,y,size,col,o={}){const f=o.f||'P',w=o.w||400,max=o.max||900;c.font=`${w} ${size}px ${f}`;let m=c.measureText(s).width;if(m>max){size*=max/m;c.font=`${w} ${size}px ${f}`;m=max}
 c.textAlign='center';c.textBaseline='alphabetic';if(o.halo){c.lineWidth=o.hw||14;c.strokeStyle=o.halo;c.lineJoin='round';c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y);return m}
function tag(s,y,bg,fg,k=1){if(k<=0)return;c.font='800 42px B';const m=c.measureText(s).width;at(540,y,k,-.012,()=>{rr(-m/2-32,-40,m+64,78,10,bg);txt(s,0,15,42,fg,{f:'B',w:800,max:960})})}
function strike(x,y,w,k){if(k<=0)return;line([[x-w/2-26,y+16],[lerp(x-w/2-26,x+w/2+26,eo(k)),y+16-34*eo(k)]],24,RED)}
function bar(t,m,y,bg,fg){const k=cl((t-m[0])/(m[1]-m[0]));if(t<m[0]-.05||t>m[1])return;rr(240,y,600,26,13,bg);rr(240,y,Math.max(26,600*(1-k)),26,13,fg)}
const env=(M,k,t)=>{const m=M[k],e=M[k+'_env'];if(!m||t<m[0]||t>m[1])return 0;return e[Math.min(e.length-1,Math.floor((t-m[0])*30))]||0};
// flat cut-out character. y = feet. angles: degrees from straight down, outward positive; [upper, fore]
function person(x,y,s,o){at(x,y,s,o.rot||0,()=>{const sk=o.skin||'#e8ac7c',dk=mix(sk,'#7a3b22',.28),b=o.bob||0;
 const arm=(sd,a,front)=>{const r=Math.PI/180,sx=sd*78,sy=-398+b,e=[sx+sd*Math.sin(a[0]*r)*104,sy+Math.cos(a[0]*r)*104],h=[e[0]+sd*Math.sin(a[1]*r)*100,e[1]+Math.cos(a[1]*r)*100];
  line([e,h],36,sk);el(h[0],h[1],25,25,sk);line([[sx,sy],e],50,o.sleeve||o.shirt);if(o.long)line([e,[lerp(e[0],h[0],.8),lerp(e[1],h[1],.8)]],46,o.shirt);o['h'+(sd<0?'L':'R')]=h};
 if(!o.noLegs){const L=o.legs||[[0,0],[0,0]];[-1,1].forEach((d,i)=>{const kx=d*44+L[i][0]*.6,ky=-108+L[i][1]*.7,fx=d*46+L[i][0],fy=-12+L[i][1];line([[d*36,-205+b],[kx,ky],[fx,fy]],56,o.pants||'#2f3a63','butt');el(d*36,-205+b,28,28,o.pants||'#2f3a63');el(kx,ky,28,28,o.pants||'#2f3a63');rr(fx-30+d*8,fy-10,62,26,13,o.shoe||INK)})}
 if(o.hair=='long'){rr(-94,-640+b,188,250,80,o.hc||'#231a22')}
 if(!o.armsFront){arm(-1,o.L||[12,4]);arm(1,o.R||[12,4])}
 c.beginPath();c.moveTo(-70,-436+b);c.quadraticCurveTo(-108,-430+b,-102,-370+b);c.lineTo(-80,-190+b);c.quadraticCurveTo(0,-176+b,80,-190+b);c.lineTo(102,-370+b);c.quadraticCurveTo(108,-430+b,70,-436+b);c.closePath();c.fillStyle=o.shirt;c.fill();
 rr(-28,-476+b,56,62,24,dk);
 if(o.scarf){poly([[-52,-438+b],[52,-438+b],[0,-392+b]],RED);poly([[-8,-404+b],[-34,-318+b],[-4,-338+b]],RED);poly([[8,-404+b],[36,-322+b],[4,-338+b]],mix(RED,'#5a0a12',.25));el(0,-402+b,15,13,'#c22820')}
 if(o.stripe){for(let i=0;i<3;i++)line([[-88+i*5,-350+i*50+b],[88-i*5,-350+i*50+b]],14,o.stripe,'butt')}
 // head
 at(0,-545+b,1,o.tilt||0,()=>{const hc=o.hc||'#231a22';el(-80,8,17,23,dk);el(80,8,17,23,dk);
  c.beginPath();c.roundRect(-80,-88,160,174,[78,78,74,74]);c.fillStyle=sk;c.fill();
  if(o.hair=='bob'||o.hair=='long'){c.beginPath();c.moveTo(-92,o.hair=='bob'?66:20);c.bezierCurveTo(-112,-150,112,-150,92,o.hair=='bob'?66:20);c.lineTo(66,o.hair=='bob'?66:20);c.quadraticCurveTo(76,-20,58,-40);c.quadraticCurveTo(0,-22,-58,-40);c.quadraticCurveTo(-76,-20,-66,o.hair=='bob'?66:20);c.closePath();c.fillStyle=hc;c.fill()}
  else if(o.hair=='bun'){el(0,-122,42,38,hc);c.beginPath();c.moveTo(-86,-4);c.bezierCurveTo(-104,-132,104,-132,86,-4);c.quadraticCurveTo(60,-62,-10,-58);c.quadraticCurveTo(-64,-50,-86,-4);c.fillStyle=hc;c.fill()}
  else if(o.hair=='messy'){c.beginPath();c.moveTo(-88,-4);[[-108,-60],[-84,-70],[-88,-118],[-46,-104],[-20,-142],[8,-108],[50,-132],[56,-96],[104,-88],[84,-50],[90,-4],[66,-40],[30,-36],[14,-54],[-14,-34],[-42,-52],[-66,-34]].forEach(p=>c.lineTo(...p));c.closePath();c.fillStyle=hc;c.fill()}
  else{c.beginPath();c.moveTo(-86,2);c.bezierCurveTo(-100,-136,40,-140,74,-98);c.bezierCurveTo(98,-76,90,-30,86,2);c.quadraticCurveTo(72,-14,66,-42);c.quadraticCurveTo(10,-36,-30,-60);c.quadraticCurveTo(-60,-46,-66,-26);c.closePath();c.fillStyle=hc;c.fill()}
  if(o.phones){c.beginPath();c.arc(0,-10,98,Math.PI*1.03,-.1);c.lineWidth=17;c.strokeStyle=o.phones;c.stroke();rr(-112,-22,34,64,16,o.phones);rr(78,-22,34,64,16,o.phones)}
  const e=o.eyes||'dot',lx=o.look||0,ly=o.lookY||0;[-1,1].forEach(d=>{const X=d*32+lx,Y=2+ly;
   if(e=='happy'){c.beginPath();c.arc(X,Y+6,14,Math.PI*1.1,-.3);c.lineWidth=8;c.lineCap='round';c.strokeStyle=INK;c.stroke()}
   else if(e=='blink')line([[X-12,Y+2],[X+12,Y+2]],7,INK);
   else if(e=='flat'){el(X,Y+2,10,12,INK);c.fillStyle=sk;c.fillRect(X-16,Y-14,32,15);line([[X-16,Y],[X+16,Y]],7,INK)}
   else if(e=='wide'){el(X,Y,18,20,'#fff');el(X+lx*.2,Y+ly*.3,9,10,INK)}
   else el(X,Y,10,13,INK);
   const by=-28+(o.brow||0);line([[X-15,by+ (o.browT||0)*d*-1],[X+15,by+(o.browT||0)*d]],7,hc)});
  line([[lx*1.2,14+ly],[lx*1.2+7,26+ly],[lx*1.2-3,28+ly]],5,dk);
  el(-50+lx,34,15,9,'rgba(226,80,60,.28)');el(50+lx,34,15,9,'rgba(226,80,60,.28)');
  const m=o.mouth||0,mt=o.mood||'smile';
  if(m>.12||o.big){const h=o.big?Math.max(18,m*32):6+m*24,w=o.big?30:19;c.beginPath();if(mt=='smile'||o.big){c.moveTo(lx-w,44);c.quadraticCurveTo(lx,46,lx+w,44);c.quadraticCurveTo(lx+w*.8,46+h*1.25,lx,46+h*1.25);c.quadraticCurveTo(lx-w*.8,46+h*1.25,lx-w,44)}else c.ellipse(lx,54,w*.8,h*.6,0,0,7);c.fillStyle='#7d1f27';c.fill();if(o.big)rr(lx-w*.75,45,w*1.5,8,3,'#fff')}
  else if(mt=='smile'){c.beginPath();c.arc(lx,36,22,.35,Math.PI-.35);c.lineWidth=7;c.lineCap='round';c.strokeStyle='#7d1f27';c.stroke()}
  else line([[lx-17,55],[lx+17,mt=='skew'?47:55]],7,'#7d1f27')});
 if(o.armsFront){arm(-1,o.L||[12,4]);arm(1,o.R||[12,4])}
 if(o.after)o.after(o);
})}
// paper grain, drawn once
const grain=document.createElement('canvas');grain.width=540;grain.height=960;{const g=grain.getContext('2d'),d=g.createImageData(540,960);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;const v=s%256;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=17}g.putImageData(d,0,0)}
function finish(){c.globalCompositeOperation='overlay';c.drawImage(grain,0,0,W,H);c.globalCompositeOperation='source-over';txt('Daily English',540,1812,30,'rgba(255,255,255,.75)',{f:'B',w:800,halo:'rgba(20,16,40,.45)',hw:6})}
const blink=(t,o=0)=>((t+o)%2.9)<.11;
