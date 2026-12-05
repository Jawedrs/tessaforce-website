{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* triangle mosaic: <div class="mosaic" data-seed="3" data-tone="deep|co"> */
function mosaic(box){
 const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
 svg.setAttribute('aria-hidden','true');svg.setAttribute('preserveAspectRatio','none');box.appendChild(svg);
 const tone=box.dataset.tone||'deep';
 const base=tone==='co'?['#1f3ad0','#2340e0','#2a48ee','#1c34bd','#3150f0']:['#0d1650','#111d66','#16247a','#0f1a5c','#1a2a8a','#13206e'];
 const draw=first=>{
  const W=box.clientWidth,H=box.clientHeight;if(!W||!H)return;
  let seed=+(box.dataset.seed||7);const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  const s=W<640?52:80,h=s*.866,cols=Math.ceil(W/(s/2))+2,rows=Math.ceil(H/h)+1;
  svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
  const R=[{x:.62,y:.3,r:.09,c:'#ff5a7a'},{x:.8,y:.62,r:.11,c:'#8ea2ff'},{x:.92,y:.22,r:.08,c:'#ffffff'},{x:.7,y:.85,r:.06,c:'#2340e0'}];
  let out='';
  for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
   const x=c*s/2-s/2,y=r*h,up=(c+r)%2===0;
   const p=up?`${x},${y+h} ${x+s/2},${y} ${x+s},${y+h}`:`${x},${y} ${x+s},${y} ${x+s/2},${y+h}`;
   const cx=x+s/2,cy=y+h/2;let f=base[Math.floor(rnd()*base.length)];
   for(const g of R){if(Math.hypot(cx-g.x*W,(cy-g.y*H)*1.2)<g.r*W*(.7+rnd()*.6))f=g.c}
   const d=(!first||reduce)?0:Math.round((cx/W)*800+rnd()*400);
   out+=`<polygon points="${p}" fill="${f}" style="opacity:${first&&!reduce?0:1};transition:opacity .6s ${d}ms,fill .4s"/>`;
  }
  svg.innerHTML=out;
  if(first&&!reduce)requestAnimationFrame(()=>requestAnimationFrame(()=>svg.querySelectorAll('polygon').forEach(p=>p.style.opacity=1)));
 };
 draw(true);
 let t;const ro=new ResizeObserver(()=>{clearTimeout(t);t=setTimeout(()=>draw(false),150)});ro.observe(box);
 svg.addEventListener('pointerover',e=>{const p=e.target;if(p.tagName!=='polygon')return;const o=p.getAttribute('fill');p.setAttribute('fill','#ff5a7a');setTimeout(()=>p.setAttribute('fill',o),800)});
}
document.querySelectorAll('.mosaic').forEach(mosaic);

/* Real-time 3D on <canvas class="globe">: data-form="globe" (tessellated icosphere) or "hex" (logo hex-prism cluster).
   Canvas 2D, DPR capped at 2, paused offscreen / by the Pause button, static under reduced motion. */
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const nrm=v=>{const l=Math.hypot(v[0],v[1],v[2])||1;return [v[0]/l,v[1]/l,v[2]/l]};
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const rot=(v,a,b)=>{const ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),x1=v[0]*ca+v[2]*sa,z1=-v[0]*sa+v[2]*ca;return [x1,v[1]*cb-z1*sb,v[1]*sb+z1*cb]};
const ease=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3);
const KEY=nrm([-.55,.75,.85]),HALF=nrm([KEY[0],KEY[1],KEY[2]+1]),FILL=nrm([.6,-.5,.4]),RIM=nrm([.9,.15,-.45]);
const CO=[35,64,224],CO2=[47,75,255],DEEP=[18,30,110],PERI=[142,162,255],CORAL=[255,90,122];
/* shade a view-space normal: key + cobalt fill + coral rim + specular */
function shade(c,nn,rimC=CORAL,amb=.24){
 const d=Math.max(0,dot(nn,KEY)),f=Math.max(0,dot(nn,FILL)),fr=Math.pow(1-Math.max(0,nn[2]),2.2),r=Math.max(0,dot(nn,RIM)+.35)*fr;
 const s=Math.pow(Math.max(0,dot(nn,HALF)),60)*70,k=amb+.85*d;
 return [c[0]*k+20*f+rimC[0]*r*.75+s,c[1]*k+34*f+rimC[1]*r*.75+s,c[2]*k+95*f+rimC[2]*r*.75+s];
}
const css=c=>'rgb('+(c[0]>255?255:c[0]|0)+','+(c[1]>255?255:c[1]|0)+','+(c[2]>255?255:c[2]|0)+')';
function sprite(c){const s=document.createElement('canvas');s.width=s.height=64;const x=s.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);
 g.addColorStop(0,`rgba(${c},1)`);g.addColorStop(.25,`rgba(${c},.55)`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.fillRect(0,0,64,64);return s}
