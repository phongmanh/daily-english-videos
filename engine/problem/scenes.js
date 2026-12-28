// Hand-made scenes. Each one draws the whole frame at time t; D.m holds the timing marks from sound.py.
const S={};
/* ---------- 1. open the light ---------- */
S['open-the-light']=(t,D)=>{const M=D.m,on=t>=M.lit[0]&&t<M.dark[0],broken=t>=M.open[0]&&t<M.say[0];
 // room
 const NT=!on;c.fillStyle=NT?'#8f9ae6':'#f0b23c';c.fillRect(0,0,W,H);c.fillStyle=NT?'#8088d8':'#f7cf73';c.fillRect(0,0,W,640);c.fillStyle=NT?'#6a74c4':'#d99427';c.fillRect(0,640,W,20);c.fillStyle=NT?'#7580d0':'#dd9a2b';c.fillRect(0,1430,W,60);
 c.fillStyle='#c9674a';c.fillRect(0,1490,W,430);
 for(let r=0;r<5;r++)for(let i=-7;i<8;i++){if((i+r)%2)continue;const y0=1490+r*r*14+r*46,y1=1490+(r+1)**2*14+(r+1)*46,a=1+r*.28,b=1+(r+1)*.28;poly([[540+i*110*a,y0],[540+(i+1)*110*a,y0],[540+(i+1)*110*b,y1],[540+i*110*b,y1]],'#efd2a2')}
 // window with shutters
 rr(70,900,350,440,6,'#1f6b5c');rr(96,926,298,388,2,'#1a2f63');el(152,985,34,34,'#ffeeb8');el(139,978,30,30,'#1a2f63');line([[245,926],[245,1314]],14,'#1f6b5c');line([[96,1120],[394,1120]],14,'#1f6b5c');
 // air con
 const ac=t>=M.ac[1]-.15&&t<M.dark[0];rr(80,735,330,118,20,'#fbf7ec');rr(80,815,330,38,[0,0,20,20],'#d9d6cc');rr(104,ac?838:826,282,ac?22:12,6,ac?'#7f8a96':'#b8b8b4');el(380,765,7,7,ac?'#28b463':'#b8b8b4');
 if(ac)for(let i=0;i<4;i++){const p=((t*1.3+i*.27)%1);c.globalAlpha=Math.sin(p*Math.PI)*.9;c.beginPath();const x=125+i*78,y=872+p*70;c.moveTo(x,y);c.bezierCurveTo(x+22,y+18,x-22,y+36,x,y+56);c.lineWidth=9;c.strokeStyle='#fff';c.lineCap='round';c.stroke();c.globalAlpha=1}
 // switch
 rr(478,1150,64,92,10,'#fbf7ec');rr(494,on?1166:1194,32,32,6,on?'#e2352b':'#8f8b85');
 // light cone
 if(on){const g=c.createRadialGradient(590,850,30,590,850,900);g.addColorStop(0,'rgba(255,248,190,.95)');g.addColorStop(.25,'rgba(255,238,150,.5)');g.addColorStop(1,'rgba(255,230,120,0)');c.fillStyle=g;c.fillRect(0,0,W,H)}
 // lamp
 const LX=590,LY=800,k=broken?back((t-M.open[0])/.3):0,sw=broken?Math.sin(t*22)*.05*Math.exp(-(t-M.open[0])*2):Math.sin(t*1.5)*.012;
 rr(LX-46,640,92,24,8,INK);line([[LX,650],[LX,LY-58]],9,INK);
 at(LX,LY,1,sw,()=>{
  if(k>0){c.beginPath();for(let i=0;i<=40;i++){const a=i/40;c.lineTo(Math.sin(a*34)*24,-40+a*(150+18*Math.sin(t*24)*Math.exp(-(t-M.open[0])*3))*k)}c.lineWidth=7;c.strokeStyle='#8d99a8';c.stroke()}
  el(0,46+k*112,34,38,on?'#fffbe0':'#cfd3c4');rr(-14,2+k*112,28,18,4,'#7a7f86');
  [-1,1].forEach(d=>at(d*k*(d<0?84:50),k*20,1,d*k*.65,()=>{c.beginPath();c.moveTo(0,-62);c.lineTo(d*30,-62);c.quadraticCurveTo(d*50,-6,d*138,34);c.lineTo(0,34);c.closePath();c.fillStyle=d<0?'#1f8f7a':'#187463';c.fill();line([[0,34],[d*138,34]],9,'#0f5247')}))});
 // friend on the red stool
 poly([[692,1620],[727,1470],[932,1470],[967,1620],[922,1620],[898,1510],[762,1510],[738,1620]],'#c4261d');rr(712,1448,236,40,12,RED);
 const up=broken||t<M.ok[0]?1:0,reach=t<M.ok[0]?0:t<M.say[0]?eo((t-M.ok[0])/.3):1-eo((t-M.say[0])/.35);
 const mB=Math.max(env(M,'ok',t),env(M,'isopen',t)),conf=t>M.open[0]&&t<M.say[0];
 person(830,1456,1,{shirt:'#2f6fd0',pants:'#3b3340',hair:'short',hc:'#8a4a22',skin:'#f2c4a0',look:conf?-4:-14,lookY:conf?0:t<M.say[0]?-8:0,eyes:conf?'wide':blink(t,.7)?'blink':on?'happy':'dot',brow:conf?-14:0,browT:conf?-5:0,mouth:mB,mood:conf?'skew':'smile',tilt:conf?-.1:0,L:[lerp(14,138,reach),lerp(8,152,reach)],R:[lerp(14,34,reach),lerp(8,conf?120:20,reach)],bob:Math.sin(t*3)*2});
 // asker
 const mA=Math.max(env(M,'ask',t),env(M,'off',t)),press=Math.max(ramp(t,M.say[1]-.3,.25)*(1-ramp(t,M.lit[0]+.25,.3)),ramp(t,M.off[1]-.35,.3)),face=broken||(t>=M.wrong[0]&&t<M.say[0]);
 person(285,1640,1,{shirt:'#f4efe2',stripe:'#e2574a',pants:'#234a52',hair:'bob',look:14,lookY:broken?-8:-3,eyes:face?'flat':blink(t,1.2)?'blink':on?'happy':'dot',mood:face?'flat':'smile',mouth:mA,brow:face?4:0,L:[14,6],R:[lerp(16,104,press),lerp(10,116,press)],bob:Math.sin(t*3+1)*2});
 // night
 let dk=on?0:1;if(t>=M.lit[0]&&t<M.lit[0]+.16)dk=[.0,.75,0,.4,0][Math.floor((t-M.lit[0])*30)]||0;
 if(dk){c.globalCompositeOperation='multiply';c.globalAlpha=dk;c.fillStyle='#4a55b8';c.fillRect(0,0,W,H);c.globalCompositeOperation='source-over';c.globalAlpha=.16*dk;c.fillStyle='#0c1048';c.fillRect(0,0,W,640);c.globalAlpha=.22*dk;poly([[330,1500],[640,1500],[860,1840],[440,1840]],'#cfe0ff');c.globalAlpha=1;el(152,985,34,34,'#ffeeb8');el(139,978,30,30,'#07103f')}
 // words
 const col=on?INK:CREAM;
 if(t<M.say[0]||t>=M.dark[1]-.0){tag('Bạn có hay nói câu này?',262,YEL,INK);
  const sh=t>M.wrong[0]&&t<M.wrong[0]+.3?Math.sin(t*90)*12:0;const w=txt('“Open the light”',540+sh,430,132,CREAM,{max:960});
  txt(t<M.open[0]?'= mở đèn ???':'open = mở ra (tháo ra)',540,530,54,'#cfd6ff',{f:'B',w:800});strike(540+sh,385,w,ramp(t,M.wrong[0],.25))}
 else if(t<M.door[0]){const k=on?back((t-M.lit[0])/.3):1;tag('Nói đúng là:',262,on?INK:YEL,on?CREAM:INK);at(540,430,on?.86+.14*k:.86,0,()=>txt('Turn on the light',0,0,132,col,{max:960}));if(on)txt('bật đèn / mở đèn',540,530,54,INK,{f:'B',w:800})}
 else if(t<M.turn[0]){const k1=back(ramp(t,M.door[0]-.02,.3)),k2=back(ramp(t,M.fan[0]-.05,.3));
  if(k1>0)at(300,430,k1,-.015,()=>{rr(-205,-215,410,440,18,CREAM);const o=eio(ramp(t,M.door[0]+.25,.6));rr(-72,-178,144,230,4,'#3a2a24');poly([[-72,-178],[lerp(72,-10,o),lerp(-178,-196,o)],[lerp(72,-10,o),lerp(52,78,o)],[-72,52]],'#c9674a');el(lerp(52,-24,o),-55,8,8,YEL);txt('open',0,140,78,'#1f6b5c');txt('cửa, hộp, sách',0,192,37,INK,{f:'B',w:800})});
  if(k2>0)at(775,430,k2,.015,()=>{rr(-205,-215,410,440,18,CREAM);line([[0,-60],[0,58]],14,INK);rr(-55,48,110,18,9,INK);el(0,-80,86,86,'#d6e4e4');const sp=(t-M.fan[0])*16;for(let i=0;i<3;i++)at(0,-80,1,sp+i*2.094,()=>el(38,0,38,19,'#2f6fd0'));el(0,-80,15,15,INK);txt('turn on',0,140,78,RED);txt('quạt, đèn, tivi',0,192,37,INK,{f:'B',w:800})})}
 else if(t<M.off[0]-.05){const a=t>=M.ac[0];tag(a?'Chuẩn!':'Đến lượt bạn: “Mở máy lạnh đi!”',262,a?'#1f6b5c':INK,CREAM);
  if(a)at(540,430,.9+.1*back((t-M.ac[0])/.3),0,()=>txt('Turn on the AC!',0,0,132,INK,{max:960}));else txt('_____ the AC!',540,430,128,INK,{max:960});bar(t,M.count,500,'rgba(28,24,48,.2)',RED)}
 else{tag('Theo dõi để học mỗi ngày',262,on?INK:YEL,on?CREAM:INK);txt('Turn off the light',540,430,132,col,{max:960});txt('tắt đèn',540,530,54,on?INK:'#cfd6ff',{f:'B',w:800})}
 finish()};
