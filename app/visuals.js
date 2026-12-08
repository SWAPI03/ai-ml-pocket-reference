/* ---------- visuals: one picture per card (inlined into the page by build.py) ---------- */
const VW=320,A='var(--sc)',K='#ff8fc7',YE='#f7e463',BL='#67b7ff',NE='#9aa6d6',AX='#55639c',DIM='#2c3a75',WH='#eef1ff',INK='#0a1236';
const r1=v=>Math.round(v*10)/10;
const vsv=(h,inner,label)=>`<svg class="vsvg" viewBox="0 0 ${VW} ${h}" role="img" aria-label="${esc(label||'')}">${inner}</svg>`;
const tx=(x,y,s,c='',a='start')=>`<text x="${r1(x)}" y="${r1(y)}" class="vt ${c}" text-anchor="${a}">${esc(s)}</text>`;
const ln=(x1,y1,x2,y2,c=NE,w=1.5,d='',o=1)=>`<line x1="${r1(x1)}" y1="${r1(y1)}" x2="${r1(x2)}" y2="${r1(y2)}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"${d?` stroke-dasharray="${d}"`:''}${o<1?` opacity="${o}"`:''}/>`;
const ci=(x,y,r,f,s='',w=1.5,o=1)=>`<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${f}"${s?` stroke="${s}" stroke-width="${w}"`:''}${o<1?` opacity="${o}"`:''}/>`;
const rc=(x,y,w,h,f,s='',rr=5,o=1,sw=1.5)=>`<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="${rr}" fill="${f}"${s?` stroke="${s}" stroke-width="${sw}"`:''}${o<1?` opacity="${o}"`:''}/>`;
const pa=(d,s,w=2,f='none',da='',o=1)=>`<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${da?` stroke-dasharray="${da}"`:''}${o<1?` opacity="${o}"`:''}/>`;
const ar=(x1,y1,x2,y2,c=NE,w=1.8,d='')=>{const a=Math.atan2(y2-y1,x2-x1),h=7,p=[[x2,y2],[x2-h*Math.cos(a-.45),y2-h*Math.sin(a-.45)],[x2-h*Math.cos(a+.45),y2-h*Math.sin(a+.45)]];
  return ln(x1,y1,x2-5*Math.cos(a),y2-5*Math.sin(a),c,w,d)+`<path d="M${p.map(q=>r1(q[0])+' '+r1(q[1])).join('L')}Z" fill="${c}"/>`};
const fp=(f,X,Y,a=0,b=1,n=48)=>{let d='';for(let i=0;i<=n;i++){const t=a+(b-a)*i/n;d+=(i?'L':'M')+r1(X(t))+' '+r1(Y(f(t)))}return d};
const area=(f,X,Y,a,b,base=0,n=40)=>fp(f,X,Y,a,b,n)+`L${r1(X(b))} ${r1(Y(base))}L${r1(X(a))} ${r1(Y(base))}Z`;
function fr(h,xl,yl,o={}){const x0=o.x0??36,x1=o.x1??VW-10,y0=o.y0??14,y1=h-(o.b??32);
  const X=t=>x0+t*(x1-x0),Y=v=>y1-Math.max(-.04,Math.min(1.06,v))*(y1-y0);
  const g=ln(x0,y1,x1,y1,AX,1.3)+ln(x0,y0,x0,y1,AX,1.3)+(xl?tx((x0+x1)/2,h-9,xl,'vax','middle'):'')+(yl?`<text class="vt vax" text-anchor="middle" transform="translate(${x0-13} ${r1((y0+y1)/2)}) rotate(-90)">${esc(yl)}</text>`:'');
  return {x0,x1,y0,y1,X,Y,g}}
const nd=(x,y)=>Math.exp(-(x*x)/2);           // unnormalised bell
let vs=1;const vr=()=>(vs=vs*16807%2147483647)/2147483647,gs=()=>{let u=0;for(let i=0;i<6;i++)u+=vr();return (u-3)/1.2};
const onFill=f=>f===DIM||f===INK?' inw':' ink';
const pill=(x,y,s,f=DIM,c='',w)=>{const ww=w||Math.max(34,s.length*6.9+18);x=Math.max(ww/2+3,Math.min(VW-ww/2-3,x));return rc(x-ww/2,y-13,ww,26,f,'',13)+tx(x,y+4.5,s,c+onFill(f),'middle')};
const box=(x,y,w,h,s,f=DIM,c='',st='')=>rc(x-w/2,y-h/2,w,h,f,st,7)+(f==='none'?'':tx(x,y+4.5,s,c+onFill(f),'middle'));

