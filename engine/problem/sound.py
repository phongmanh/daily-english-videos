"""Sound for a "problem" Short: voices (Kokoro), sound effects and music, plus the timing marks the pictures follow."""
import numpy as np
from engine.voice import _model, SR

FPS=30
_rng=np.random.default_rng(3)
_said={}

def say(v,t,sp=1.0):
    """One spoken line, trimmed and at an even level."""
    if (v,t,sp) not in _said:
        a,_=_model().create(t,voice=v,speed=sp,lang="en-us"); a=a.astype(np.float32)
        idx=np.where(np.abs(a)>0.012)[0]; a=a[max(0,idx[0]-400):idx[-1]+1400]
        _said[(v,t,sp)]=a/np.abs(a).max()*0.8
    return _said[(v,t,sp)]

def T(d): return np.arange(int(d*SR))/SR
def click(): x=T(.09); return (_rng.normal(0,1,len(x))*np.exp(-x*160)*.5+np.sin(2*np.pi*1900*x)*np.exp(-x*90)*.5)*.8
def pop(): x=T(.12); return np.sin(2*np.pi*(320*x+2600*x*x))*np.exp(-x*30)*.55
def buzz(): x=T(.38); s=np.sign(np.sin(2*np.pi*118*x))*.5+np.sign(np.sin(2*np.pi*123*x))*.5; s=np.convolve(s,np.ones(9)/9,'same'); return s*np.clip((.38-x)/.08,0,1)*np.clip(x/.01,0,1)*.3
def ding(): x=T(.9); return sum(np.sin(2*np.pi*f*x)*np.exp(-x*d)*g for f,d,g in((1046,5,.3),(1568,6,.2),(2093,9,.08)))
def whoosh(d=.6):
    x=T(d); n=_rng.normal(0,1,len(x)); o=np.zeros(len(x)); y=0
    for i in range(len(x)):
        c=.02+.2*np.sin(np.pi*x[i]/d)**2; y+=c*(n[i]-y); o[i]=y
    return o*np.sin(np.pi*x/d)*.9
def boing():
    x=T(.7); f=260+90*np.sin(2*np.pi*13*x)*np.exp(-x*3); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*5)*.5
def crack(): x=T(.25); return _rng.normal(0,1,len(x))*np.exp(-x*38)*.5+np.sin(2*np.pi*140*x)*np.exp(-x*22)*.6
def tick(): x=T(.05); return np.sin(2*np.pi*1300*x)*np.exp(-x*90)*.35
SFX=dict(click=click,pop=pop,buzz=buzz,ding=ding,whoosh=whoosh,boing=boing,crack=crack,tick=tick)
def pluck(f,d=1.3):
    n=int(SR*d); p=int(SR/f); b=_rng.uniform(-1,1,p); b=(b+np.roll(b,1)+np.roll(b,2))/3; o=np.zeros(n)
    for i in range(0,n,p):
        m=min(p,n-i); o[i:i+m]=b[:m]; b=.5*(b+np.roll(b,1))*.992
    return o