/* ---------- 2. very happy ---------- */
S['very-happy']=(t,D)=>{const M=D.m,L=[0,760,1750,3900];const lift=(k,d)=>back(ramp(t,M[k][0]-.12,d));
 let h=0;h=lerp(h,L[1],lift('w1',.6));if(t>M.w2[0]-.12)h=lerp(L[1],L[2],lift('w2',.65));if(t>M.w3[0]-.12)h=lerp(L[2],L[3],eio(ramp(t,M.w3[0]-.12,1.1)));
 if(t>M.fall[0])h=L[3]*(1-eio(ramp(t,M.fall[0],.6)));
 const stops=[[0,'#8fd6e4'],[900,'#4ba3de'],[1900,'#3457b4'],[2700,'#1f2164'],[5400,'#0f0f33']],sky=v=>{v=cl(v,0,5400);for(let i=1;i<5;i++)if(v<=stops[i][0])return mix(stops[i-1][1],stops[i][1],(v-stops[i-1][0])/(stops[i][0]-stops[i-1][0]))};
 const g=c.createLinearGradient(0,0,0,H);for(let i=0;i<=6;i++)g.addColorStop(i/6,sky(h+(1-i/6)*1300-100));c.fillStyle=g;c.fillRect(0,0,W,H);
 const Y=(v,p=1)=>1640-(v-h)*p; // world height to screen
 // stars
 for(let i=0;i<70;i++){const y=Y(2350+(i*137%2900)),x=(i*389)%1080;if(y>-20&&y<H){c.globalAlpha=cl((h-1500)/900)*(.55+.45*Math.sin(t*4+i));el(x,y,i%5?4:7,i%5?4:7,'#fff3c4')}}c.globalAlpha=1;
 // sun-lit clouds
 [[180,900,1],[900,1180,1.2],[420,1500,.9],[930,1960,1.3],[140,2130,1.1],[620,2420,.9]].forEach(([x,v,s],i)=>at(x+Math.sin(t*.5+i)*20,Y(v),s,0,()=>{const q=v>1800?'#c9d5f4':'#ffffff';el(-70,0,70,46,q);el(0,-30,88,66,q);el(80,0,76,48,q);rr(-130,0,280,46,23,q)}));
 // kite and birds
 const ky=Y(1010),kx=830+Math.sin(t*1.4)*24;if(ky>-300&&ky<H+300){line([[kx,ky],[kx-120,ky+330],[560,Y(0)]],4,'#ffffffaa');at(kx,ky,1,.35+Math.sin(t*2)*.08,()=>{poly([[0,-95],[62,0],[0,95],[-62,0]],RED);poly([[0,-95],[62,0],[0,0]],YEL);poly([[0,95],[-62,0],[0,0]],YEL);line([[0,95],[-20+Math.sin(t*6)*14,150],[14,200]],8,'#1f6b5c')})}
 // moon
 const my=Y(3860);if(my<H+500){const G=c.createRadialGradient(540,my+260,250,540,my+260,640);G.addColorStop(0,'rgba(255,236,160,.5)');G.addColorStop(1,'rgba(255,236,160,0)');c.fillStyle=G;c.fillRect(0,0,W,H);el(540,my+260,370,370,'#ffe28a');[[400,120,58],[640,180,40],[560,340,72],[330,300,34],[730,330,46]].forEach(a=>el(a[0],my+a[1]-20,a[2],a[2]*.86,'#f0c65e'))}
 // street of tube houses
 const gy=Y(0);if(gy<H+1100){[[0,190,'#f0b23c',560],[180,170,'#7fb9a2',700],[340,200,'#f4ead2',500],[530,180,'#e2805c',660],[700,190,'#fbd46a',540],[880,220,'#6f9fd0',620]].forEach(([x,w,q,hh],i)=>{c.fillStyle=q;c.fillRect(x,gy-hh-40,w,hh+100);c.fillStyle=mix(q,'#1c1830',.22);c.fillRect(x,gy-hh-40,w,22);
   for(let f=0;f<3;f++){const y=gy-hh+30+f*165;if(y>gy-190)break;rr(x+w/2-42,y,84,96,[f%2*40,f%2*40,0,0],'#234a52');line([[x+w/2,y],[x+w/2,y+96]],6,q);c.fillStyle=mix(q,'#1c1830',.32);c.fillRect(x+18,y+96,w-36,10);for(let j=0;j<6;j++)c.fillRect(x+24+j*(w-54)/5,y+66,6,34)}
   if(i%2)rr(x+w/2-40,gy-hh-92,80,54,12,'#b9c4cc')
   rr(x+16,gy-150,w-32,190,4,mix(q,'#1c1830',.5));if(i%3==0){for(let j=0;j<5;j++)poly([[x+6+j*(w-12)/5,gy-172],[x+6+(j+1)*(w-12)/5,gy-172],[x+(j+1)*(w)/5,gy-120],[x+j*w/5,gy-120]],j%2?CREAM:RED)}});
  rr(1000,gy-760,20,820,4,'#6d6a72');for(let i=0;i<4;i++){c.beginPath();c.moveTo(1010,gy-735+i*18);c.quadraticCurveTo(520,gy-640+i*26,-10,gy-745+i*20);c.lineWidth=5;c.strokeStyle=INK;c.stroke()}
  c.fillStyle='#b9ad9c';c.fillRect(0,gy+20,W,60);c.fillStyle='#57535f';c.fillRect(0,gy+80,W,900);for(let i=0;i<5;i++)rr(20+i*240,gy+170,140,16,4,CREAM)}
 // the person
 const flat=t<M.w1[0]-.12||t>M.fall[1]-.12,mo=t>=M.w3[0]&&!flat,wt=t-(M.w1[0]),mth=['flat','w1','w2','w3'].reduce((a,k)=>Math.max(a,env(M,k,t)),0),air=cl(h/500);
 const hop=flat?0:Math.sin(t*(mo?2.4:7))*(mo?16:12);const px=540+(mo?Math.sin(t*1.2)*40:0);
 const ts=t>M.w1[0]-.12&&t<M.w1[0]+.1?.06:0, spin=t>M.w2[0]-.12&&t<M.fall[0]&&!mo?Math.sin((t-M.w2[0])*6)*.12:mo?Math.sin(t*1.6)*.12:0;
 const lvl=t<M.w2[0]-.12?1:t<M.w3[0]-.12?2:3,wv=Math.sin(t*14)*12;
 if(!flat&&!mo&&t<M.fall[0])for(let i=0;i<9;i++){const x=(i*271)%1000+40,l=120+i*17%90,sp=cl(1-Math.min(Math.abs(t-M.w1[0]-.1),Math.abs(t-M.w2[0]-.1))/.35);c.globalAlpha=.6*sp;line([[x,700+i*97],[x,700+i*97+l]],8,'#fff')}c.globalAlpha=1;
 person(px,(mo?1500:1640)-hop*air-(mo?0:air*40),1.12,{rot:spin,shirt:'#ffc933',pants:'#2b2f63',shoe:RED,hair:'long',armsFront:flat,eyes:flat?(blink(t,2)?'blink':'flat'):blink(t)?'blink':lvl==1?'dot':'happy',mood:flat?'flat':'smile',big:!flat,mouth:flat?mth*.5:Math.max(.55,mth),brow:flat?2:-10,
  L:flat?[10,4]:lvl==1?[70,140]:[140+wv,168+wv],R:flat?[-2,128]:lvl==1?[70,140]:[140-wv,168-wv],legs:flat?null:lvl==1?[[-14,-24],[14,-24]]:[[-62,-50+wv],[40,-96-wv]],bob:flat?Math.sin(t*3)*1.5:0,
  after:o=>{if(flat)at(o.hR[0]-4,o.hR[1]-26,1,-.15,()=>{rr(-26,-48,52,92,9,INK);rr(-20,-41,40,76,4,'#bfe6ff')})}});
 // message bubble
 const mk=t<M.really[0]?1:1-ramp(t,M.wrong[0],.2);if(mk>0&&flat||t>M.fall[0]+.4){const q=flat&&t<5?mk:ramp(t,M.fall[0]+.4,.2);at(770,790,q,.03,()=>{rr(-215,-62,430,128,30,'#fff');poly([[-120,50],[-60,60],[-150,130]],'#fff');txt('You got the job!',0,2,50,INK,{max:390});txt('Bạn được nhận việc rồi!',0,45,29,'#5a566c',{f:'B',w:800})})}
 // words
 const dkc=cl((h-500)/500),col=h<500?INK:'#ffffff',sub=h<500?'#26425c':'#fff0b8';
 if(t<M.w1[0]-.1||t>M.fall[0]+.35){tag('Đừng nói hoài câu này!',262,RED,'#fff');const sh=t>M.wrong[0]&&t<M.wrong[0]+.3?Math.sin(t*90)*12:0,w=txt('“I’m very happy”',540+sh,430,132,INK,{max:960});txt('Đúng, nhưng nghe hơi nhạt',540,530,52,INK,{f:'B',w:800});if(t<5)strike(540+sh,385,w,ramp(t,M.wrong[0],.25))}
 else if(t<M.turn[0]){const i=lvl,k=['w1','w2','w3'][i-1],a=[['I’m delighted!','rất vui mừng (lịch sự)'],['I’m thrilled!','vui sướng, phấn khích'],['I’m over the moon!','vui như lên mây']][i-1],q=back((t-M[k][0]+.1)/.28);
  tag(['Vui','Vui hơn nữa','Vui hết cỡ'][i-1],262,YEL,INK);at(540,430,.7+.3*q,0,()=>txt(a[0],0,0,[136,146,140][i-1],'#fff',{max:970,halo:'#1c1830',hw:18}));txt(a[1],540,530,54,'#fff',{f:'B',w:800,halo:'#1c1830',hw:12})}
 else if(t<M.fall[0]){tag('Đến lượt bạn: bạn vừa thi đậu!',262,YEL,INK);const e=t>=M.end[0];txt(e?'Viết vào bình luận nhé':'I’m _________ !',540,430,e?84:136,'#fff',{max:930,f:e?'B':'P',w:e?800:400});
  txt('delighted  ·  thrilled  ·  over the moon',540,e?530:590,44,'#fff0b8',{f:'B',w:800,max:940});bar(t,M.count,490,'rgba(255,255,255,.25)',YEL)}
 finish()};
