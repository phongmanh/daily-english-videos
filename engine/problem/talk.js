// The talking scene, filled from problems/<name>.json: A says it wrong, B imagines it literally (gags.js), then the fix.
const CAST={
 mai:{hair:'bob',shirt:'#f4efe2',stripe:'#e2574a',pants:'#234a52'},
 ben:{hair:'short',hc:'#8a4a22',skin:'#f2c4a0',shirt:'#2f6fd0',pants:'#3b3340'},
 hoa:{hair:'bun',shirt:'#c23f7a',pants:'#2b2f63',long:1},
 nam:{hair:'short',shirt:'#f28b2e',pants:'#2f3a63'},
 linh:{hair:'long',shirt:'#ffc933',pants:'#2b2f63',shoe:RED},
 tom:{hair:'messy',hc:'#b5652b',skin:'#f2c4a0',shirt:'#1f8f7a',pants:'#3b3340',long:1}};
// Places. Keep the top 640 px plain: the words sit there.
const plant=(x,y,s)=>at(x,y,s,0,()=>{poly([[-60,-110],[60,-110],[44,0],[-44,0]],'#c9674a');[-70,-35,0,35,70].forEach((a,i)=>at(0,-105,1,a*Math.PI/180,()=>el(0,-95,26,90,i%2?'#2f8f5f':'#237a50')))});
const PLACES={
 home(t){c.fillStyle='#8fcfc0';c.fillRect(0,0,W,H);c.fillStyle='#79bbab';c.fillRect(0,1420,W,40);c.fillStyle='#d9a066';c.fillRect(0,1460,W,460);for(let i=0;i<5;i++){c.fillStyle='#c98e55';c.fillRect(0,1500+i*92,W,6)}
  rr(390,1050,300,250,8,'#fff6df');rr(408,1068,264,214,4,'#bfe6ff');poly([[408,1282],[500,1160],[570,1230],[620,1180],[672,1282]],'#2f8f5f');el(618,1112,24,24,YEL);plant(540,1500,.95)},
 kitchen(t){c.fillStyle='#ffd27a';c.fillRect(0,0,W,H);for(let i=0;i<12;i++)for(let j=0;j<4;j++)if((i+j)%2){c.fillStyle='#fbe3ae';c.fillRect(i*90,1060+j*70,90,70)}
  c.fillStyle='#e2574a';c.fillRect(0,1340,W,170);c.fillStyle='#fff6df';c.fillRect(0,1318,W,30);for(let i=0;i<4;i++){rr(30+i*265,1372,225,112,6,'#c9463b');el(142+i*265,1396,9,9,YEL)}
  rr(445,1228,190,92,14,'#6d7f8a');rr(425,1222,230,18,9,'#566670');for(let i=0;i<3;i++){const p=(t*.5+i*.33)%1;c.globalAlpha=(1-p)*.7;el(500+i*40+Math.sin(p*6+i)*8,1200-p*110,16+p*14,16+p*14,'#fff');c.globalAlpha=1}
  c.fillStyle='#b9ad9c';c.fillRect(0,1510,W,410);for(let i=0;i<8;i++){c.fillStyle='#aa9d8b';c.fillRect(i*150,1510,5,410)}},
 street(t){c.fillStyle='#9fdcea';c.fillRect(0,0,W,H);[[180,740,1],[860,720,.8]].forEach(([x,y,s],i)=>at(x+Math.sin(t*.5+i)*16,y,s,0,()=>{el(-60,0,60,40,'#fff');el(10,-24,76,56,'#fff');el(80,0,60,40,'#fff')}));
  [[0,190,'#f0b23c',480],[180,190,'#7fb9a2',600],[360,180,'#f4ead2',430],[530,180,'#e2805c',560],[700,190,'#fbd46a',460],[880,220,'#6f9fd0',540]].forEach(([x,w,q,h],i)=>{const g=1500;c.fillStyle=q;c.fillRect(x,g-h,w,h);c.fillStyle=mix(q,'#1c1830',.22);c.fillRect(x,g-h,w,20);for(let y=g-h+50;y<g-230;y+=150){rr(x+w/2-38,y,76,88,[i%2*38,i%2*38,0,0],'#234a52');c.fillStyle=mix(q,'#1c1830',.32);c.fillRect(x+20,y+88,w-40,9)}rr(x+18,g-160,w-36,160,4,mix(q,'#1c1830',.5))});
  c.fillStyle='#cfc4b2';c.fillRect(0,1500,W,170);c.fillStyle='#57535f';c.fillRect(0,1670,W,250);for(let i=0;i<5;i++)rr(20+i*240,1760,140,16,4,CREAM)},
 cafe(t){c.fillStyle='#e9a184';c.fillRect(0,0,W,H);c.fillStyle='#7a3f35';c.fillRect(0,1430,W,490);for(let i=0;i<7;i++){c.fillStyle='#6c362d';c.fillRect(i*170-20,1430,6,490)}
  c.fillStyle='#c97f63';c.fillRect(0,1400,W,30);
  rr(400,1010,280,190,8,'#234a52');txt('CÀ PHÊ',540,1088,52,CREAM);txt('sữa đá  25k',540,1146,34,YEL,{f:'B',w:800});
  rr(440,1420,200,26,13,RED);rr(526,1440,28,170,6,'#a3271f');rr(470,1600,140,20,10,'#a3271f');poly([[506,1420],[574,1420],[582,1330],[498,1330]],'#fff9');poly([[505,1418],[575,1418],[580,1356],[500,1356]],'#7a4a2c');line([[545,1400],[566,1290]],8,RED)},
 office(t){c.fillStyle='#b9c7f0';c.fillRect(0,0,W,H);c.fillStyle='#9fb0e2';c.fillRect(0,1430,W,40);c.fillStyle='#5d6aa8';c.fillRect(0,1470,W,450);
  rr(380,1000,320,220,8,'#fff');rr(396,1016,288,188,4,'#dfe7ff');line([[420,1170],[490,1110],[550,1140],[650,1050]],10,RED);rr(400,1400,280,24,8,'#c98e55');rr(420,1424,20,190,4,'#a87040');rr(640,1424,20,190,4,'#a87040');rr(470,1300,140,92,8,INK);rr(480,1310,120,70,3,'#8fd6e4');rr(525,1390,30,12,3,INK)}};