/* ---- line and area charts ---- */
const PLOT={
biasvar(){const h=210,F=fr(h,'Model complexity →','Error'),b=t=>.78*Math.exp(-3.3*t)+.05,v=t=>.04+.74*t**2.5,T=t=>b(t)+v(t)+.06;let m=0,mv=9;for(let i=0;i<=100;i++){if(T(i/100)<mv){mv=T(i/100);m=i/100}}
  return vsv(h,F.g+pa(fp(b,F.X,F.Y),BL,2,'none','5 4')+pa(fp(v,F.X,F.Y),K,2,'none','5 4')+pa(fp(T,F.X,F.Y),YE,3)+ln(F.X(m),F.y0,F.X(m),F.y1,WH,1.3,'3 4')+ci(F.X(m),F.Y(T(m)),5,YE)+
  tx(F.X(m),F.y0+2,'Sweet spot','b','middle')+tx(F.X(.03),F.Y(.62),'Bias²','bl')+tx(F.X(.99),F.Y(v(.99))+16,'Variance','sk','end')+tx(F.X(.66)+6,F.Y(T(.66))-12,'Total error','ye')+tx(F.X(.03),F.y1-6,'Underfit','vax')+tx(F.X(.99),F.y1-6,'Overfit','vax','end'),'Bias falls and variance rises with complexity; total error is lowest in between')},
learncurve(){const h=210,F=fr(h,'Training set size →','Score'),tr=t=>.98-.1*t**.7,va=t=>.84-.44*Math.exp(-3.4*t);
  return vsv(h,F.g+`<path d="${fp(tr,F.X,F.Y)}${fp(va,F.X,F.Y,1,0).replace('M','L')}Z" fill="${K}" opacity=".12"/>`+pa(fp(tr,F.X,F.Y),BL,2.5)+pa(fp(va,F.X,F.Y),A,2.5)+
  tx(F.X(.02),F.Y(.99)-4,'Training score','bl')+tx(F.X(.98),F.Y(va(.98))+18,'Validation score','hl','end')+tx(F.X(.4),F.Y((tr(.4)+va(.4))/2)+5,'gap = overfitting','sk','middle'),'Training and validation scores converge as data grows')},
descent(){const h=210,F=fr(h,'Weight →','Loss'),f=t=>2.3*(t-.64)**2+.06,P=[.06,.28,.42,.52,.58,.615];let s='';
  P.forEach((t,i)=>{if(i)s+=ar(F.X(P[i-1]),F.Y(f(P[i-1]))-7,F.X(t),F.Y(f(t))-7,YE,1.6);s+=ci(F.X(t),F.Y(f(t))-7,i?4.5:6,i===P.length-1?YE:WH)});
  return vsv(h,F.g+pa(fp(f,F.X,F.Y),A,3)+s+tx(F.X(.615)+12,F.Y(f(.615))-18,'minimum','hl')+tx(F.X(.07),F.Y(f(.06))-20,'start','','start')+tx(F.X(.98),F.Y(.95),'step = −learning rate × gradient','vax','end'),'A ball stepping down the loss curve towards the minimum')},
l1l2(){const h=200;let s='';[[85,'L1 (Lasso)','one weight hits 0'],[235,'L2 (Ridge)','weights shrink, not 0']].forEach(([cx,t,sub],i)=>{const cy=92,r=38;
  s+=ln(cx-62,cy,cx+62,cy,AX,1)+ln(cx,cy-62,cx,cy+50,AX,1);
  s+=i?ci(cx,cy,r,'none',A,2.5):pa(`M${cx} ${cy-r}L${cx+r} ${cy}L${cx} ${cy+r}L${cx-r} ${cy}Z`,A,2.5);
  const ex=i?cx+40:cx+30,ey=i?cy-58:cy-70;[24,40,56].forEach((rr,j)=>{s+=`<ellipse cx="${ex}" cy="${ey}" rx="${rr*1.25}" ry="${rr*.6}" transform="rotate(-25 ${ex} ${ey})" fill="none" stroke="${K}" stroke-width="1.3" opacity="${.9-j*.25}"/>`});
  s+=ci(i?cx+r*.62:cx,i?cy-r*.78:cy-r,5.5,YE)+tx(cx,cy+70,t,'b','middle')+tx(cx,cy+88,sub,'vax','middle')});
  return vsv(h+8,s,'L1 penalty corners push weights to exactly zero; L2 circle only shrinks them')},
calib(){const h=220,F=fr(h,'Predicted probability','Actual frequency',{x1:VW-40}),c=t=>.5+(t-.5)*.6+.25*(t-.5)**3;
  return vsv(h,F.g+ln(F.X(0),F.Y(0),F.X(1),F.Y(1),NE,1.5,'5 5')+pa(fp(c,F.X,F.Y),K,2.5)+[.1,.3,.5,.7,.9].map(t=>ci(F.X(t),F.Y(c(t)),4,K)).join('')+
  tx(F.X(.97),F.Y(.9),'perfect','vax','end')+tx(F.X(.5),F.Y(.15),'overconfident model','sk','start')+tx(F.X(.04),F.Y(.95),'says 90%, right about 75%','ye'),'A calibration curve compared with the diagonal')},
forecast(){const h=200,F=fr(h,'Time →','Sales'),f=t=>.38+.32*t+.13*Math.sin(t*25);const cut=.72;
  return vsv(h,F.g+`<path d="${fp(t=>f(t)+.04+(t-cut)*.5,F.X,F.Y,cut,1,20)}${fp(t=>f(t)-.04-(t-cut)*.5,F.X,F.Y,1,cut,20).replace('M','L')}Z" fill="${A}" opacity=".18"/>`+pa(fp(f,F.X,F.Y,0,cut,60),WH,2)+pa(fp(f,F.X,F.Y,cut,1,24),A,2.5,'none','5 4')+ln(F.X(cut),F.y0,F.X(cut),F.y1,YE,1.3,'3 3')+
  tx(F.X(cut)-6,F.y0+8,'today','ye','end')+tx(F.X(.03),F.y0+8,'past: train on this','vax')+tx(F.X(.99),F.Y(.98),'forecast','hl','end'),'History, then a forecast with an uncertainty band after today')},
rocpr(){const h=200,F1=fr(h,'False positive rate','True positive rate',{x1:150}),F2=fr(h,'Recall','Precision',{x0:198}),roc=t=>1-(1-t)**4,pr=t=>.92-.82*t**2.4;
  return vsv(h,F1.g+F2.g+`<path d="${area(roc,F1.X,F1.Y,0,1)}" fill="${A}" opacity=".16"/>`+pa(fp(roc,F1.X,F1.Y),A,2.5)+ln(F1.X(0),F1.Y(0),F1.X(1),F1.Y(1),NE,1.2,'4 4')+tx(F1.X(.55),F1.Y(.35),'AUC','hl','middle')+
  pa(fp(pr,F2.X,F2.Y),K,2.5)+ln(F2.X(0),F2.Y(.06),F2.X(1),F2.Y(.06),NE,1.2,'4 4')+tx(F2.X(.98),F2.Y(.06)-6,'1% fraud','vax','end'),'ROC curve against the diagonal, and a precision-recall curve against the rare positive rate')},
dists(){const h=226;let s='';const P=[['Normal',0,0],['Binomial',1,0],['Poisson',2,0],['Uniform',.5,1],['Exponential',1.5,1]];
  P.forEach(([n,c,r])=>{const x0=10+c*103,y0=12+r*108,w=92,hh=62,bx=x0,by=y0+hh;s+=ln(bx,by,bx+w,by,AX,1.2);
    if(n==='Normal')s+=pa(fp(t=>nd((t-.5)*6),t=>bx+t*w,v=>by-v*hh),A,2.5);
    if(n==='Binomial')[1,4,8,10,8,4,1].forEach((v,i)=>{s+=rc(bx+6+i*12,by-v*6,9,v*6,A,'',1)});
    if(n==='Poisson')[4,9,10,7,4,2,1,.4].forEach((v,i)=>{s+=rc(bx+4+i*11,by-v*6,8,v*6,K,'',1)});
    if(n==='Uniform')s+=rc(bx+8,by-34,w-16,34,BL,'',2,.8);
    if(n==='Exponential')s+=pa(fp(t=>Math.exp(-4*t),t=>bx+t*w,v=>by-v*hh),YE,2.5);
    s+=tx(bx+w/2,by+18,n,'b','middle')});
  return vsv(h,s,'Shapes of five common probability distributions')},
clt(){const h=200;let s='';[.95,.7,.48,.33,.22,.15,.1,.07,.05,.03].forEach((v,i)=>{s+=rc(16+i*12,130-v*100,10,v*100,K,'',1,.85)});
  s+=ar(150,82,182,82,WH,2)+pa(fp(t=>nd((t-.5)*7),t=>196+t*112,v=>130-v*100),A,3)+ln(16,130,140,130,AX)+ln(196,130,308,130,AX)+
  tx(76,152,'population: skewed','sk','middle')+tx(252,152,'means of samples','hl','middle')+tx(252,170,'(n = 30): bell-shaped','vax','middle')+tx(166,70,'average','vax','middle');
  return vsv(h,s,'Averages of samples from a skewed population form a bell curve')},
pvalue(){const h=200,F=fr(h,'Test statistic','',{x0:12}),z=t=>(t-.5)*8,f=t=>nd(z(t)),c=.5+2.1/8;
  return vsv(h,F.g+`<path d="${area(f,F.X,F.Y,c,1)}" fill="${K}" opacity=".55"/>`+pa(fp(f,F.X,F.Y),A,2.5)+ln(F.X(c),F.y0+10,F.X(c),F.y1,YE,2)+
  tx(F.X(.5),F.Y(1.02),'if nothing is going on','vax','middle')+tx(F.X(c)+4,F.y0+20,'your result','ye')+tx(F.X(.97),F.Y(.22),'p-value =','sk','end')+tx(F.X(.97),F.Y(.22)+16,'shaded area','sk','end'),'The p-value is the tail area beyond your result under the null hypothesis')},
power(){const h=210,F=fr(h,'Measured effect →','',{x0:12}),f0=t=>nd((t-.33)*9),f1=t=>nd((t-.66)*9),c=.52;
  return vsv(h,F.g+`<path d="${area(f0,F.X,F.Y,c,1)}" fill="${K}" opacity=".55"/><path d="${area(f1,F.X,F.Y,0,c)}" fill="${BL}" opacity=".45"/><path d="${area(f1,F.X,F.Y,c,1)}" fill="${A}" opacity=".22"/>`+
  pa(fp(f0,F.X,F.Y),NE,2.2)+pa(fp(f1,F.X,F.Y),A,2.5)+ln(F.X(c),F.y0,F.X(c),F.y1,YE,1.8,'4 3')+
  tx(F.X(.33),F.Y(1.03),'no effect (H0)','vax','middle')+tx(F.X(.7),F.Y(1.03),'real effect (H1)','hl','middle')+tx(F.X(.6),F.Y(.12),'α','sk')+tx(F.X(.46),F.Y(.12),'β','bl','end')+tx(F.X(.75),F.Y(.45),'power','hl'),'Two overlapping distributions with alpha, beta and power regions')},
ci(){const h=200,F=fr(h,'Estimate from repeated samples','',{x0:12}),f=t=>nd((t-.5)*6.5),a=.5-1.96/6.5,b=.5+1.96/6.5;
  return vsv(h,F.g+`<path d="${area(f,F.X,F.Y,a,b)}" fill="${A}" opacity=".3"/>`+pa(fp(f,F.X,F.Y),A,2.5)+ln(F.X(a),F.Y(.18),F.X(b),F.Y(.18),YE,2.5)+ln(F.X(a),F.Y(.12),F.X(a),F.Y(.24),YE,2.5)+ln(F.X(b),F.Y(.12),F.X(b),F.Y(.24),YE,2.5)+
  tx(F.X(.5),F.Y(.18)-8,'95% interval','ye','middle')+ci(F.X(.5),F.Y(1),5,WH)+tx(F.X(.5)+10,F.Y(1)+4,'estimate','')+tx(F.X(.03),F.Y(.05)-6,'2.5%','vax')+tx(F.X(.97),F.Y(.05)-6,'2.5%','vax','end'),'The central 95 percent of the sampling distribution')},
tangent(){const h=200,F=fr(h,'x','f(x)'),f=t=>.15+.9*(t-.15)**2,t0=.62,m=1.8*(t0-.15),y0=f(t0);
  return vsv(h,F.g+pa(fp(f,F.X,F.Y),A,3)+ln(F.X(t0-.28),F.Y(y0-m*.28),F.X(t0+.3),F.Y(y0+m*.3),YE,2)+ci(F.X(t0),F.Y(y0),5.5,YE)+
  ln(F.X(t0),F.Y(y0),F.X(t0+.15),F.Y(y0),WH,1.3,'3 3')+ln(F.X(t0+.15),F.Y(y0),F.X(t0+.15),F.Y(y0+m*.15),WH,1.3,'3 3')+tx(F.X(t0+.17),F.Y(y0+m*.07),'rise','vax')+tx(F.X(t0+.07),F.Y(y0)+16,'run','vax','middle')+
  tx(F.X(.05),F.Y(.95),'derivative = slope of the tangent','ye'),'A tangent line touching a curve; its slope is the derivative')},
likelihood(){const h=210,F=fr(h,'θ = chance of heads','',{x0:12}),L=t=>(t**7*(1-t)**3)/(.7**7*.3**3),pr=t=>(t**4*(1-t)**4)/(.5**8),po=t=>(t**11*(1-t)**7)/((11/18)**11*(7/18)**7);
  return vsv(h,F.g+pa(fp(pr,F.X,F.Y),NE,2,'none','5 4')+pa(fp(L,F.X,F.Y),A,2.5)+pa(fp(po,F.X,F.Y),YE,2.5)+ln(F.X(.7),F.Y(1),F.X(.7),F.y1,A,1.2,'3 3')+ln(F.X(11/18),F.Y(1),F.X(11/18),F.y1,YE,1.2,'3 3')+
  tx(F.X(.72),F.Y(1)+12,'MLE 0.7','hl')+tx(F.X(.59),F.Y(1)-6,'MAP ≈ 0.61','ye','end')+tx(F.X(.1),F.Y(.45),'prior','vax')+tx(F.X(.02),F.Y(1)+6,'7 heads in 10 flips','vax'),'Likelihood, prior and posterior curves with MLE and MAP peaks')},
entropy(){const h=200,F=fr(h,'p(class A)','Entropy (bits)'),H=t=>t<=0||t>=1?0:-(t*Math.log2(t)+(1-t)*Math.log2(1-t));
  return vsv(h,F.g+`<path d="${area(H,F.X,F.Y,0,1,0,60)}" fill="${A}" opacity=".15"/>`+pa(fp(H,F.X,F.Y,0,1,60),A,3)+ci(F.X(.5),F.Y(1),5,YE)+
  tx(F.X(.5),F.Y(1)+18,'50/50: most uncertain, 1 bit','ye','middle')+tx(F.X(.02),F.Y(.08)-8,'certain: 0','vax')+tx(F.X(.98),F.Y(.08)-8,'certain: 0','vax','end'),'Binary entropy peaks at one bit when both classes are equally likely')},
acts(){const h=228;let s='';const P=[['Sigmoid',t=>1/(1+Math.exp(-t)),0,1],['Tanh',t=>Math.tanh(t),-1,1],['ReLU',t=>Math.max(0,t),-1,4],['Leaky ReLU',t=>t>0?t:.12*t,-1,4]];
  P.forEach(([n,f,lo,hi],i)=>{const cx=i%2,cy=Math.floor(i/2),x0=14+cx*156,y0=10+cy*110,w=136,hh=74,X=t=>x0+(t+4)/8*w,Y=v=>y0+hh-(v-lo)/(hi-lo)*hh;
    s+=ln(x0,Y(0),x0+w,Y(0),AX,1)+ln(X(0),y0,X(0),y0+hh,AX,1)+pa(fp(f,X,Y,-4,4,50),i%2?K:A,2.6)+tx(x0+w/2,y0+hh+20,n,'b','middle')});
  return vsv(h,s,'Shapes of sigmoid, tanh, ReLU and leaky ReLU')},
losses(){const h=210,F=fr(h,'Error (prediction − truth)','Loss',{x0:36}),X=e=>F.X((e+3)/6),Y=v=>F.Y(v/9),mse=e=>e*e,mae=e=>Math.abs(e)*1.8,hub=e=>Math.abs(e)<1?e*e:2*Math.abs(e)-1;
  return vsv(h,F.g+ln(X(0),F.y0,X(0),F.y1,AX,1,'3 3')+pa(fp(mse,X,Y,-3,3),K,2.5)+pa(fp(mae,X,Y,-3,3),BL,2.5)+pa(fp(hub,X,Y,-3,3),YE,2.5,'none','6 4')+
  tx(X(2.95),Y(9)+12,'MSE','sk','end')+tx(X(-2.9),Y(mae(-2.9))-6,'MAE','bl')+tx(X(2.95),Y(hub(3))+16,'Huber','ye','end'),'MSE grows fast with error, MAE linearly, Huber in between')},
optim(){const h=200;let s='';const cx=210,cy=96;[1,2,3,4].forEach(k=>{s+=`<ellipse cx="${cx}" cy="${cy}" rx="${k*34}" ry="${k*11}" fill="none" stroke="${AX}" stroke-width="1.2"/>`});
  const sgd=[[40,70],[70,122],[95,74],[122,118],[146,80],[170,108],[192,90],[210,96]],adam=[[40,150],[100,138],[150,120],[190,104],[210,96]];
  s+=pa('M'+sgd.map(p=>p.join(' ')).join('L'),K,2.2)+pa('M'+adam.map(p=>p.join(' ')).join('L'),A,2.8)+ci(cx,cy,5,YE)+tx(18,58,'SGD zig-zags','sk')+tx(18,176,'momentum / Adam: smoother','hl')+tx(cx+8,cy-14,'minimum','ye');
  return vsv(h,s,'Paths of SGD and Adam over a narrow loss valley')},
lrsched(){const h=200,F=fr(h,'Training step →','Learning rate'),w=.12,f=t=>t<w?t/w:.04+.96*.5*(1+Math.cos(Math.PI*(t-w)/(1-w)));
  return vsv(h,F.g+`<path d="${area(f,F.X,F.Y,0,1,0,60)}" fill="${A}" opacity=".15"/>`+pa(fp(f,F.X,F.Y,0,1,80),A,3)+ln(F.X(w),F.y0,F.X(w),F.y1,YE,1.2,'3 3')+
  tx(F.X(w)-4,F.Y(.55),'warm-up','ye','end')+tx(F.X(.55),F.Y(.75),'cosine decay','hl')+tx(F.X(.98),F.Y(.12),'small steps to settle','vax','end'),'Learning rate warm-up followed by cosine decay')},
init(){const h=200,F=fr(h,'Layer depth →','Signal spread');
  return vsv(h,F.g+pa(fp(t=>.5*Math.exp(-3.5*t),F.X,F.Y),BL,2.5)+pa(fp(()=>.5,F.X,F.Y),A,3)+pa(fp(t=>.5+.46*t**2.2,F.X,F.Y),K,2.5)+
  tx(F.X(.98),F.Y(.03)-6,'too small: fades','bl','end')+tx(F.X(.98),F.Y(.5)-8,'He / Xavier: stable','hl','end')+tx(F.X(.6),F.Y(.62)-14,'too large: explodes','sk','end'),'How weight scale makes signals vanish, stay stable or explode across layers')},
vanish(){const h=200,F=fr(h,'← towards the first layer','Gradient size');
  return vsv(h,F.g+pa(fp(t=>.5*Math.exp(-4*t),F.X,F.Y),BL,2.5)+pa(fp(t=>.48+.04*Math.sin(t*9),F.X,F.Y),A,3)+pa(fp(t=>.5+.46*t**2.2,F.X,F.Y),K,2.5)+
  tx(F.X(.98),F.Y(.02)-6,'vanishing: early layers stop learning','bl','end')+tx(F.X(.98),F.Y(.52)-10,'ReLU, residuals, norm','hl','end')+tx(F.X(.84),F.Y(.97)-2,'exploding','sk','end'),'Gradient size shrinking, steady or growing as it flows back through layers')},
overfit(){return PLOT._ovf(false)},callbacks(){return PLOT._ovf(true)},
_ovf(cb){const h=210,F=fr(h,'Epochs →','Loss'),tr=t=>.9*Math.exp(-3.2*t)+.06,va=t=>.95*Math.exp(-3.6*t)+.18+.55*Math.max(0,t-.42)**1.6;let m=0,mv=9;for(let i=0;i<=100;i++){if(va(i/100)<mv){mv=va(i/100);m=i/100}}
  let s=F.g+pa(fp(tr,F.X,F.Y),BL,2.5)+pa(fp(va,F.X,F.Y),A,2.8)+ln(F.X(m),F.y0,F.X(m),F.y1,YE,1.5,'4 3')+ci(F.X(m),F.Y(mv),5,YE)+tx(F.X(.98),F.Y(tr(.98))+16,'training loss','bl','end')+tx(F.X(.98),F.Y(va(.98))-8,'validation loss','hl','end');
  if(!cb)s+=tx(F.X(m)-6,F.y0+8,'stop here,','ye','end')+tx(F.X(m)-6,F.y0+24,'keep the best weights','ye','end');
  else s+=tx(F.X(m)-6,F.y0+8,'ModelCheckpoint','ye','end')+tx(F.X(m)-6,F.y0+24,'saves the best','ye','end')+ln(F.X(m+.18),F.y0+30,F.X(m+.18),F.y1,K,1.3,'3 3')+tx(F.X(m+.18)+5,F.y0+42,'Early','sk')+tx(F.X(m+.18)+5,F.y0+58,'Stopping','sk');
  return vsv(h,s,'Training loss keeps falling while validation loss turns up; stop at its minimum')},
temperature(){const h=196;let s='';const tok=['mat','floor','sofa','roof'];[['T = 0.2: focused',[.9,.06,.03,.01],14],['T = 1.5: creative',[.38,.27,.2,.15],166]].forEach(([n,v,x0])=>{
  v.forEach((p,i)=>{const bh=p*110;s+=rc(x0+i*36,146-bh,26,bh,i?DIM:A,'',3)+tx(x0+i*36+13,164,tok[i],'vax','middle')+tx(x0+i*36+13,140-bh,Math.round(p*100)+'%','sm','middle')});s+=tx(x0+66,188,n,'b','middle')});
  return vsv(h,s+ln(150,24,150,170,AX,1,'3 3'),'Next-token probabilities at low and high temperature')},
drift(){const h=200,F=fr(h,'Transaction amount →','',{x0:12}),f=t=>nd((t-.35)*7),g=t=>.8*nd((t-.62)*6);
  return vsv(h,F.g+`<path d="${area(f,F.X,F.Y,0,1,0,50)}" fill="${BL}" opacity=".25"/><path d="${area(g,F.X,F.Y,0,1,0,50)}" fill="${K}" opacity=".25"/>`+pa(fp(f,F.X,F.Y),BL,2.5)+pa(fp(g,F.X,F.Y),K,2.5)+ar(F.X(.37),F.Y(1.03),F.X(.6),F.Y(.86),YE,2)+
  tx(F.X(.33),F.Y(.5),'training data','bl','end')+tx(F.X(.66),F.Y(.4),'live data this week','sk')+tx(F.X(.5),F.y0+6,'drift','ye','middle'),'The live data distribution has moved away from the training data')},
plottypes(){const h=214;let s='';const W=140,H=70;[['Histogram',14,10],['Scatter',166,10],['Line',14,112],['Bar',166,112]].forEach(([n,x0,y0])=>{s+=ln(x0,y0+H,x0+W,y0+H,AX,1)+ln(x0,y0,x0,y0+H,AX,1);
  if(n==='Histogram')[.2,.45,.8,1,.7,.4,.15].forEach((v,i)=>{s+=rc(x0+8+i*18,y0+H-v*60,16,v*60,A,'',1)});
  if(n==='Scatter'){vs=11;for(let i=0;i<26;i++){const t=vr();s+=ci(x0+10+t*120,y0+H-8-t*48-gs()*8,2.6,K)}}
  if(n==='Line')s+=pa(fp(t=>.9*Math.exp(-3*t)+.08,t=>x0+6+t*128,v=>y0+H-v*60),BL,2.5);
  if(n==='Bar')[.5,.85,.35,.65].forEach((v,i)=>{s+=rc(x0+16+i*30,y0+H-v*60,20,v*60,YE,'',2)});
  s+=tx(x0+W/2,y0+H+18,n,'b','middle')});
  return vsv(h,s,'Histogram, scatter, line and bar charts')}
};