/* ---------- 3. I'm fine, thank you ---------- */
S['im-fine-thank-you']=(t,D)=>{const M=D.m;c.fillStyle='#a8d3cb';c.fillRect(0,0,W,H);c.fillStyle='#8cbcb4';c.fillRect(0,1200,W,720);c.fillStyle='#6fa29b';c.fillRect(0,1192,W,14);
 // window light and ceiling fan
 c.globalAlpha=.28;poly([[700,760],[1080,760],[1080,1500],[860,1500]],'#fff');c.globalAlpha=1;
 // board
 rr(46,196,988,560,10,'#8a5a34');rr(66,216,948,520,4,'#1d5a49');c.globalAlpha=.035;for(let i=0;i<9;i++)line([[90+i*100,730],[190+i*100,230]],46,'#fff','butt');c.globalAlpha=1;rr(150,748,780,22,5,'#6e4527');rr(200,740,64,12,4,'#fff');rr(290,740,44,12,4,'#ffd8d0');
 const who={a1:[6,'#f28b2e'],a2:[5,'#c23f7a'],a3:[7,'#3a57b8']},cur=['a1','a2','a3'].find((k,i)=>t>=M['q'+(i+1)][0]&&t<(M['q'+(i+2)]||M.turn)[0]),said=cur&&t>=M[cur][0]-.1;
 const ch=env(M,'chorus',t),turn=t>=M.turn[0];
 const rows=[[1130,.66,250],[1395,.8,300],[1700,.95,330]];
 rows.forEach(([y,s,dx],r)=>{for(let i=0;i<3;i++){const id=r*3+i,k=Object.keys(who).find(q=>who[q][0]==id),act=k&&k==cur&&said,p=act?back((t-M[k][0]+.1)/.3):0,x=540+(i-1)*dx,girl=(i+r)%2;
   const done=k&&t>=M[k][0]-.1&&t<M.end[1]+.05,sx=1+.03*ch;
   const o={noLegs:1,skin:'#e8ac7c',hair:girl?'bob':'short',shirt:'#fdfdf8',scarf:1,mouth:ch,bob:-ch*10+(t<M.ok[0]?0:Math.sin(t*2.6+(turn?id:0))*2),eyes:blink(t,t<M.ok[0]?2:id*.6)?'blink':'dot',L:[16,-10],R:[16,-10],look:0};
   if(act)o.noLegs=0;if(done){o.scarf=0;o.shirt=who[k][1];o.long=1;o.eyes=k=='a3'?'flat':'happy';o.mouth=env(M,k,t);if(k=='a1')o.phones='#1c1830',o.R=[150,175];if(k=='a2'){o.hair='bun';o.R=[60,150]}if(k=='a3'){o.hair='messy';o.mood='flat';o.tilt=.14;o.browT=6}if(!act)o.R=[16,-10]}
   else if(cur&&said){o.look=(540+(who[cur][0]%3-1)*300-x)*.03;o.eyes=o.eyes=='blink'?'blink':'wide'}
   else if(turn){o.eyes=o.eyes=='blink'?'blink':'wide';if(t>M.end[0]&&!done)o.eyes='happy'}
      person(x,y+225*s-p*105*s,s*sx,o)}
  c.fillStyle='#a86a3a';c.fillRect(0,y,W,34*s+8);c.fillStyle='#8a5330';c.fillRect(0,y+34*s+8,W,r==2?300:135*s);for(let i=0;i<4;i++){c.fillStyle='#6e4025';c.fillRect(540+(i-1.5)*dx*1.02-6,y+34*s+8,12,r==2?300:135*s)}
  for(let i=0;i<3;i++){const x=540+(i-1)*dx;at(x+66*s,y-2,s,0,()=>{poly([[-64,8],[44,8],[60,24],[-56,24]],'#fff');line([[-34,16],[34,16]],3,'#7aa0d8')})}});
 // board writing
 const CH='#fbfbef',f=(a,b,y=0)=>{};
 if(t<M.q1[0]||t>=D.dur-.02){tag('Ai học tiếng Anh cũng từng nói câu này!',292,YEL,INK);const w=['I’m fine,','thank you.'],k=ramp(t,M.chorus[0],M.chorus[1]-M.chorus[0]);
  txt('“I’m fine, thank you.',540,450,104,k>0?CH:CH,{max:900});txt('And you?”',540,570,104,CH);const ok=ramp(t,M.ok[0],.25);if(ok>0&&t<M.q1[0])txt('Đúng, nhưng nghe như đọc sách giáo khoa',540,680,42,'#ffd76a',{f:'B',w:800,max:900})}
 else if(!turn){if(!said)txt('How are you?',540,500,128,CH);else{tag('How are you?',292,CH,'#1d5a49');const a={a1:['Pretty good! You?','Khá ổn! Còn bạn?'],a2:['Not bad, thanks!','Cũng ổn, cảm ơn nha!'],a3:['A bit tired, actually.','Thật ra hơi mệt.']}[cur],q=back((t-M[cur][0]+.1)/.28);at(540,490,.75+.25*q,0,()=>txt(a[0],0,0,120,YEL,{max:890}));txt(a[1],540,610,58,CH,{f:'B',w:800})}}
 else{const e=t>=M.end[0];tag(e?'Viết câu của bạn vào bình luận':'Đến lượt bạn, trả lời đi!',292,YEL,INK);txt('How are you?',540,460,128,CH);txt('Pretty good  ·  Not bad  ·  A bit tired',540,560,46,'#ffd76a',{f:'B',w:800,max:890});bar(t,M.count,640,'rgba(255,255,255,.2)',YEL)}
 finish()};