// Big words. "|" makes two lines. Returns the lines' boxes, for the red strike.
function big(s,col,o={}){const L=s.split('|'),two=L.length>1,sz=two?112:132,ys=two?[395,512]:[440],sh=o.shake||0;const q=o.k===undefined?1:o.k;
 at(540,two?455:440,.72+.28*q,0,()=>L.forEach((l,i)=>{const w=txt(l,sh,ys[i]-(two?455:440),sz,col,{max:960});L[i]=[w,ys[i]]}));if(o.sub)txt(o.sub,540,two?596:542,54,o.subCol||col,{f:'B',w:800,max:940});return L}
function bubble(k,fn,t){if(k<=0)return;at(560,828,k*1.13,Math.sin(t*1.6)*.01,()=>{[[-190,30,105],[-120,-80,100],[10,-105,115],[140,-75,105],[205,30,100],[100,95,100],[-60,100,105]].forEach(a=>el(...a.slice(0,2),a[2],a[2]*.92,'#fff'));rr(-210,-90,420,190,60,'#fff');c.beginPath();c.rect(-300,-215,600,372);c.clip();fn()});
 if(k>.6){el(742,1016,22,18,'#fff');el(738,1052,12,10,'#fff')}}
function talk(t,D,T){const M=D.m,P=T.dark?CREAM:INK,A=CAST[T.a],B=CAST[T.b];PLACES[T.place](t);
 const bad=t<M.say[0],asked=t>=M.gag[0]-.12,shock=asked&&bad,ok=t>=M.good[0]-.1,turn=t>=M.turn[0],done=t>=M.ans[0];
 const nar=['say','ex1','ex2','ans'].reduce((a,k)=>Math.max(a,env(M,k,t)),0),mA=Math.max(env(M,'ask',t),nar),mB=env(M,'react',t),loop=t>D.dur-.25;
 const cheer=done&&!loop?eo((t-M.ans[0])/.3):0,wv=Math.sin(t*12)*8;
 // B first, then A
 person(822,1650,1,{...B,look:turn?0:-14,lookY:shock?-6:0,eyes:shock&&!loop?'wide':blink(t,.7)?'blink':ok?'happy':'dot',brow:shock?-14:0,browT:shock?-5:0,mouth:mB,mood:shock?'skew':'smile',tilt:shock?-.09:0,L:[lerp(shock?26:14,140+wv,cheer),lerp(shock?118:8,168+wv,cheer)],R:[lerp(14,140-wv,cheer),lerp(8,168-wv,cheer)],bob:Math.sin(t*3)*2-cheer*Math.abs(Math.sin(t*7))*16});
 const talkA=t<M.ask[1]||(t>=M.say[0]&&!turn),upset=t>=M.wrong[0]-.1&&bad;
 person(262,1650,1,{...A,look:turn?0:14,eyes:upset?'wide':blink(t,1.3)?'blink':ok?'happy':'dot',brow:upset?-8:0,mood:upset?'flat':'smile',mouth:mA,L:[lerp(14,140+wv,cheer),lerp(6,168+wv,cheer)],R:[lerp(talkA?34:16,140-wv,cheer),lerp(talkA?112+wv*.6:8,168-wv,cheer)],bob:Math.sin(t*3+1)*2-cheer*Math.abs(Math.sin(t*7+1))*16});
 bubble(back(ramp(t,M.gag[0]-.12,.3))*(1-eo(ramp(t,M.say[0],.2))),()=>GAGS[T.gag||T.name](t-M.gag[0],A,B),t);
 if(bad||loop){const w=t>=M.wrong[0]&&t<M.wrong[0]+.3?Math.sin(t*90)*12:0;tag(T.tag||'Bạn có hay nói câu này?',250,loop||t<M.wrong[0]?YEL:RED,loop||t<M.wrong[0]?INK:'#fff');
  const L=big('“'+T.wrong_show+'”',P,{shake:w,sub:T.wrong_vi});if(!loop)L.forEach(([w2,y],i)=>strike(540,y-46,w2,ramp(t,M.wrong[0]+i*.12,.22)))}
 else if(!turn){tag('Nói đúng là:',250,'#1f6b5c','#fff');big(T.right_show,P,{k:ok?back((t-M.good[0]+.1)/.3):.6,sub:ok?T.right_vi:''});
  T.examples.forEach((e,i)=>{const k=back(ramp(t,M['ex'+(i+1)][0]-.12,.3));if(k>0)at(540,745+i*165,k,i?.008:-.008,()=>{rr(-440,-72,880,146,16,'#fff');rr(-440,-72,16,146,[16,0,0,16],i?RED:'#1f6b5c');txt(e.en,0,-4,58,INK,{max:810});txt(e.vi,0,50,38,'#5a566c',{f:'B',w:800,max:810})})})}
 else{const e=t>=M.end[0]-.05;tag(e?'Theo dõi để học mỗi ngày':done?'Chuẩn!':'Đến lượt bạn!',250,done?'#1f6b5c':RED,'#fff');big(done?T.quiz.answer_show:T.quiz.blank,P,{k:done?back((t-M.ans[0])/.3):1,sub:'“'+T.quiz.vi+'”'});bar(t,M.count,680,'rgba(28,24,48,.18)',RED)}
 finish()}
