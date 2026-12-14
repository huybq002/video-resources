#!/usr/bin/env node
/* Actual browser audit of independently scoped actors. Does not export production video. */
const fs=require('fs'),path=require('path'),crypto=require('crypto');
function browserModule(){
 if(process.env.PLAYWRIGHT_MODULE)return require(process.env.PLAYWRIGHT_MODULE);
 for(const candidate of [path.resolve(__dirname,'../../motion/node_modules/playwright-core'),'/opt/hezb-motion/node_modules/playwright-core','playwright-core','playwright']){
  try{return require(candidate);}catch(e){if(e.code!=='MODULE_NOT_FOUND')throw e;}
 }
 throw Error('Install the existing motion/package-lock.json dependencies, or set PLAYWRIGHT_MODULE to a verified Playwright installation. No implicit package download.');
}
const {chromium}=browserModule();
const nums=s=>(s.match(/-?\d+(?:\.\d+)?/g)||[]).map(Number);
(async()=>{const root=path.resolve(process.argv[2]);const plan=JSON.parse(fs.readFileSync(path.join(root,'edit-plan.json')));const summary=JSON.parse(fs.readFileSync(path.join(root,'summary.json')));const portrait=summary.video_format==='tiktok';const out=path.join(root,'review/browser');fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({executablePath:process.env.PUPPETEER_EXECUTABLE_PATH||'/opt/google/chrome/chrome',headless:true,args:['--no-sandbox','--allow-file-access-from-files']});
try {const page=await browser.newPage({viewport:portrait?{width:1080,height:1920}:{width:1920,height:1080}});const errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.goto('file://'+root+'/index.html');
const seek=async t=>{await page.evaluate(t=>{window.__timelines.trending.seek(t);},t);};const expected=JSON.parse(fs.readFileSync(path.join(out,'expected.json')));let maxBoneError=0,maxContactError=0,maxHandError=0,maxSoleError=0,maxBackwardKneeError=0,samples=0;const images=[];
for(const [i,s] of plan.shots.entries()){
 for(const f of [.55,.22,.82,.4,.9]){await seek((s.startMs+(s.endMs-s.startMs)*f)/1000);
  for(const a of s.ensemble||[]){const actual=await page.evaluate(({i,id})=>{const scope=document.querySelector('#s'+i+'-p0 .actor-'+id);if(!scope)throw Error('Missing actor scope '+id);const read=n=>scope.querySelector('.rig-'+n);return Object.fromEntries(['left','right'].map(h=>[h,{arm:read('arm-'+h).getAttribute('d'),leg:read('leg-'+h).getAttribute('d'),hand:read('hand-'+h).getAttribute('transform'),sole:(()=>{let shoe=read('shoe-'+h);if(!shoe)throw Error('Missing shoe-floor geometry');let b=shoe.getBBox(),m=scope.getScreenCTM().inverse().multiply(shoe.getScreenCTM());return Math.max(...[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]].map(p=>new DOMPoint(...p).matrixTransform(m).y))})()}]));},{i,id:a.id});
   for(const h of ['left','right']){const p=nums(actual[h].arm),l=nums(actual[h].leg);const wanted=expected[`${i}:${a.id}:${f}`][h];const hand=nums(actual[h].hand);maxSoleError=Math.max(maxSoleError,Math.abs(actual[h].sole));maxBackwardKneeError=Math.max(maxBackwardKneeError,(l[0]+l[4])/2-l[2]);maxHandError=Math.max(maxHandError,Math.hypot(hand[0]-wanted[0],hand[1]-wanted[1]));for(const [x,y,n] of [[0,2,96],[2,4,90]])maxBoneError=Math.max(maxBoneError,Math.abs(Math.hypot(p[x]-p[y],p[x+1]-p[y+1])-n));for(const [x,y] of [[0,2],[2,4]])maxBoneError=Math.max(maxBoneError,Math.abs(Math.hypot(l[x]-l[y],l[x+1]-l[y+1])-130));for(const c of a.performance.contacts||[]){if(c.hand===h&&f>=c.start&&f<=c.end){const v=nums(actual[h].hand);maxContactError=Math.max(maxContactError,Math.hypot(v[0]-c.target[0],v[1]-c.target[1]));}}}samples++;
  }
 }
 for(const f of [.15,.7]){const time=(s.startMs+(s.endMs-s.startMs)*f)/1000;await seek(time);const file=`${String(i).padStart(3,'0')}-${f}.jpg`;await page.screenshot({path:path.join(out,file),type:'jpeg',quality:86});images.push({id:s.id,time,file});}
}
const t=Math.min(27,plan.shots.at(-1).endMs/2000);await seek(t);const a=await page.screenshot();await seek(1);await seek(t+7);await seek(t);const b=await page.screenshot();const hash=x=>crypto.createHash('sha256').update(x).digest('hex');const identical=hash(a)===hash(b);
const firstActor=plan.shots.findIndex(s=>(s.ensemble||[]).length);const floorNegativeControl=await page.evaluate(i=>{let scope=document.querySelector('#s'+i+'-p0 .rig').parentNode,shoe=scope.querySelector('.rig-shoe-left'),old=shoe.getAttribute('transform');try{shoe.setAttribute('transform','translate(0 -20)');let b=shoe.getBBox(),m=scope.getScreenCTM().inverse().multiply(shoe.getScreenCTM());return Math.abs(new DOMPoint(b.x,b.y+b.height).matrixTransform(m).y)>19}finally{if(old===null)shoe.removeAttribute('transform');else shoe.setAttribute('transform',old)}},firstActor);if(!floorNegativeControl)throw Error('Floor checker missed a deliberately raised shoe');
const report={floorNegativeControl,status:'browser-geometry-check-not-visual-approval',samples,maxBoneError,maxContactError,maxHandError,maxSoleError,maxBackwardKneeError,reverseSeekPixelIdentity:identical,errors,images};fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(report,null,2));if(maxSoleError>.02||maxBackwardKneeError>.15||maxBoneError>.15||maxHandError>.15||maxContactError>.02||!identical||errors.length)throw Error(JSON.stringify(report));console.log(root,JSON.stringify({samples,maxBoneError,maxContactError,maxHandError,maxSoleError,maxBackwardKneeError,identical,errors}));
}finally{await browser.close();}})().catch(e=>{console.error(e);process.exit(1)});