hz=lambda m:440*2**((m-69)/12)
def music(dur,prog,bpm,seed):
    n=int(dur*SR); o=np.zeros(n+SR*3); beat=60/bpm; t=0; k=0
    cache={}
    def P(m): 
        if m not in cache: cache[m]=pluck(hz(m))
        return cache[m]
    pat=[0,2,1,3,2,1,3,2]
    while t<dur:
        ch=prog[(k//8)%len(prog)]; i=int(t*SR)
        a=P(ch[pat[k%8]]+12); o[i:i+len(a)]+=a*(.8 if k%2==0 else .5)
        if k%4==0: a=P(ch[0]-12+ (7 if k%8==4 else 0)); o[i:i+len(a)]+=a*1.1
        if k%2==1: x=T(.04); o[i:i+len(x)]+=_rng.normal(0,1,len(x))*np.exp(-x*120)*.12
        k+=1; t+=beat/2
    o=o[:n]; return o/np.abs(o).max()
C=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]
G=[[55,59,62,67],[62,66,69,74],[64,67,71,76],[60,64,67,72]]
F=[[53,57,60,65],[58,62,65,70],[60,64,67,72],[53,57,60,65]]
H,PU,BE,MI,EM,FE='af_heart','am_puck','af_bella','am_michael','bf_emma','am_fenrir'
CUSTOM={
'open-the-light':(C,104,[('ask',[BE],'Open the light, please!',1.0,.25),('ok',[PU],'Okay!',1.05,.1),('!','crack',0),('open',None,.55),('!','boing',-.35),
  ('isopen',[PU],"Um, it's open.",.95,.2),('!','buzz',0),('wrong',None,.5),
  ('say',[H],'Say: turn on the light.',.92,.1),('!','click',0),('!','ding',.08),('lit',None,1.2),
  ('door',[H],'Open a door.',.95,.45),('fan',[H],'Turn on the fan.',.95,.7),
  ('turn',[H],'Your turn!',1.0,.1),('count',None,2.7),('ac',[H],'Turn on the AC!',.95,.8),
  ('off',[BE],'Now, turn off the light. Good night!',1.0,.12),('!','click',0),('dark',None,.45)]),
'very-happy':(G,112,[('flat',[BE],"I'm very happy.",.8,.35),('really',[MI],'Hmm. Really?',.95,.25),('!','buzz',0),('wrong',None,.45),
  ('!','whoosh',0),('w1',[BE],"I'm delighted!",.98,1.0),('!','whoosh',0),('w2',[BE],"I'm thrilled!",1.0,1.0),('!','whoosh',0),('w3',[BE],"I'm over the moon!",.95,.1),('!','ding',0),('moon',None,1.3),
  ('turn',[MI],'You passed your exam! How do you feel?',1.0,.1),('count',None,2.7),('end',[MI],'Tell me in the comments!',1.0,.1),('!','whoosh',0),('fall',None,.65)]),
'im-fine-thank-you':(F,108,[('chorus',[BE,PU,EM,'af_nova'],"I'm fine, thank you. And you?",.95,.35),('ok',[H],'Correct! But it sounds like a textbook.',1.0,.5),
  ('q1',[H],'How are you?',1.05,.15),('!','pop',0),('a1',[PU],'Pretty good! You?',1.0,.75),
  ('q2',[H],'How are you?',1.05,.15),('!','pop',0),('a2',[EM],'Not bad, thanks!',1.0,.75),
  ('q3',[H],'How are you?',1.05,.15),('!','pop',0),('a3',[FE],'A bit tired, actually.',.92,.8),
  ('turn',[H],'Your turn! How are you?',1.0,.1),('count',None,2.7),('end',[H],'Tell me in the comments!',1.0,.35)]),
}

# Voice of each character in the talking scenes (same names as CAST in talk.js)
CAST={"mai":BE,"ben":PU,"hoa":EM,"nam":MI,"linh":"af_nova","tom":FE}

def talk_items(tp):
    """Timeline of a talking scene: wrong sentence -> friend is confused -> right sentence -> 2 examples -> your turn."""
    s=tp.get("say",{})
    A,B=CAST[tp["a"]],CAST[tp["b"]]
    L=lambda k,d: s.get(k,d)
    return [("ask",[A],L("wrong",tp["wrong"]),.98,.15),("!","pop",0),("gag",None,.75),
            ("react",[B],L("react",tp["react"]),1.0,.2),("!","buzz",0),("wrong",None,.55),
            ("say",[H],"Say: "+L("right",tp["right"]),.92,.1),("!","ding",0),("good",None,.7),
            ("ex1",[H],L("ex1",tp["examples"][0]["en"]),.95,.55),("ex2",[H],L("ex2",tp["examples"][1]["en"]),.95,.7),
            ("turn",[H],"Your turn!",1.0,.1),("count",None,2.7),("!","ding",0),("ans",[H],L("answer",tp["quiz"]["answer"]),.95,.8),
            ("end",[H],"Follow for more!",1.0,.35)]

def build(tp):
    """-> (mono float audio, {"dur": seconds, "m": marks})"""
    global _rng
    _rng=np.random.default_rng(3)
    name=tp["name"]
    seed=sum(map(ord,name))
    prog,bpm,items=CUSTOM[name] if name in CUSTOM else ([C,G,F][seed%3],[104,108,112][seed%3],talk_items(tp))
    t=.12; marks={}; parts=[]; quiet=[]
    for it in items:
        if it[0]=='!': parts.append((t+it[2],SFX[it[1]]()*.7)); continue
        if it[1] is None:
            marks[it[0]]=[t,t+it[2]]
            if it[0]=='count':
                for j in range(3): parts.append((t+j*.9,tick()))
            t+=it[2]; continue
        ks=[say(v,it[2],it[3]) for v in it[1]]; L=max(map(len,ks)); a=np.zeros(L+3000,np.float32)
        for j,k in enumerate(ks): o=j*500; a[o:o+len(k)]+=k/ (len(ks)**.6)
        parts.append((t,a)); d=L/SR
        hop=SR//FPS; e=np.array([np.sqrt((a[i:i+hop]**2).mean()) for i in range(0,L,hop)]); e=np.clip(e/np.percentile(e,92),0,1)
        marks[it[0]]=[t,t+d]; marks[it[0]+'_env']=[round(float(x),2) for x in e]; t+=d+it[4]
    dur=round(t*FPS)/FPS; n=int(dur*SR); mix=np.zeros(n); vo=np.zeros(n)
    for st,a in parts:
        i=int(max(0,st)*SR); m=min(len(a),n-i); vo[i:i+m]+=a[:m]
    mu=music(dur,prog,bpm,1); env=np.convolve(np.abs(vo),np.ones(3000)/3000,'same'); duck=1-.5*np.clip(env/.05,0,1)
    if name=='open-the-light': # silence for the joke
        a,b=int((marks['open'][0])*SR),int(marks['lit'][0]*SR); g=np.ones(n); g[a:b]=0; mu*=np.convolve(g,np.ones(1200)/1200,'same')
    mix=vo+mu*.16*duck; mix*=np.minimum(1,(n-np.arange(n))/(SR*.03)); mix/=max(1,np.abs(mix).max()/.95)
    return mix,dict(dur=dur,m=marks)