const SPR={c:sprite('255,120,150'),w:sprite('255,255,255'),p:sprite('150,170,255')};

function globeForm(seed,detail){
 const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,t=(1+Math.sqrt(5))/2;
 let V=[[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]].map(nrm);
 let F=[[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]];
 for(let d=0;d<detail;d++){const cache={},nf=[];
  const mid=(a,b)=>{const k=a<b?a+'_'+b:b+'_'+a;if(cache[k]!==undefined)return cache[k];V.push(nrm([(V[a][0]+V[b][0])/2,(V[a][1]+V[b][1])/2,(V[a][2]+V[b][2])/2]));return cache[k]=V.length-1};
  for(const [a,b,c] of F){const ab=mid(a,b),bc=mid(b,c),ca=mid(c,a);nf.push([a,ab,ca],[b,bc,ab],[c,ca,bc],[ab,bc,ca])}F=nf}
 V=V.map(v=>{const k=1+(rnd()-.5)*.05;return [v[0]*k,v[1]*k,v[2]*k]});
 const NODES=[[.5,.55,.65],[-.75,.25,.6],[.2,-.85,.45],[-.3,-.2,-.9]].map(nrm);
 const FA=F.map(([a,b,c])=>{const m=nrm([V[a][0]+V[b][0]+V[c][0],V[a][1]+V[b][1]+V[c][1],V[a][2]+V[b][2]+V[c][2]]);
  let col=[CO,CO2,CO,[30,52,200]][rnd()*4|0],acc=0;const j=.94+rnd()*.12;
  const ang=NODES.map(q=>Math.acos(Math.max(-1,Math.min(1,dot(m,q)))));
  let co=0;if((ang[0]<.36||ang[2]<.3)&&rnd()<.8){col=CORAL;acc=co=1}else if(ang[1]<.3&&rnd()<.6){col=[110,130,240];acc=1}else if(rnd()<.02){col=PERI;acc=1}
  return {v:[a,b,c],m,col:col.map(x=>x*j),acc,co,ph:rnd()*6.28,dl:rnd()*450+(1-m[1])*180,fly:.25+rnd()*.45}});
 const ring=[],R2=[];for(let i=0;i<96;i++)ring.push(i/96*6.2832);
 const sats=[[0,'c'],[2.1,'w'],[4.2,'p'],[1.2,'w']];
 return {bg(ctx,W,H){
  const R=Math.min(W,H)*.32,cx=W/2,cy=H*.48;
  // bloom + atmosphere behind
  const GR=Math.min(R*1.9,cx,W-cx,cy,H-cy);let g=ctx.createRadialGradient(cx,cy,R*.2,cx,cy,GR);g.addColorStop(0,'rgba(47,75,255,.55)');g.addColorStop(.45,'rgba(47,75,255,.16)');g.addColorStop(1,'rgba(47,75,255,0)');
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,GR,0,7);ctx.fill();
  g=ctx.createRadialGradient(cx+R*.45,cy+R*.35,0,cx+R*.45,cy+R*.35,R*.9);g.addColorStop(0,'rgba(255,90,122,.14)');g.addColorStop(1,'rgba(255,90,122,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx+R*.45,cy+R*.35,R*.9,0,7);ctx.fill();
  // floor contact shadow + reflection glow
  const fy=cy+R*1.32;ctx.save();ctx.translate(cx,fy);ctx.scale(1,.16);g=ctx.createRadialGradient(0,0,0,0,0,R*1.25);
  g.addColorStop(0,'rgba(120,140,255,.45)');g.addColorStop(.35,'rgba(47,75,255,.22)');g.addColorStop(1,'rgba(47,75,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,R*1.25,0,7);ctx.fill();
  g=ctx.createRadialGradient(0,0,0,0,0,R*.7);g.addColorStop(0,'rgba(3,6,30,.55)');g.addColorStop(1,'rgba(3,6,30,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,R*.7,0,7);ctx.fill();ctx.restore();
  g=ctx.createRadialGradient(cx,cy,R*.9,cx,cy,R*1.22);g.addColorStop(0,'rgba(142,162,255,.32)');g.addColorStop(1,'rgba(142,162,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,R*1.22,0,7);ctx.fill();
 },
 draw(ctx,W,H,T,a,b,done){
  const R=Math.min(W,H)*.32,cx=W/2,cy=H*.48,D=4.4,f=D*R,pr=p=>{const s=f/(D-p[2]);return [cx+p[0]*s,cy-p[1]*s]};
  let g;
  // orbit ring
  const ra=T*.00012,tilt=.36,cz=Math.cos(-.4),sz=Math.sin(-.4);
  const rp=th=>{const p=rot([Math.cos(th)*1.38,0,Math.sin(th)*1.38],a*.25,tilt+b*.5);return [p[0]*cz-p[1]*sz,p[0]*sz+p[1]*cz,p[2]]};
  const RP=ring.map(th=>rp(th+ra));
  const orbit=front=>{ctx.lineWidth=1.1;for(let i=0;i<96;i++){const p=RP[i],q=RP[(i+1)%96];if((p[2]>0)!==front)continue;
    ctx.strokeStyle=`rgba(${front?'200,210,255':'142,162,255'},${front?.5:.18})`;ctx.beginPath();ctx.moveTo(...pr(p));ctx.lineTo(...pr(q));ctx.stroke()}
   for(const [o,k] of sats){const p=rp(o+ra*3.2);if((p[2]>0)!==front)continue;const [x,y]=pr(p),s=(front?1:.6)*R*.16;ctx.globalAlpha=front?1:.5;ctx.drawImage(SPR[k],x-s,y-s,s*2,s*2);ctx.globalAlpha=1}};
  orbit(false);
  // core (fills gaps behind lifted facets)
  g=ctx.createRadialGradient(cx-R*.3,cy-R*.3,R*.1,cx,cy,R);g.addColorStop(0,'#1a2a8a');g.addColorStop(1,'#060c33');ctx.fillStyle=g;ctx.globalAlpha=done?1:ease((T-500)/900);ctx.beginPath();ctx.arc(cx,cy,R*.985,0,7);ctx.fill();ctx.globalAlpha=1;
  const P=V.map(v=>rot(v,a,b)),vis=[];
  for(let i=0;i<FA.length;i++){const fa=FA[i];const m=rot(fa.m,a,b);if(m[2]<-.25)continue;
   let off=0,al=1;
   if(!done){const e=ease((T-fa.dl)/800);off+=(1-e)*fa.fly;al=e}
   if(al<=0)continue;
   const p=P[fa.v[0]],q=P[fa.v[1]],r=P[fa.v[2]],o=[m[0]*off,m[1]*off,m[2]*off];
   const A=[p[0]+o[0],p[1]+o[1],p[2]+o[2]],B=[q[0]+o[0],q[1]+o[1],q[2]+o[2]],C=[r[0]+o[0],r[1]+o[1],r[2]+o[2]];
   const u=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],w=[C[0]-A[0],C[1]-A[1],C[2]-A[2]];
   const fn=nrm([u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]]);if(fn[2]<=0)continue;
   vis.push([(A[2]+B[2]+C[2])/3,A,B,C,nrm([fn[0]*.65+m[0]*.35,fn[1]*.65+m[1]*.35,fn[2]*.65+m[2]*.35]),fa,al])}
  vis.sort((x,y)=>x[0]-y[0]);
  ctx.lineJoin='round';
  for(const [,A,B,C,nn,fa,al] of vis){let c;if(fa.co){const d=Math.max(0,dot(nn,KEY)),sp=Math.pow(Math.max(0,dot(nn,HALF)),60)*70,br=.85+.15*Math.sin(T*.0014+fa.ph);c=[255*(.78+.3*d)*br+sp,90*(.72+.4*d)*br+sp,122*(.72+.4*d)*br+sp]}else c=shade(fa.col,nn,CORAL,fa.acc?.28:.22);
   const a1=pr(A),b1=pr(B),c1=pr(C),mx=(a1[0]+b1[0]+c1[0])/3,my=(a1[1]+b1[1]+c1[1])/3,ex=p=>{const dx=p[0]-mx,dy=p[1]-my,l=Math.hypot(dx,dy)||1;return [p[0]+dx/l*.6,p[1]+dy/l*.6]};
   ctx.globalAlpha=al;ctx.fillStyle=css(c);ctx.beginPath();ctx.moveTo(...ex(a1));ctx.lineTo(...ex(b1));ctx.lineTo(...ex(c1));ctx.closePath();ctx.fill()}
  ctx.globalAlpha=1;
  // volumetric shading: soft terminator toward lower right + broad sheen upper left
  ctx.globalAlpha=done?1:ease((T-500)/900);g=ctx.createRadialGradient(cx-R*.45,cy-R*.5,R*.1,cx-R*.1,cy-R*.1,R*1.35);g.addColorStop(0,'rgba(200,210,255,.16)');g.addColorStop(.45,'rgba(8,16,54,0)');g.addColorStop(1,'rgba(4,8,38,.5)');
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,R*1.01,0,7);ctx.fill();ctx.globalAlpha=1;
  // limb light: thin rim highlight on the lit edge
  g=ctx.createLinearGradient(cx-R,cy-R,cx+R,cy+R);g.addColorStop(0,'rgba(220,228,255,.55)');g.addColorStop(.5,'rgba(142,162,255,0)');g.addColorStop(1,'rgba(255,90,122,.45)');
  ctx.strokeStyle=g;ctx.lineWidth=1.4;ctx.beginPath();ctx.arc(cx,cy,R*1.005,0,7);ctx.stroke();
  orbit(true);
 }};
}