/* ---- point clouds ---- */
const SCAT={
scaling(){const h=196;vs=5;let s='';s+=rc(10,14,140,140,'none',AX,6)+rc(170,14,140,140,'none',AX,6);
  for(let i=0;i<34;i++){const a=gs(),b=gs();s+=ci(20+vr()*120,84+b*3,3,K)+ci(240+a*22,84+b*22,3,A)}
  return vsv(h,s+tx(80,172,'raw: income dwarfs age','sk','middle')+tx(240,172,'scaled: comparable','hl','middle')+tx(80,30,'age 18 to 70','vax','middle')+tx(80,146,'income ₹0 to ₹50 lakh','vax','middle')+tx(240,30,'mean 0, std 1','vax','middle'),'Points before and after feature scaling')},
outliers(){const h=196,F=fr(h,'Hours studied','Score');vs=21;let s=F.g;for(let i=0;i<40;i++){const t=vr();s+=ci(F.X(t*.9+.05),F.Y(.15+t*.65+gs()*.06),3,A,'',1,.8)}
  [[.3,.95],[.85,.08]].forEach(([x,y])=>{s+=ci(F.X(x),F.Y(y),4,K)+ci(F.X(x),F.Y(y),11,'none',K,1.5)});
  return vsv(h,s+tx(F.X(.33),F.Y(.95)+4,'error or signal?','sk')+tx(F.X(.82),F.Y(.08)+4,'outlier','sk','end'),'A point cloud with two outliers circled')},
linear(){const h=196,F=fr(h,'Area (sq ft)','Price');vs=3;let s=F.g;for(let i=0;i<26;i++){const t=vr();s+=ci(F.X(t),F.Y(.15+.7*t+gs()*.07),3.2,A,'',1,.85)}
  return vsv(h,s+ln(F.X(0),F.Y(.15),F.X(1),F.Y(.85),YE,2.5)+tx(F.X(.04),F.Y(.95),'ŷ = w·x + b','ye')+tx(F.X(.98),F.Y(.1),'line minimises squared error','vax','end'),'Points with a fitted regression line')},
logistic(){const h=200,F=fr(h,'Risk score','P(fraud)');vs=8;let s=F.g;for(let i=0;i<22;i++){const t=vr();const y=vr()<1/(1+Math.exp(-(t-.5)*12))?1:0;s+=ci(F.X(t),F.Y(y),3.4,y?K:BL,'',1,.9)}
  return vsv(h,s+pa(fp(t=>1/(1+Math.exp(-(t-.5)*12)),F.X,F.Y),A,3)+ln(F.X(0),F.Y(.5),F.X(1),F.Y(.5),YE,1.2,'4 4')+tx(F.X(.02),F.Y(.5)-6,'threshold 0.5','ye')+tx(F.X(.98),F.Y(.84),'sigmoid','hl','end'),'Zero and one labels with a sigmoid curve and a 0.5 threshold')},
svm(){const h=200,L=(x,o)=>105+o-.75*(x-160);vs=4;let s='';for(let i=0;i<13;i++){s+=ci(30+vr()*80,26+vr()*70,3.4,BL)+ci(200+vr()*90,118+vr()*56,3.4,K)}
  s+=ln(20,L(20,0),300,L(300,0),WH,2.2)+ln(20,L(20,-22),300,L(300,-22),A,1.4,'5 4')+ln(20,L(20,22),300,L(300,22),A,1.4,'5 4');
  [[100,L(100,-22),BL],[214,L(214,22),K]].forEach(([x,y,c])=>{s+=ci(x,y,4,c)+ci(x,y,10,'none',YE,1.6)});
  return vsv(h,s+tx(14,194,'widest margin','hl')+tx(306,20,'support vectors','ye','end'),'Two classes separated by the widest margin, with support vectors circled')},
knn(){const h=200,q=[156,100];vs=9;let s=ci(q[0],q[1],44,A,'',1,.12)+ci(q[0],q[1],44,'none',A,1.5);
  for(let i=0;i<30;i++){const b=i%2===0,x=b?28+vr()*100:186+vr()*110,y=24+vr()*150;if(Math.hypot(x-q[0],y-q[1])>52)s+=ci(x,y,3.4,b?BL:K,'',1,.8)}
  [[130,80,BL],[140,128,BL],[178,76,K],[186,118,K],[170,140,K]].forEach(([x,y,c])=>{s+=ci(x,y,4,c)});
  return vsv(h,s+ci(q[0],q[1],7,'none',YE,2)+tx(q[0],q[1]+5,'?','ye','middle')+tx(14,194,'k = 5: 3 pink vs 2 blue','hl')+tx(306,194,'→ pink','sk','end'),'A new point classified by its five nearest neighbours')},
kmeans(){const h=200;vs=12;let s='';[[80,70,BL],[230,70,K],[160,150,A]].forEach(([cx,cy,c])=>{for(let i=0;i<14;i++)s+=ci(cx+gs()*26,cy+gs()*18,3.2,c,'',1,.85);
  s+=ln(cx-7,cy-7,cx+7,cy+7,YE,3)+ln(cx-7,cy+7,cx+7,cy-7,YE,3)});
  return vsv(h,s+tx(306,192,'✕ = centroid (cluster mean)','ye','end'),'Three clusters with their centroids marked')},
dbscan(){const h=200;let s='';for(let i=0;i<=24;i++){const a=Math.PI*i/24;s+=ci(90+60*Math.cos(a),110-45*Math.sin(a)+Math.sin(i*7)*3,3.2,A)+ci(150+60*Math.cos(a+Math.PI),80-45*Math.sin(a+Math.PI)+Math.cos(i*5)*3+20,3.2,K)}
  [[30,40],[290,40],[280,170],[40,175],[160,30]].forEach(([x,y])=>{s+=ln(x-4,y-4,x+4,y+4,NE,2)+ln(x-4,y+4,x+4,y-4,NE,2)});
  return vsv(h,s+tx(160,196,'dense regions become clusters; ✕ = noise','vax','middle'),'Two curved dense clusters and scattered noise points')},
pca(){const h=200;vs=7;let s='';for(let i=0;i<46;i++){const a=gs()*60,b=gs()*14;s+=ci(160+a*.85-b*.5,100-a*.5-b*.85,3,A,'',1,.75)}
  return vsv(h,s+ar(160,100,252,46,YE,3)+ar(160,100,175,125,K,3)+tx(310,34,'PC1: most variance','ye','end')+tx(180,140,'PC2','sk'),'An elongated point cloud with its two principal directions')},
residuals(){const h=200,F=fr(h,'x','y');vs=31;let s=F.g+ln(F.X(0),F.Y(.18),F.X(1),F.Y(.84),YE,2.5);for(let i=0;i<14;i++){const t=.04+i*.07,p=.18+.66*t,y=p+gs()*.12;s+=ln(F.X(t),F.Y(p),F.X(t),F.Y(y),K,1.5)+ci(F.X(t),F.Y(y),3.4,A)}
  return vsv(h,s+tx(F.X(.02),F.Y(.98),'residual = actual − predicted','sk')+tx(F.X(.98),F.Y(.05),'RMSE punishes big misses','vax','end'),'Residuals between points and the fitted line')},
search(){const h=196;let s='';[['Grid search',10],['Random search',170]].forEach(([n,x0],j)=>{s+=rc(x0,12,140,140,'none',AX,6)+`<path d="M${x0+18} 152L${x0+140} 40L${x0+140} 70L${x0+46} 152Z" fill="${A}" opacity=".18"/>`;
  vs=40;for(let i=0;i<25;i++){const x=j?x0+8+vr()*124:x0+14+(i%5)*28,y=j?20+vr()*124:26+Math.floor(i/5)*28;const inB=(y-152)>-(x-(x0+18))*(112/122)&&(y-152)<-(x-(x0+46))*(112/94);s+=ci(x,y,3.6,inB?YE:NE)}
  s+=tx(x0+70,172,n,'b','middle')});return vsv(h,s+tx(160,192,'random tries more values of the setting that matters','vax','middle'),'Grid search and random search over two hyperparameters')},
embed(){const h=200;let s='';const W={king:[70,50],queen:[150,40],man:[80,130],woman:[160,120],cat:[250,150],dog:[272,128],puppy:[290,156]};
  s+=ar(80,130,70,58,NE,1.4,'4 3')+ar(160,120,150,48,NE,1.4,'4 3')+ar(70,50,144,41,A,2)+ar(80,130,154,121,A,2);
  Object.entries(W).forEach(([w,[x,y]])=>{s+=ci(x,y,4.5,['cat','dog','puppy'].includes(w)?K:YE)+tx(x+7,y-7,w,'')});
  return vsv(h,s+tx(14,190,'king − man + woman ≈ queen','hl')+tx(306,190,'animals cluster','sk','end'),'Word vectors where meaning differences become directions')},
cosine(){const h=200;const o=[40,170];let s=ln(o[0],o[1],300,o[1],AX,1.2)+ln(o[0],o[1],o[0],14,AX,1.2);
  s+=ar(o[0],o[1],250,40,A,3)+ar(o[0],o[1],270,70,A,3)+ar(o[0],o[1],290,150,K,3)+pa(`M${o[0]+60} ${o[1]-37}A70 70 0 0 1 ${o[0]+66} ${o[1]-30}`,YE,2);
  return vsv(h,s+tx(254,36,'"dog"','')+tx(274,74,'"puppy"','')+tx(250,146,'"invoice"','sk')+tx(110,96,'small angle → cos ≈ 1','ye')+tx(170,186,'big angle → not similar','vax','middle'),'Vectors with small and large angles between them')},
ann(){const h=200;vs=14;let s='';[[70,60],[200,50],[110,150],[250,140]].forEach(([cx,cy],k)=>{s+=ci(cx,cy,46,'none',DIM,1.5);for(let i=0;i<9;i++)s+=ci(cx+gs()*22,cy+gs()*16,3,k===3?A:NE,'',1,k===3?1:.6)});
  const q=[236,126];s+=ln(q[0],q[1],250+8,140-6,YE,1.5)+ln(q[0],q[1],240,150,YE,1.5)+ci(q[0],q[1],6,YE);
  return vsv(h,s+tx(q[0]-10,q[1]-12,'query','ye','end')+tx(14,192,'search only the nearest cell, not all vectors','vax'),'Approximate nearest neighbour search inside one cluster of vectors')}
};

