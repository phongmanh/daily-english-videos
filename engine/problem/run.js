// Called from Python (engine/problem/__init__.py): init once, then shot(t) for every frame.
let D=null,TP=null;
async function init(tp,d){TP=tp;D=d;await Promise.all(['400 40px P','600 40px B','800 40px B'].map(f=>document.fonts.load(f,'aệ')))}
function shot(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;(S[TP.name]||(t=>talk(t,D,TP)))(t,D);return cv.toDataURL('image/jpeg',.93)}