const CUBE=(()=>{const N=[26,42,138],M=[17,28,102],X=[14,22,80];const f=(ax,sg,c1,c2)=>{
 const o=[0,1,2].filter(i=>i!==ax),v=(p,q)=>{const r=[0,0,0];r[ax]=sg;r[o[0]]=p;r[o[1]]=q;return r};
 const A=v(1,1),Z=v(-1,-1),U=v(1,-1),L=v(-1,1);return [ax,sg,[[A,U,Z],c1],[[A,Z,L],c2]]};
 // +y: coral/peri; +z: cobalt pair; +x: deep pair (matches the logo); back faces navy
 return [f(1,1,CORAL,PERI),f(2,1,CO,CO2),f(0,1,N,M),f(0,-1,X,X),f(1,-1,X,X),f(2,-1,X,X)]})();
function hexForm(seed,variant){
 const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,cells=[],sp=1.1*Math.sqrt(3);
 for(let q=-2;q<=2;q++)for(let r=-2;r<=2;r++){const ring=Math.max(Math.abs(q),Math.abs(r),Math.abs(q+r));if(ring>2||(ring===2&&rnd()<.4))continue;
  const x=sp*(q+r/2),z=sp*.866*r;const roll=rnd();
  cells.push({x,z,ring,h:ring?(ring===1?.5+rnd()*.9:.18+rnd()*.45):1.25,top:ring===0?'logo':roll<.07?[190,52,92]:roll<.22?[110,132,240]:[CO,CO2,[30,52,200],[26,42,160]][rnd()*4|0],ph:rnd()*6.28,dl:ring*260+rnd()*240})}
 const HV=[];for(let k=0;k<6;k++){const t=(k*60+30)*Math.PI/180;HV.push([Math.cos(t),Math.sin(t)])}
 const CI=cells.findIndex(c=>!c.ring),links=[];if(variant==='ai')cells.forEach((c,i)=>cells.forEach((d,j)=>{if(j>i&&Math.hypot(c.x-d.x,c.z-d.z)<sp*1.05&&rnd()<.4)links.push([i,j,rnd()*6.28])}));
 return {bg(ctx,W,H){
  const S=Math.min(W*.8,H)/9.8,cx=W/2,cy=H*.6;
  const GR=Math.min(S*5.2,cx,W-cx,cy-S,H-cy+S);let g=ctx.createRadialGradient(cx,cy-S,S*.4,cx,cy-S,GR);g.addColorStop(0,'rgba(47,75,255,.5)');g.addColorStop(1,'rgba(47,75,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy-S,GR,0,7);ctx.fill();
  const fc=[cx,cy];ctx.save();ctx.translate(fc[0],fc[1]);ctx.scale(1,Math.sin(.62)*1.05);
  g=ctx.createRadialGradient(0,0,0,0,0,S*5.4);g.addColorStop(0,'rgba(120,140,255,.42)');g.addColorStop(.5,'rgba(47,75,255,.14)');g.addColorStop(1,'rgba(47,75,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,S*5.4,0,7);ctx.fill();
  g=ctx.createRadialGradient(0,0,0,0,0,S*4);g.addColorStop(0,'rgba(3,6,30,.6)');g.addColorStop(1,'rgba(3,6,30,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,S*4,0,7);ctx.fill();ctx.restore();
 },
 draw(ctx,W,H,T,a,b,done){
  const S=Math.min(W*.8,H)/9.8,cx=W/2,cy=H*.6,D=14,pr=p=>{const s=S*D/(D-p[2]);return [cx+p[0]*s,cy-p[1]*s]};
  const bb=.62+b*.6;let g;
  const items=cells.map((c,i)=>{let h=c.h*(1+.1*Math.sin(T*.0009+c.ph)),al=1;if(!done){const e=ease((T-c.dl)/900);h*=e;al=Math.min(1,e*1.6)}
   return {c,i,h:Math.max(.02,h),al,z:rot([c.x,0,c.z],a,bb)[2]}}).sort((p,q)=>p.z-q.z);
  const tops=[];ctx.lineJoin='round';
  for(const it of items){const {c,h,al}=it;if(al<=0)continue;ctx.globalAlpha=al;
   const bot=HV.map(([u,v])=>rot([c.x+u,0,c.z+v],a,bb)),top=HV.map(([u,v])=>rot([c.x+u,h,c.z+v],a,bb));
   const tc=c.top==='logo'?CO:c.top,cv0=rot([c.x,0,c.z],a,bb),lm=Math.max(.7,Math.min(1.25,1.02-.07*cv0[0]+.05*cv0[2]));
   for(let k=0;k<6;k++){const k2=(k+1)%6,mid=(k+.5)*60+30,t=mid*Math.PI/180,n=rot([Math.cos(t),0,Math.sin(t)],a,bb);if(n[2]<=0)continue;
    const col=shade(c.top==="logo"?DEEP:tc[0]>200?[150,40,80]:[24,40,150],n,PERI,.3).map(x=>x*lm);
    const pt=pr(top[k]),pb=pr(bot[k]),sg=ctx.createLinearGradient(pt[0],pt[1],pb[0],pb[1]);sg.addColorStop(0,css(col));sg.addColorStop(1,css(col.map(x=>x*.42)));
    ctx.fillStyle=sg;ctx.strokeStyle=sg;ctx.lineWidth=.8;
    ctx.beginPath();ctx.moveTo(...pr(bot[k]));ctx.lineTo(...pr(bot[k2]));ctx.lineTo(...pr(top[k2]));ctx.lineTo(...pr(top[k]));ctx.closePath();ctx.fill();ctx.stroke()}
   const up=rot([0,1,0],a,bb),ctr=rot([c.x,h,c.z],a,bb);
   {const col=shade(c.top==='logo'?[90,110,255]:tc,up,CORAL,.26).map(x=>x*lm);ctx.fillStyle=css(col);ctx.beginPath();top.forEach((p,k)=>ctx[k?'lineTo':'moveTo'](...pr(p)));ctx.closePath();ctx.fill();
    ctx.strokeStyle='rgba(225,232,255,.5)';ctx.lineWidth=1;ctx.stroke()}
   tops[it.i]=pr(ctr);
  }
  ctx.globalAlpha=1;
  if(links.length&&done){ctx.lineWidth=.9;for(const [i,j,ph] of links){const p=tops[i],q=tops[j];if(!p||!q)continue;
    const lift=S*.5;ctx.strokeStyle='rgba(180,195,255,.45)';ctx.beginPath();ctx.moveTo(p[0],p[1]-lift);ctx.lineTo(q[0],q[1]-lift);ctx.stroke();
    const k=(T*.0004+ph)%1,x=p[0]+(q[0]-p[0])*k,y=p[1]+(q[1]-p[1])*k-lift,s=S*.24;ctx.drawImage(SPR.c,x-s,y-s,s*2,s*2)}
   const used=new Set(links.flatMap(l=>[l[0],l[1]]));for(const i of used){const p=tops[i];if(!p)continue;const s=S*.22;ctx.drawImage(SPR.w,p[0]-s,p[1]-S*.5-s,s*2,s*2)}}
  // floating logo cube: a real cube that drifts through the exact isometric pose of the TessaForce mark
  const cc=cells[CI],ch=items.find(it=>it.c===cc);if(ch&&ch.al>0){
   const hy=ch.h+1.9+.14*Math.sin(T*.0012),cp=pr(rot([cc.x,hy,cc.z],a,bb)),pb=tops[CI],sz=S*.82*Math.min(1,ch.al);
   if(pb){const bw=S*.55,bg=ctx.createLinearGradient(0,pb[1],0,cp[1]);bg.addColorStop(0,'rgba(142,162,255,.35)');bg.addColorStop(1,'rgba(142,162,255,0)');
    ctx.fillStyle=bg;ctx.beginPath();ctx.moveTo(pb[0]-bw,pb[1]);ctx.lineTo(pb[0]+bw,pb[1]);ctx.lineTo(cp[0]+bw*.35,cp[1]);ctx.lineTo(cp[0]-bw*.35,cp[1]);ctx.closePath();ctx.fill()}
   let s2=S*1.5;ctx.drawImage(SPR.p,cp[0]-s2,cp[1]-s2,s2*2,s2*2);
   const ca=-Math.PI/4+.32*Math.sin(T*.00045),cb=.6155+.1*Math.sin(T*.00031+1),tris=[];
   for(const [ax,sg,t1,t2] of CUBE){const nv=[0,0,0];nv[ax]=sg;const n=rot(nv,ca,cb);if(n[2]<=0)continue;const l=.78+.3*Math.max(0,dot(n,KEY));
    for(const [vs,col] of [t1,t2]){const P=vs.map(v=>rot(v,ca,cb));tris.push([P,col.map(x=>x*l)])}}
   ctx.lineJoin='round';ctx.lineWidth=1.2;ctx.strokeStyle='rgba(255,255,255,.9)';
   for(const [P,col] of tris){ctx.fillStyle=css(col);ctx.beginPath();P.forEach((v,k)=>ctx[k?'lineTo':'moveTo'](cp[0]+v[0]*sz,cp[1]-v[1]*sz));ctx.closePath();ctx.fill();ctx.stroke()}
  }
  ctx.globalAlpha=1;
 }};
}

function scene(cv){
 const ctx=cv.getContext('2d');if(!ctx)return;
 const seed=+(cv.dataset.seed||7),form=cv.dataset.form||'globe';
 const F=form==='hex'?hexForm(seed,cv.dataset.variant||''):globeForm(seed,+(cv.dataset.detail||3));
 const stage=cv.closest('.stage'),host=cv.closest('section')||cv;
 let W=0,H=0,T=RM?1e5:0,last=0,raf=0,vis=false,mx=0,my=0,tx=0,ty=0,ry=form==='hex'?(seed%7)*.6:-.9+(seed-7)*.3;
 const BG=document.createElement('canvas'),bx=BG.getContext('2d');
 const size=()=>{const d=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;BG.width=cv.width=Math.round(W*d);BG.height=cv.height=Math.round(H*d);ctx.setTransform(d,0,0,d,0,0);
  if(W&&H){bx.setTransform(d,0,0,d,0,0);F.bg(bx,W,H)}};
 const frame=()=>{if(!W||!H)return;ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,cv.width,cv.height);ctx.drawImage(BG,0,0);ctx.setTransform(cv.width/W,0,0,cv.height/H,0,0);const done=T>1700;
  F.draw(ctx,W,H,T,ry+T*(form==='hex'?.00012:.00016)+tx*.5,(form==='hex'?0:-.3)+ty*.3,done);
  if(stage){stage.style.setProperty('--px',tx.toFixed(3));stage.style.setProperty('--py',ty.toFixed(3))}};
 const loop=now=>{raf=0;if(window.__paused||!vis||RM){last=0;return}
  T+=last?Math.min(50,now-last):16;last=now;tx+=(mx-tx)*.06;ty+=(my-ty)*.06;frame();raf=requestAnimationFrame(loop)};
 const go=()=>{if(!raf&&vis&&!RM&&!window.__paused)raf=requestAnimationFrame(loop)};
 cv.__resume=go;
 size();frame();
 new ResizeObserver(()=>{size();frame()}).observe(cv);
 new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)go()}).observe(cv);
 if(!RM)host.addEventListener('pointermove',ev=>{const r=host.getBoundingClientRect();mx=(ev.clientX-r.left)/r.width-.5;my=(ev.clientY-r.top)/r.height-.5});
}
document.querySelectorAll('canvas.globe').forEach(scene);
document.querySelectorAll('.motion').forEach(btn=>{
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){btn.hidden=true;return}
 btn.addEventListener('click',()=>{window.__paused=!window.__paused;document.documentElement.classList.toggle('paused',window.__paused);
  document.querySelectorAll('.motion').forEach(b=>{b.setAttribute('aria-pressed',window.__paused);b.textContent=window.__paused?'Play animation':'Pause animation'});
  if(!window.__paused)document.querySelectorAll('canvas.globe').forEach(c=>c.__resume&&c.__resume())});
});