/* ---- grids and matrices ---- */
const cell=(x,y,s,v,c,o=1)=>rc(x,y,s,s,c,'',3,o)+(v!==''?tx(x+s/2,y+s/2+4.5,String(v),'sm'+(o<.7?' inw':onFill(c)),'middle'):'');
const GRID={
onehot(){const h=170,cities=['Delhi','Pune','Goa','Delhi'],cols=['Delhi','Pune','Goa'];let s=tx(48,24,'city','vax','middle');
  cities.forEach((c,i)=>{s+=pill(48,46+i*32,c,DIM,'',76)});s+=ar(96,94,122,94,WH,2);cols.forEach((c,j)=>{s+=tx(160+j*52,24,'is_'+c,'vax','middle')});
  cities.forEach((c,i)=>cols.forEach((k,j)=>{s+=cell(140+j*52,33+i*32,26,c===k?1:0,c===k?A:DIM)}));
  return vsv(h,s+tx(160,170,'one column per category, no fake order','vax','middle'),'A city column turned into one-hot columns')},
confusion(){const h=230;let s=tx(196,18,'Predicted','vax','middle')+`<text class="vt vax" text-anchor="middle" transform="translate(20 104) rotate(-90)">Actual</text>`;
  s+=tx(148,38,'fraud','b','middle')+tx(244,38,'genuine','b','middle')+tx(58,82,'fraud','b','middle')+tx(58,150,'genuine','b','middle');
  [[100,48,'TP 80',A,'caught'],[196,48,'FN 20',K,'missed'],[100,116,'FP 30',K,'false alarm'],[196,116,'TN 9,870',DIM,'correct']].forEach(([x,y,t,c,sub])=>{s+=rc(x,y,92,62,c,'',8)+tx(x+46,y+28,t,'b'+onFill(c),'middle')+tx(x+46,y+46,sub,'sm'+onFill(c),'middle')});
  return vsv(h,s+tx(160,204,'precision = 80 / (80 + 30) = 0.73','hl','middle')+tx(160,224,'recall = 80 / (80 + 20) = 0.80','ye','middle'),'A confusion matrix with precision and recall worked out')},
recsys(){const h=196,R=[[5,3,'',1,4,''],['',4,5,'',2,1],[4,'',5,2,'',''],[1,'',2,5,'',4]];let s='';['A','B','C','D'].forEach((u,i)=>{s+=tx(30,48+i*34,'user '+u,'vax','middle')});
  for(let j=0;j<6;j++)s+=tx(77+j*38,22,String(j+1),'vax','middle');s+=tx(306,22,'films','vax','end');
  R.forEach((r,i)=>r.forEach((v,j)=>{const hl=i===2&&j===1;s+=cell(62+j*38,30+i*34,30,hl?'4.6?':v===''?'·':v,hl?YE:v===''?DIM:A,v===''&&!hl?.6:1)}));
  return vsv(h,s+tx(160,188,'predict the blanks from similar users','vax','middle'),'A user by film rating matrix with one blank predicted')},
bayes(){const h=220;let s='';for(let i=0;i<100;i++){const x=20+(i%20)*14,y=18+Math.floor(i/20)*20,sick=i===0,fp=[3,17,24,38,45,59,66,77,91].includes(i);s+=ci(x+5,y+5,5,sick?A:fp?K:DIM)}
  return vsv(h,s+ci(26,134,6,A)+tx(38,139,'1 has the disease and tests positive','hl')+ci(26,158,6,K)+tx(38,163,'9 healthy people also test positive','sk')+tx(20,192,'P(sick | positive) ≈ 1 in 10','ye')+tx(20,212,'100 people, 1% have it, test 99% sensitive','vax'),'One hundred people showing why a positive test is only about ten percent likely to mean disease')},
matmul(){const h=170,c=(x,y,v,hl)=>cell(x,y,26,v,hl?A:DIM);let s='';[[1,2,3],[4,5,6]].forEach((r,i)=>r.forEach((v,j)=>{s+=c(12+j*30,40+i*30,v,i===0)}));
  [[1,0],[0,1],[1,1]].forEach((r,i)=>r.forEach((v,j)=>{s+=c(120+j*30,25+i*30,v,j===0)}));[[4,5],[10,11]].forEach((r,i)=>r.forEach((v,j)=>{s+=cell(226+j*30,40+i*30,26,v,i===0&&j===0?YE:DIM)}));
  return vsv(h,s+tx(108,76,'×','b','middle')+tx(205,76,'=','b','middle')+tx(55,26,'A (2×3)','vax','middle')+tx(150,16,'B (3×2)','vax','middle')+tx(255,26,'C (2×2)','vax','middle')+tx(160,140,'row · column: 1·1 + 2·0 + 3·1 = 4','ye','middle')+tx(160,162,'inner sizes must match: (2×3)(3×2)','vax','middle'),'Matrix multiplication as row times column')},
bnln(){const h=196;let s='';[['BatchNorm',14,'c'],['LayerNorm',170,'r']].forEach(([n,x0,m])=>{for(let i=0;i<4;i++)for(let j=0;j<5;j++){const hl=m==='c'?j===1:i===2;s+=rc(x0+j*27,24+i*27,23,23,hl?A:DIM,'',3)}
  s+=tx(x0+67,148,n,'b','middle')+tx(x0+67,168,m==='c'?'each column':'each row','vax','middle')});
  return vsv(h,s+tx(14,14,'rows = samples, columns = features','vax'),'Batch normalisation normalises columns, layer normalisation normalises rows')},
conv(){const h=200,I=[[0,0,1,1,0],[0,1,1,1,0],[1,1,1,1,1],[0,1,1,1,0],[0,0,1,0,0]];let s='';I.forEach((r,i)=>r.forEach((v,j)=>{s+=cell(10+j*24,30+i*24,21,v,i<3&&j<3?A:DIM,i<3&&j<3?1:.7)}));
  s+=rc(8,28,74,74,'none',YE,5,1,2.2)+tx(70,22,'input 5×5','vax','middle')+tx(138,92,'⊛','b','middle');
  [[1,0,1],[0,1,0],[1,0,1]].forEach((r,i)=>r.forEach((v,j)=>{s+=cell(156+j*20,56+i*20,18,v,YE)}));s+=tx(186,46,'kernel','vax','middle')+ar(222,90,240,90,WH,2);
  const O=[[3,4,4],[3,5,4],[3,3,3]];O.forEach((r,i)=>r.forEach((v,j)=>{s+=cell(246+j*24,54+i*24,21,v,i===0&&j===0?A:DIM)}));
  return vsv(h,s+tx(282,46,'feature map','vax','middle')+tx(160,186,'slide the kernel; each stop = one weighted sum','vax','middle'),'A 3 by 3 kernel sliding over a 5 by 5 input to make a feature map')},
pool(){const h=180,M=[[1,3,2,0],[5,6,1,2],[7,2,9,4],[1,0,3,8]],Q=[A,K,BL,YE];let s='';M.forEach((r,i)=>r.forEach((v,j)=>{s+=cell(20+j*30,26+i*30,27,v,Q[Math.floor(i/2)*2+Math.floor(j/2)],.55)}));
  s+=ar(150,86,184,86,WH,2)+tx(167,74,'max','vax','middle');[[6,2],[7,9]].forEach((r,i)=>r.forEach((v,j)=>{s+=cell(200+j*40,46+i*40,36,v,Q[i*2+j])}));
  return vsv(h,s+tx(80,16,'4×4 feature map','vax','middle')+tx(238,30,'2×2 output','vax','middle')+tx(160,172,'keep the strongest signal in each 2×2 window','vax','middle'),'Max pooling a 4 by 4 map down to 2 by 2')},
augment(){const h=176;let s='';const icon=(x,y,t)=>`<g transform="translate(${x} ${y}) ${t}"><rect x="-26" y="-26" width="52" height="52" rx="6" fill="${DIM}"/><circle cx="12" cy="-10" r="6" fill="${YE}"/><path d="M-24 22L-6 -4L6 10L14 2L24 22Z" fill="${A}"/></g>`;
  [['original',''],['flipped','scale(-1 1)'],['rotated','rotate(18)'],['zoomed','scale(1.3)'],['brighter','']].forEach(([n,t],i)=>{const x=34+i*63,y=62;s+=`<clipPath id="ag${i}"><rect x="${x-29}" y="${y-29}" width="58" height="58" rx="6"/></clipPath><g clip-path="url(#ag${i})">${icon(x,y,t)}${n==='brighter'?`<rect x="${x-29}" y="${y-29}" width="58" height="58" fill="#ffffff" opacity=".3"/>`:''}</g>`+tx(x,y+50,n,'sm','middle')});
  return vsv(h,s+tx(160,150,'same label, new looking examples','vax','middle')+tx(160,170,'(only changes that keep the label true)','vax','middle'),'One image turned into flipped, rotated, zoomed and brighter versions')},
attention(){const h=236,t=['The','cat','sat','because','it','tired'],W=[[.7,.1,.1,0,0,.1],[.2,.6,.1,0,0,.1],[.1,.4,.4,.1,0,0],[0,.1,.3,.5,.1,0],[0,.72,.08,.05,.1,.05],[0,.35,.1,.1,.15,.3]];let s='';
  t.forEach((w,i)=>{s+=tx(70,50+i*29,w,i===4?'ye':'','end');s+=`<text class="vt vax" text-anchor="start" transform="translate(${88+i*29} 32) rotate(-40)">${esc(w)}</text>`});
  W.forEach((r,i)=>r.forEach((v,j)=>{s+=rc(78+j*29,36+i*29,26,26,i===4?YE:A,'',3,.1+v*.9)}));
  return vsv(h,s+tx(160,226,'"it" pays most attention to "cat"','ye','middle'),'An attention matrix where the word it attends to cat')},
diffusion(){const h=150;let s='';for(let k=0;k<5;k++){const x=8+k*63;s+=`<clipPath id="df${k}"><rect x="${x}" y="20" width="54" height="54" rx="6"/></clipPath><g clip-path="url(#df${k})"><rect x="${x}" y="20" width="54" height="54" fill="${DIM}"/><circle cx="${x+38}" cy="36" r="7" fill="${YE}" opacity="${k/4}"/><path d="M${x} 74L${x+18} 46L${x+30} 60L${x+40} 50L${x+54} 74Z" fill="${A}" opacity="${k/4}"/>`;
  vs=50+k;for(let i=0;i<90*(1-k/4);i++)s+=rc(x+vr()*52,20+vr()*52,3,3,vr()<.5?WH:NE,'',0,.7);s+='</g>';if(k<4)s+=ar(x+56,47,x+62,47,NE,1.4)}
  return vsv(h,s+tx(8,94,'pure noise','vax')+tx(312,94,'image','hl','end')+tx(160,122,'the model removes a little noise each step','vax','middle')+tx(160,142,'(training: add noise, learn to undo it)','vax','middle'),'Generating an image by removing noise step by step')},
image(){const h=190;let s='';vs=2;for(let i=0;i<6;i++)for(let j=0;j<6;j++){const v=Math.round(40+180*Math.exp(-((i-2.5)**2+(j-2.5)**2)/6)+vr()*20);s+=rc(14+j*22,24+i*22,20,20,`rgb(${v},${v},${v})`,'',2)+(i===2&&j<3?tx(24+j*22,38+i*22,String(v),'tiny','middle'):'')}
  [['#ff6b6b',0],['#5ee08a',12],['#67b7ff',24]].forEach(([c,o])=>{s+=rc(186+o,30+o,96,96,c,'',6,.75)});
  return vsv(h,s+tx(80,16,'grayscale: one number per pixel','vax','middle')+tx(246,16,'colour: 3 channels','vax','middle')+tx(80,170,'0 = black, 255 = white','vax','middle')+tx(246,170,'shape 224 × 224 × 3','ye','middle'),'An image as a grid of pixel numbers with three colour channels')},
boxes(){const h=196;let s=rc(10,10,300,150,'#13204f','',10)+rc(10,120,300,40,'#1b2a5e','',0);
  s+=rc(40,84,110,44,'#3b4fd8','',10)+ci(66,130,10,INK)+ci(124,130,10,INK)+ci(228,62,12,K)+rc(218,76,20,46,K,'',8);
  s+=rc(32,74,126,66,'none',YE,4,1,2.2)+rc(206,44,44,86,'none',A,4,1,2.2)+rc(32,56,82,18,YE,'',3)+tx(36,69,'car 0.94','tiny')+rc(206,26,78,18,A,'',3)+tx(210,39,'person 0.88','tiny');
  return vsv(h,s+tx(160,184,'each object: a class, a box and a confidence','vax','middle'),'An image with labelled bounding boxes around a car and a person')},
iou(){const h=200;let s=rc(16,24,120,86,A,'',6,.22)+rc(74,50,120,86,K,'',6,.22)+rc(74,50,62,60,YE,'',0,.55)+rc(16,24,120,86,'none',A,6,1,2)+rc(74,50,120,86,'none',K,6,1,2);
  return vsv(h,s+tx(18,16,'ground truth','hl')+tx(194,152,'prediction','sk','end')+tx(105,84,'overlap','b','middle')+tx(316,58,'IoU =','ye','end')+tx(316,76,'overlap ÷ union','ye','end')+tx(316,94,'≈ 0.22','ye','end')+tx(160,178,'Dice = 2 × overlap ÷ (A + B) ≈ 0.36','vax','middle'),'Two overlapping boxes showing intersection over union')},
seg(){const h=196;let s='';for(let i=0;i<8;i++)for(let j=0;j<14;j++){const road=i>5,car=i>=4&&i<=6&&j>=3&&j<=7,per=j>=10&&j<=11&&i>=2&&i<=6;s+=rc(12+j*21,12+i*16,20,15,car?BL:per?K:road?'#4a5684':'#1d3670','',2)}
  return vsv(h,s+rc(12,150,14,14,BL,'',3)+tx(30,162,'car','sm')+rc(72,150,14,14,K,'',3)+tx(90,162,'person','sm')+rc(150,150,14,14,'#4a5684','',3)+tx(168,162,'road','sm')+rc(214,150,14,14,'#1d3670','',3)+tx(232,162,'sky','sm')+tx(160,188,'every pixel gets a class','vax','middle'),'A pixel grid where every pixel is labelled car, person, road or sky')},
patches(){const h=180;let s='';for(let i=0;i<3;i++)for(let j=0;j<3;j++){s+=rc(12+j*30,30+i*30,28,28,i===1&&j===1?A:DIM,'',3)+tx(26+j*30,48+i*30,String(i*3+j+1),'sm','middle')}
  s+=ar(108,74,132,74,WH,2);for(let k=0;k<10;k++)s+=rc(138+k*17,62,15,24,k?(k===5?A:DIM):YE,'',3);
  return vsv(h,s+tx(56,20,'image → 3×3 patches','vax','middle')+tx(146,104,'[CLS]','ye','middle')+tx(230,52,'tokens for a transformer','vax','middle')+tx(160,140,'CLIP: image and text vectors meet','hl','middle')+tx(160,160,'in one shared space','hl','middle'),'An image cut into patches that become transformer tokens')},
gradcam(){const h=188;let s=`<defs><radialGradient id="hg1"><stop offset="0" stop-color="#ff5a3c" stop-opacity=".9"/><stop offset=".5" stop-color="#f7e463" stop-opacity=".5"/><stop offset="1" stop-color="#f7e463" stop-opacity="0"/></radialGradient></defs>`;
  [['good: looks at the dog',14,[80,86]],['shortcut: looks at the watermark',170,[290,128]]].forEach(([n,x0,[hx,hy]],i)=>{s+=rc(x0,14,136,126,'#13204f','',8)+`<ellipse cx="${x0+64}" cy="86" rx="34" ry="26" fill="#8c6a4a"/><circle cx="${x0+40}" cy="66" r="16" fill="#8c6a4a"/>`+tx(x0+120,132,'©','vax','middle')+`<circle cx="${hx}" cy="${hy}" r="${i?22:44}" fill="url(#hg1)"/>`+tx(x0+68,158,i?'shortcut:':'good:',i?'sk':'hl','middle')+tx(x0+68,174,i?'looks at the ©':'looks at the dog',i?'sk':'hl','middle')});
  return vsv(h+12,s+tx(160,194,'heat = regions that drove the prediction','vax','middle'),'Grad-CAM heatmaps on the dog versus on a watermark shortcut')},
broadcast(){const h=176;let s='';const c=(x,y,v,f,o)=>cell(x,y,24,v,f,o);[[1,2,3],[4,5,6],[7,8,9]].forEach((r,i)=>r.forEach((v,j)=>{s+=c(10+j*27,40+i*27,v,DIM)}));
  s+=tx(102,84,'+','b','middle');[10,20,30].forEach((v,j)=>{s+=c(114+j*27,40,v,A)+c(114+j*27,67,v,A,.35)+c(114+j*27,94,v,A,.35)});
  s+=tx(206,84,'=','b','middle');[[11,22,33],[14,25,36],[17,28,39]].forEach((r,i)=>r.forEach((v,j)=>{s+=c(218+j*31,40+i*27,v,YE)}));
  return vsv(h,s+tx(50,28,'(3, 3)','vax','middle')+tx(154,28,'(3,) stretched','vax','middle')+tx(264,28,'(3, 3)','vax','middle')+tx(160,150,'the row is copied down without using memory','vax','middle'),'NumPy broadcasting a row across a matrix')}
};

/* ---- trees and model diagrams ---- */
const TREE={
decision(){const h=214;let s=ln(160,40,86,100,NE,1.6)+ln(160,40,240,100,NE,1.6)+ln(86,100,44,162,NE,1.6)+ln(86,100,130,162,NE,1.6);
  s+=box(160,34,176,30,'amount > ₹50,000?',DIM,'b','')+box(86,100,124,30,'new device?',DIM,'b')+box(240,100,96,30,'genuine',BL,'b')+box(44,166,76,30,'fraud',K,'b')+box(130,166,80,30,'review',YE,'');
  return vsv(h,s+tx(114,72,'yes','vax','end')+tx(206,72,'no','vax')+tx(58,138,'yes','vax','end')+tx(112,138,'no','vax')+tx(306,208,'each split makes groups purer','vax','end'),'A small decision tree for fraud')},
forest(){const h=200;let s='';const t=(x,c)=>ln(x,40,x-20,74,NE,1.4)+ln(x,40,x+20,74,NE,1.4)+ci(x,40,8,WH)+ci(x-20,78,7,c)+ci(x+20,78,7,NE);
  [[54,'fraud',K],[160,'genuine',BL],[266,'fraud',K]].forEach(([x,v,c],i)=>{s+=tx(x,20,'tree '+(i+1),'vax','middle')+t(x,c)+tx(x,106,v,i===1?'bl':'sk','middle')+ar(x,114,160,148,NE,1.4)});
  return vsv(h,s+box(160,164,150,30,'vote: fraud (2 of 3)',K,'b')+tx(160,196,'each tree sees a different bootstrap sample','vax','middle'),'Three trees vote and the majority wins')},
boost(){const h=196;let s='';[[50,[.9,.7,.5,.8]],[160,[.45,.3,.2,.35]],[270,[.15,.1,.08,.12]]].forEach(([x,er],i)=>{s+=box(x,32,88,28,'model '+(i+1),i?A:DIM,'b');
  er.forEach((e,j)=>{s+=rc(x-36+j*19,120-e*60,14,e*60,K,'',2,.85)});s+=tx(x,138,'errors left','vax','middle');if(i<2)s+=ar(x+46,32,x+64,32,WH,2)});
  return vsv(h,s+tx(160,166,'each model learns the previous errors','hl','middle')+tx(160,188,'final = model 1 + model 2 + model 3','ye','middle'),'Models trained in sequence, each shrinking the remaining errors')},
ensemble(){const h=190;let s='';['logistic','XGBoost','KNN'].forEach((m,i)=>{const y=32+i*54;s+=box(60,y,96,30,m,DIM,'b')+ar(110,y,186,96,NE,1.5)});
  return vsv(h,s+box(232,96,96,36,'meta-model',A,'b')+tx(232,138,'learns whom to trust','vax','middle')+tx(232,158,'stacking','hl','middle'),'Three different models feed a meta-model')}
};