/* depth tilt on cards (fine pointers only) */
if(matchMedia('(hover:hover) and (pointer:fine)').matches&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
 document.querySelectorAll('[data-tilt-group]>*').forEach(el=>{
  el.addEventListener('pointermove',ev=>{const r=el.getBoundingClientRect();const x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;el.style.transform=`perspective(900px) rotateY(${x*7}deg) rotateX(${-y*7}deg) translateY(-4px)`;el.style.setProperty('--hx',(x+.5)*100+'%');el.style.setProperty('--hy',(y+.5)*100+'%')});
  el.addEventListener('pointerleave',()=>{el.style.transform=''});
 });
}


/* mobile nav */
const nav=document.querySelector('.nav'),burger=document.querySelector('.burger');
burger&&burger.addEventListener('click',()=>{const o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o);burger.textContent=o?'✕':'☰'});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav&&nav.classList.contains('open')){nav.classList.remove('open');burger.setAttribute('aria-expanded','false');burger.textContent='☰';burger.focus()}});

/* mega menu (there can be more than one: About and Services) */
document.querySelectorAll('.has-mega').forEach(mm=>{
 const b=mm.querySelector('button');
 const set=o=>{mm.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
 b.addEventListener('click',e=>{e.stopPropagation();set(!mm.classList.contains('open'))});
 const fine=matchMedia('(hover:hover) and (min-width:1081px)');
 let t;mm.addEventListener('mouseenter',()=>{if(fine.matches){clearTimeout(t);set(true)}});
 mm.addEventListener('mouseleave',()=>{if(fine.matches)t=setTimeout(()=>set(false),180)});
 document.addEventListener('click',e=>{if(!mm.contains(e.target))set(false)});
 mm.addEventListener('focusout',e=>{if(!mm.contains(e.relatedTarget))set(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&mm.classList.contains('open')){set(false);b.focus()}});
});

/* forms: validate, then POST to the PHP mail handler at /mail-handler.php */
document.querySelectorAll('form[data-form]').forEach(f=>{
 const err=f.querySelector('.err'),done=f.parentElement.querySelector('.done');
 const btn=f.querySelector('button[type=submit]');
 f.addEventListener('submit',e=>{
  e.preventDefault();
  const miss=[...f.querySelectorAll('[required]')].filter(i=>!i.value.trim());
  if(miss.length){err.textContent='Please fill in: '+miss.map(i=>(i.labels[0]&&i.labels[0].textContent.trim().replace(/\s*\*$/,''))||i.name).join(', ');miss.forEach(i=>{i.style.borderColor='#d6284f';i.setAttribute('aria-invalid','true');i.setAttribute('aria-describedby',err.id)});miss[0].focus();return}
  const em=f.querySelector('input[type=email]');
  if(em&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em.value.trim())){err.textContent='Enter an email address like name@company.com.';em.setAttribute('aria-invalid','true');em.setAttribute('aria-describedby',err.id);em.focus();return}
  err.textContent='';
  if(btn){btn.disabled=true;btn.dataset.label=btn.dataset.label||btn.textContent;btn.textContent='Sending…'}
  fetch('/mail-handler.php',{method:'POST',body:new FormData(f)})
   .then(r=>r.json().catch(()=>({success:false})).then(j=>({ok:r.ok,j})))
   .then(({ok,j})=>{
    if(ok&&j.success){
     const n=f.querySelector('[name=name]');
     const fn=n?n.value.trim().split(' ')[0]:'';
     if(done){done.querySelector('.who').textContent=fn?' '+fn:'';f.style.display='none';done.classList.add('on');done.focus()}
    } else {
     err.textContent=(j&&j.error)||'Something went wrong sending this. Please email us at enquiry@tessaforce.com instead.';
     if(btn){btn.disabled=false;btn.textContent=btn.dataset.label}
    }
   })
   .catch(()=>{
    err.textContent='Something went wrong sending this. Please email us at enquiry@tessaforce.com instead.';
    if(btn){btn.disabled=false;btn.textContent=btn.dataset.label}
   });
 });
 f.addEventListener('input',e=>{if(e.target.style){e.target.style.borderColor='';e.target.removeAttribute('aria-invalid')}});
});

/* portfolio: filter pills show/hide cards by tag */
const pfGrid=document.getElementById('pf-grid');
if(pfGrid){
 const pills=[...document.querySelectorAll('.pf-pill')],cards=[...pfGrid.querySelectorAll('.pf-card')],empty=document.getElementById('pf-empty');
 pills.forEach(p=>p.addEventListener('click',()=>{
  pills.forEach(x=>x.classList.toggle('is-active',x===p));
  const f=p.dataset.filter;let shown=0;
  cards.forEach(c=>{const on=f==='all'||c.dataset.tags.split(',').includes(f);c.classList.toggle('is-hidden',!on);if(on)shown++});
  if(empty)empty.hidden=shown>0;
 }));
}

const y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
}