/* ---- network diagrams ---- */
function layers(sizes,X0,X1,Y0,Y1,o={}){let s='',P=[];sizes.forEach((n,l)=>{const x=X0+l*(X1-X0)/(sizes.length-1);P.push([...Array(n)].map((_,i)=>[x,Y0+(i+.5)*(Y1-Y0)/n]))});
  for(let l=0;l<P.length-1;l++)P[l].forEach((a,i)=>P[l+1].forEach((b,j)=>{const off=o.drop&&(o.drop.has(l+':'+i)||o.drop.has((l+1)+':'+j));if(!off)s+=ln(a[0],a[1],b[0],b[1],NE,1,'',.35)}));
  P.forEach((L,l)=>L.forEach(([x,y],i)=>{const off=o.drop&&o.drop.has(l+':'+i);s+=ci(x,y,9,off?INK:l===0?BL:l===P.length-1?YE:A,off?NE:'',1.5);if(off)s+=ln(x-5,y-5,x+5,y+5,K,2)+ln(x-5,y+5,x+5,y-5,K,2)}));return s}
const NET={
mlp(){const h=200;return vsv(h,layers([3,5,4,1],40,280,20,160)+tx(40,186,'input','bl','middle')+tx(120,186,'hidden','hl','middle')+tx(200,186,'hidden','hl','middle')+tx(280,186,'output','ye','middle'),'A multilayer perceptron with two hidden layers')},
backprop(){const h=200;return vsv(h,layers([2,3,1],70,250,40,150)+ar(70,20,250,20,BL,2)+tx(160,14,'forward: inputs → prediction → loss','bl','middle')+ar(250,176,70,176,K,2)+tx(160,196,'backward: chain rule → every weight’s gradient','sk','middle'),'Forward pass to the loss, then gradients flow backwards')},
dropout(){const h=196;return vsv(h,layers([3,5,4,1],40,280,20,160,{drop:new Set(['1:1','1:3','2:0','2:2'])})+tx(160,188,'training: random units switched off (p = 0.5)','sk','middle'),'A network with some units dropped out')},
rnn(){const h=190;let s='';['I','love','tea'].forEach((w,i)=>{const x=70+i*90;s+=box(x,90,56,40,'h'+(i+1),A,'b')+ar(x,150,x,112,NE,1.5)+tx(x,166,w,'','middle')+ar(x,70,x,40,NE,1.5)+tx(x,28,'y'+(i+1),'ye','middle');if(i<2)s+=ar(x+28,90,x+62,90,YE,2.2)});
  return vsv(h,s+tx(160,186,'same weights at every step; hidden state carries memory','vax','middle'),'An unrolled RNN passing a hidden state between steps')},
lstm(){const h=190;let s=rc(30,40,260,110,DIM,'',14)+ar(20,58,300,58,YE,3)+tx(160,30,'cell state: long-term memory','ye','middle');
  [['forget',90],['input',160],['output',230]].forEach(([g,x])=>{s+=ci(x,104,20,A)+tx(x,109,'σ','b','middle')+tx(x,142,g,'sm','middle')+ln(x,84,x,62,A,2)});
  return vsv(h,s+tx(160,176,'gates decide what to keep, add and output','vax','middle'),'An LSTM cell with forget, input and output gates on the cell state')},
seq2seq(){const h=184;let s='';['I','love','tea'].forEach((w,i)=>{s+=box(34+i*46,92,40,30,w,DIM,'sm')});s+=ar(150,92,172,92,YE,2.2)+box(194,92,36,32,'c',YE,'b');
  ['J’aime','le','thé'].forEach((w,i)=>{const y=40+i*52;s+=ar(213,92,242,y,NE,1.4)+box(278,y,64,30,w,A,'sm')});
  return vsv(h,s+tx(80,136,'encoder reads','vax','middle')+tx(194,136,'context','ye','middle')+tx(278,180,'decoder writes','hl','middle'),'An encoder reads a sentence into a context vector and a decoder writes the translation')},
autoencoder(){const h=180;let s=`<path d="M40 30L130 70L130 110L40 150Z" fill="${A}" opacity=".6"/><path d="M280 30L190 70L190 110L280 150Z" fill="${BL}" opacity=".6"/>`+rc(138,70,44,40,YE,'',6);
  return vsv(h,s+tx(85,94,'encoder','b','middle')+tx(160,94,'code','b','middle')+tx(235,94,'decoder','b','middle')+tx(40,172,'input','vax','middle')+tx(280,172,'rebuilt input','vax','middle')+tx(160,24,'squeeze, then rebuild','hl','middle'),'An encoder narrowing to a small code and a decoder rebuilding the input')},
gan(){const h=196;return vsv(h,box(60,50,90,30,'noise',DIM,'sm')+ar(60,66,60,92,NE,1.6)+box(60,110,110,34,'generator',A,'b')+ar(116,110,150,110,NE,1.8)+box(186,110,64,28,'fake',K,'sm')+box(186,40,64,28,'real',BL,'sm')+ar(218,40,244,90,NE,1.6)+ar(218,110,244,110,NE,1.6)+box(276,110,80,52,'judge',YE,'b')+tx(276,158,'real or fake?','vax','middle')+pa('M276 136C276 186 60 196 60 128',NE,1.4,'none','4 3')+tx(160,192,'each improves by fooling or catching the other','vax','middle'),'A generator and a discriminator competing')},
lora(){const h=186;let s=rc(20,30,110,110,DIM,'',6)+tx(75,90,'W (frozen)','b','middle')+tx(152,90,'+','b','middle');
  s+=rc(176,30,26,110,A,'',5)+tx(189,156,'B','hl','middle')+tx(214,90,'×','b','middle')+rc(226,72,94,26,A,'',5)+tx(273,116,'A','hl','middle');
  return vsv(h,s+tx(75,156,'d × d','vax','middle')+tx(250,60,'r = 8','ye','middle')+tx(160,178,'train only the small B and A matrices','hl','middle'),'A frozen weight matrix plus a trainable low-rank update B times A')}
};

/* ---- git graphs ---- */
const G={c:(x,y,l,f=A,o=1)=>ci(x,y,9,f,'',1,o)+(l?tx(x,y+26,l,'tiny','middle'):''),tag:(x,y,t,f=YE)=>{const w=t.length*7+14;return rc(x-w/2,y-11,w,20,f,'',6)+tx(x,y+3.5,t,'tagt','middle')}};
const GIT={
init(){return vsv(150,rc(20,40,110,74,DIM,'',8)+tx(75,82,'my-project/','b','middle')+ar(140,77,178,77,WH,2)+tx(159,66,'git init','ye','middle')+rc(188,40,116,74,DIM,'',8)+tx(246,70,'my-project/','b','middle')+rc(206,80,80,22,A,'',5)+tx(246,95,'.git/','b','middle')+tx(160,142,'.git holds the entire history','vax','middle'),'git init adds a .git folder')},
log(){let s='';[['e4f1','Add early stopping'],['b7c2','Fix data leakage'],['9a03','Train baseline'],['31d8','Initial commit']].forEach(([hsh,m],i)=>{const y=26+i*38;s+=(i<3?ln(30,y,30,y+38,A,2.5):'')+ci(30,y,8,i?A:YE)+tx(48,y+5,hsh,'mono')+tx(96,y+5,m,'')});
  return vsv(166,s+G.tag(270,26,'HEAD → main'),'git log lists commits, newest first')},
branch(){let s=ln(30,64,230,64,A,3)+ln(130,64,170,124,K,3)+ln(170,124,250,124,K,3);[[30,'A'],[130,'B'],[220,'C']].forEach(([x,l])=>{s+=G.c(x,64)+tx(x,44,l,'sm','middle')});
  [[170,'D'],[250,'E']].forEach(([x,l])=>{s+=G.c(x,124,'',K)+tx(x,152,l,'sm','middle')});
  return vsv(176,s+G.tag(272,64,'main')+G.tag(286,124,'feature',K)+tx(160,172,'a branch is just a movable label','vax','middle'),'A feature branch splitting off main')},
switch(){let s=ln(30,60,250,60,A,3)+ln(110,60,150,120,K,3)+ln(150,120,250,120,K,3)+G.c(30,60)+G.c(110,60)+G.c(190,60)+G.c(250,60)+G.c(190,120,'',K)+G.c(250,120,'',K);
  return vsv(170,s+G.tag(292,60,'main')+G.tag(292,120,'feature',K)+rc(258,84,62,22,'none',YE,6,1,1.5)+tx(289,99,'HEAD','b','middle')+ar(289,84,289,72,NE,1.3,'3 2')+ar(289,106,289,110,YE,2)+tx(160,160,'switch moves HEAD; files change to match','vax','middle'),'HEAD moving from main to feature')},
merge(){let s=ln(30,60,262,60,A,3)+ln(100,60,140,120,K,3)+ln(140,120,210,120,K,3)+ln(210,120,250,60,K,3);s+=G.c(30,60)+G.c(100,60)+G.c(170,60)+G.c(250,60,'',YE)+G.c(140,120,'',K)+G.c(210,120,'',K);
  return vsv(170,s+G.tag(294,60,'main')+tx(250,38,'merge commit','ye','middle')+tx(175,148,'feature','sk','middle')+tx(160,166,'both histories kept, joined by one commit','vax','middle'),'A merge commit joining a feature branch into main')},
rebase(){let s=tx(10,22,'before','vax')+ln(30,42,180,42,A,3)+ln(80,42,110,82,K,3)+ln(110,82,160,82,K,3)+G.c(30,42)+G.c(80,42)+G.c(150,42)+G.c(110,82,'',K)+G.c(160,82,'',K);
  s+=tx(10,124,'after','vax')+ln(30,144,290,144,A,3)+G.c(30,144)+G.c(80,144)+G.c(150,144)+G.c(210,144,'',K)+G.c(270,144,'',K)+tx(210,172,'D′','sk','middle')+tx(270,172,'E′','sk','middle');
  return vsv(186,s+tx(306,88,'replayed on top','ye','end')+tx(306,104,'of the latest main','ye','end'),'Feature commits replayed on top of main as a straight line')},
reset(){let s=ln(30,70,250,70,A,3)+G.c(30,70)+G.c(110,70)+G.c(190,70)+G.c(250,70,'',K,.35);
  return vsv(176,s+G.tag(190,40,'main')+ar(250,40,214,40,YE,1.8,'4 3')+tx(250,100,'C','sk','middle')+tx(160,130,'--soft: changes stay staged','hl','middle')+tx(160,148,'--mixed: changes unstaged','bl','middle')+tx(160,166,'--hard: changes deleted','sk','middle'),'git reset moving the branch pointer back one commit')},
revert(){let s=ln(30,70,290,70,A,3)+G.c(30,70)+G.c(100,70)+G.c(170,70,'',K)+G.c(250,70,'',YE)+pa('M250 55C230 22 190 22 172 55',YE,1.6,'none','4 3');
  return vsv(150,s+G.tag(290,42,'main')+tx(170,100,'bad commit','sk','middle')+tx(250,100,'undoes it','ye','middle')+tx(160,136,'history kept: safe on shared branches','vax','middle'),'git revert adds a new commit that undoes an old one')},
amend(){let s=ln(30,70,180,70,A,3)+G.c(30,70)+G.c(100,70)+G.c(180,70,'',NE,.35)+ln(100,70,250,70,A,3)+G.c(250,70,'',YE);
  return vsv(150,s+tx(180,100,'old','vax','middle')+tx(250,100,'amended','ye','middle')+G.tag(270,40,'main')+tx(160,136,'only before you push','sk','middle'),'git commit --amend replaces the last commit')},
stash(){return vsv(170,box(60,60,100,44,'messy desk',K,'b')+ar(112,52,198,52,NE,1.8)+tx(155,42,'git stash','ye','middle')+box(250,60,100,44,'stash@{0}',A,'b')+ar(198,76,112,76,NE,1.8)+tx(155,96,'git stash pop','ye','middle')+tx(60,104,'clean desk now','vax','middle')+tx(160,150,'switch branches, fix something, come back','vax','middle'),'git stash puts work aside and stash pop brings it back')},
bisect(){let s='';for(let i=0;i<9;i++){const x=24+i*34,c=i<6?BL:K;s+=(i<8?ln(x,70,x+34,70,AX,2):'')+G.c(x,70,'',i===6?YE:c,i===6?1:.75)}
  return vsv(180,s+tx(24,46,'good','bl','middle')+tx(296,46,'bad','sk','middle')+tx(228,112,'found in 3 steps','ye','middle')+ar(228,98,228,84,YE,1.6)+tx(160,140,'test the middle, keep the half with the bug','vax','middle')+tx(160,166,'9 commits need only ⌈log2 9⌉ = 4 tests at most','vax','middle'),'git bisect halving a range of commits to find the bad one')},
tag(){let s=ln(30,80,290,80,A,3);[30,100,170,240,290].forEach(x=>{s+=G.c(x,80)});
  return vsv(150,s+G.tag(100,48,'v1.0')+G.tag(240,48,'v1.1')+ln(100,58,100,71,YE,1.5)+ln(240,58,240,71,YE,1.5)+tx(160,124,'a permanent name for a release','vax','middle'),'Tags marking release commits')},
cherry(){let s=ln(30,50,250,50,A,3)+ln(80,50,120,110,K,3)+ln(120,110,250,110,K,3)+G.c(30,50)+G.c(80,50)+G.c(160,50)+G.c(250,50,'',YE)+G.c(120,110,'',K)+G.c(185,110,'',K)+G.c(250,110,'',K);
  return vsv(176,s+pa('M185 100C200 70 230 60 244 56',YE,1.8,'none','4 3')+tx(185,136,'the fix you need','sk','middle')+tx(250,28,'copy of it','ye','middle')+G.tag(292,50,'main')+tx(160,166,'copy one commit, not the whole branch','vax','middle'),'git cherry-pick copying one commit onto main')},
squash(){let s='';['wip','fix','typo','more'].forEach((m,i)=>{const x=40+i*48;s+=(i<3?ln(x,50,x+48,50,K,2):'')+G.c(x,50,'',K)+tx(x,78,m,'sm','middle')});
  return vsv(190,s+ar(110,100,110,124,WH,2)+tx(130,116,'pick, squash, squash, squash','ye')+G.c(110,150,'',A)+tx(126,155,'Add retrieval evaluation','')+tx(160,184,'tidy history before you share it','vax','middle'),'Four small commits squashed into one')}
};

/* ---- set diagrams for joins ---- */
const VENN={joins(){let s='';[['INNER',0],['LEFT',1],['ANTI (LEFT … NULL)',2],['FULL',3]].forEach(([n,k],i)=>{const cx=44+(i%2)*160,cy=50+Math.floor(i/2)*104,id='vj'+i;
  s+=`<clipPath id="${id}a"><circle cx="${cx+14}" cy="${cy}" r="30"/></clipPath>`;
  if(k===0)s+=`<circle cx="${cx+46}" cy="${cy}" r="30" fill="${A}" clip-path="url(#${id}a)"/>`;
  if(k===1)s+=ci(cx+14,cy,30,A);
  if(k===2)s+=ci(cx+14,cy,30,A)+`<circle cx="${cx+46}" cy="${cy}" r="30" fill="${INK}" clip-path="url(#${id}a)"/>`;
  if(k===3)s+=ci(cx+14,cy,30,A)+ci(cx+46,cy,30,A);
  s+=ci(cx+14,cy,30,'none',WH,1.5)+ci(cx+46,cy,30,'none',WH,1.5)+tx(cx+30,cy+48,n,'b','middle')+tx(cx-24,cy-24,'A','vax','middle')+tx(cx+86,cy-24,'B','vax','middle')});
  return vsv(206,s,'Venn diagrams for inner, left, anti and full joins')}};

/* ---- HTML diagrams ---- */
const hesc=s=>esc(String(s));
const SEGC=['var(--sc)','#8a93b8','#67b7ff','#4fc1c6','#ff8fc7'],segc=(c,i)=>c==='b'?'#67b7ff':c==='k'?'#ff8fc7':SEGC[i%5];

const VIS={
flow(a){return `<div class="vflow">${a[0].map((x,i)=>{const hl=x.startsWith('*');return `<span class="vgrp">${i?'<i class="varr" aria-hidden="true"></i>':''}<span class="vstep${hl?' on':''}"><b>${i+1}</b>${hesc(hl?x.slice(1):x)}</span></span>`}).join('')}</div>`},
compare(a){const best=a[1]??-1;return `<div class="vcmp" style="--n:${a[0].length}">${a[0].map(([t,l],i)=>`<div class="vcol${i===best?' on':''}"><b>${hesc(t)}</b><span>${hesc(l)}</span></div>`).join('')}</div>`},
stack(a){const pyr=a[1]==='pyramid',n=a[0].length;return `<div class="vstk${pyr?' pyr':''}">${a[0].map((x,i)=>{const hl=x.startsWith('*');return `<div class="vlay${hl?' on':''}"${pyr?` style="width:${Math.round(40+60*i/(n-1||1))}%"`:''}>${hesc(hl?x.slice(1):x)}</div>`}).join('')}</div>`},
table(a){const [hd,...rows]=a[0];return `<div class="vtbl"><table><thead><tr>${hd.map(c=>`<th>${hesc(c)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(c=>{const hl=String(c).startsWith('*');return `<td${hl?' class="on"':''}>${hesc(hl?String(c).slice(1):c)}</td>`}).join('')}</tr>`).join('')}</tbody></table></div>`},
tables(a){return `<div class="vtbls">${VIS.table([a[0]])}<span class="vtarr">${hesc(a[2]||'')}</span>${VIS.table([a[1]])}</div>`},
bars(a){const mx=Math.max(...a[0].map(r=>r[1]));return `<div class="vbars">${a[0].map(([l,v],i)=>`<div class="vbar"><span>${hesc(l)}</span><span class="vtrack"><i style="width:${Math.max(1.5,v/mx*100)}%"${i===(a[2]??0)?' class="on"':''}></i></span><b>${hesc(v)}${hesc(a[1]||'')}</b></div>`).join('')}</div>${a[3]?`<p class="vnote">${hesc(a[3])}</p>`:''}`},
split(a){const k=a[0];
  if(k==='tvt')return VIS.seg([[['Train 70%',70,''],['Validation 15%',15,'b'],['Test 15%',15,'k']],'fit on train, tune on validation, report on test once']);
  if(k==='kfold')return `<div class="vk">${[0,1,2,3,4].map(r=>`<div><em>fold ${r+1}</em>${[0,1,2,3,4].map(c=>`<span class="${c===r?'b':''}"></span>`).join('')}</div>`).join('')}</div><p class="vnote">each part is the validation set once; average the 5 scores</p>`;
  if(k==='time')return VIS.seg([[['Train: January to September',75,''],['Test: October to December',25,'k']],'time flows left to right: never train on the future. Same idea for groups: one customer never sits on both sides']);
  if(k==='chunks')return `<div class="vchunks">${[0,1,2,3].map(i=>`<span style="left:${i*23}%"><b>chunk ${i+1}</b></span>`).join('')}</div><p class="vnote">500-token chunks with about 50 tokens of overlap, so no sentence is cut off from its context</p>`;
  return ''},
seg(a){return `<div class="vsegbar">${a[0].map(([l,w,c],i)=>`<span style="flex:${w};background:${segc(c,i)}"></span>`).join('')}</div><div class="vleg">${a[0].map(([l,w,c],i)=>`<span><i style="background:${segc(c,i)}"></i>${hesc(l)}</span>`).join('')}</div>${a[1]?`<p class="vnote">${hesc(a[1])}</p>`:''}`},
tokens(a){return `<div class="vtok">${a[0].map(t=>Array.isArray(t)?`<span class="on"><b>${hesc(t[0])}</b><em>${hesc(t[1])}</em></span>`:`<span><b>${hesc(t)}</b></span>`).join('')}</div>${a[1]?`<p class="vnote">${hesc(a[1])}</p>`:''}`},
diff(a){return `<pre class="vdiff">${a[0].map(l=>{const c=l[0]==='+'?'add':l[0]==='-'?'del':/^(<<<<<<<|=======|>>>>>>>)/.test(l)?'cf':'';return `<span class="${c}">${hesc(l)||' '}</span>`}).join('')}</pre>`},
hub(a){const n=a[1].length,cx=160,cy=95,rx=112,ry=64;let s='';
  if(a[3]==='cause'){s+=ar(160,48,100,104,A,2)+ar(160,48,220,104,A,2)+ln(130,118,190,118,NE,1.5,'4 4')+tx(160,112,'✕','sk','middle')+pill(160,34,a[0],A,'b')+pill(78,118,a[1][0],DIM,'sm')+pill(242,118,a[1][1],DIM,'sm');
    return vsv(186,s+tx(160,148,'no arrow between them','sk','middle')+(a[2]?tx(160,176,a[2],'vax','middle'):''),a[0]+' causes both '+a[1].join(' and '))}
  const st=-Math.PI/2+(n%2===0&&n>2?Math.PI/n:0),P=a[1].map((t,i)=>[cx+rx*Math.cos(st+i*2*Math.PI/n),cy+ry*Math.sin(st+i*2*Math.PI/n)]);
  P.forEach(([x,y])=>{s+=ln(cx,cy,x,y,A,1.6,'',.7)});a[1].forEach((t,i)=>{s+=pill(P[i][0],P[i][1],t,DIM,'sm')});
  return vsv(196,s+pill(cx,cy,a[0],A,'b')+(a[2]?tx(160,190,a[2],'vax','middle'):''),a[0]+' connected to '+a[1].join(', '))},
cycle(a){const n=a[0].length,cx=160,cy=100,rx=112,ry=70;let s=`<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="${A}" stroke-width="2" stroke-dasharray="6 5" opacity=".7"/>`;
  a[0].forEach((t,i)=>{const an=-Math.PI/2+(i+.5)*2*Math.PI/n,x=cx+rx*Math.cos(an),y=cy+ry*Math.sin(an),d=an+Math.PI/2;s+=ar(x-6*Math.cos(d),y-6*Math.sin(d),x+6*Math.cos(d),y+6*Math.sin(d),YE,2)});
  a[0].forEach((t,i)=>{const an=-Math.PI/2+i*2*Math.PI/n,x=cx+rx*Math.cos(an),y=cy+ry*Math.sin(an);s+=pill(x,y,t,i?DIM:A,'sm')});
  return vsv(200,s+(a[1]?tx(cx,cy+5,a[1],'vax','middle'):''),'A loop: '+a[0].join(', then '))},
lanes(a){const L=a[0],n=L.length,cw=VW/n,mx=Math.max(...L.map(l=>l[1].length)),sh=32,gp=16,top=16,ty=top+18+mx*(sh+gp)+26;let s='';
  L.forEach(([lab,st],i)=>{const cx=cw*(i+.5);s+=tx(cx,top,lab,'hl b','middle');st.forEach((t,j)=>{const y=top+18+j*(sh+gp)+sh/2;s+=box(cx,y,cw-26,sh,t,DIM,'sm');if(j<st.length-1)s+=ar(cx,y+sh/2,cx,y+sh/2+gp,NE,1.5)});
    s+=ar(cx,top+18+(st.length-1)*(sh+gp)+sh,VW/2+(i-(n-1)/2)*36,ty-16,A,1.8)});
  return vsv(ty+22,s+box(VW/2,ty+2,150,32,a[1],A,'b'),L.map(l=>l[0]).join(' and ')+' columns processed separately, then combined into '+a[1])},
gitmap(a){return fig('gitmap',a[0])},
plot(a){return PLOT[a[0]]()},scatter(a){return SCAT[a[0]]()},grid(a){return GRID[a[0]]()},tree(a){return TREE[a[0]]()},net(a){return NET[a[0]]()},git(a){return GIT[a[0]]()},venn(a){return VENN[a[0]]()}
};
function vis(c){if(!c.v)return '';let out='';try{out=VIS[c.v[0]](c.v.slice(1))}catch(e){out=''}
  return out?`<div class="sec"><div class="lab">Picture it</div><div class="vis">${out}</div></div>`:''}
