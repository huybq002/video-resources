#!/usr/bin/env node
/* Browser verification and SILENT native video for explicit performance fixtures.
   PLAYWRIGHT_MODULE may point at a local installed package; no implicit installation. */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),cp=require('child_process');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const root=path.resolve(process.argv[2]||'outputs/character-performance-review');
const nums=s=>(s.match(/-?\d+(?:\.\d+)?/g)||[]).map(Number);
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.PUPPETEER_EXECUTABLE_PATH||'/opt/google/chrome/chrome',headless:true,args:['--no-sandbox','--allow-file-access-from-files']});
 const report={status:'actual-browser-checks-not-artistic-approval',silent_fixture:true,editions:[]};
 try {for(const format of ['youtube','tiktok']){
  const dir=path.join(root,format),plan=JSON.parse(fs.readFileSync(path.join(dir,'edit-plan.json')));
  if(!fs.existsSync(path.join(dir,'SILENT-TEST-FIXTURE.txt')))throw Error('This exporter accepts explicitly silent fixtures only');
  const viewport=format==='youtube'?{width:1920,height:1080}:{width:1080,height:1920};
  const page=await browser.newPage({viewport});const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  await page.goto('file://'+dir+'/index.html');await page.waitForTimeout(200);
  const seek=async t=>{await page.evaluate(t=>{window.__timelines.trending.seek(t);},t);};
  const read=async index=>await page.evaluate(index=>{const el=document.querySelector('#s'+index+'-p0');
   const get=cls=>{const e=el.querySelector('.rig-'+cls);return {d:e.getAttribute('d'),transform:e.getAttribute('transform')}};
   return {left:get('arm-left'),right:get('arm-right'),handLeft:get('hand-left'),handRight:get('hand-right'),legLeft:get('leg-left'),legRight:get('leg-right')};},index);
  let maxBoneError=0,maxContactError=0,maxFootError=0;let samples=0;
  // Nonchronological times exercise lazy tween initialization and reverse seeking.
  for(const [i,shot] of plan.shots.entries()){
   for(const f of [.65,.1,.87,.3,.55,.25,.75,.48]){
    await seek((shot.startMs+(shot.endMs-shot.startMs)*f)/1000);const actual=await read(i);samples++;
    for(const hand of ['left','right']){
     const p=nums(actual[hand].d);
     for(const [a,b,length] of [[0,2,96],[2,4,90]])maxBoneError=Math.max(maxBoneError,Math.abs(Math.hypot(p[a]-p[b],p[a+1]-p[b+1])-length));
     const leg=nums(actual[hand==='left'?'legLeft':'legRight'].d);
     for(const [a,b] of [[0,2],[2,4]])maxBoneError=Math.max(maxBoneError,Math.abs(Math.hypot(leg[a]-leg[b],leg[a+1]-leg[b+1])-130));
     const feet=shot.performance.feet||(shot.performance.stance==='standing'?{left:[-32,-12],right:[32,-12]}:{left:[100,-12],right:[155,-12]});
     maxFootError=Math.max(maxFootError,Math.hypot(leg[4]-feet[hand][0],leg[5]-feet[hand][1]));
    }
    for(const c of shot.performance.contacts||[]){if(f>=c.start&&f<=c.end){const p=nums(actual[c.hand==='left'?'handLeft':'handRight'].transform);maxContactError=Math.max(maxContactError,Math.hypot(p[0]-c.target[0],p[1]-c.target[1]));}}
   }
  }
  if(maxBoneError>.15||maxContactError>.02||maxFootError>.02||errors.length)throw Error(JSON.stringify({maxBoneError,maxContactError,maxFootError,errors}));
  await seek(9.3);const first=await page.screenshot();await seek(1);await seek(21.3);await seek(9.3);const second=await page.screenshot();
  const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
  if(hash(first)!==hash(second))throw Error('Seek history changes actual picture');
  const frames=path.join(dir,'encoded-frames');fs.mkdirSync(frames,{recursive:true});
  for(let frame=0;frame<288;frame++){
   await seek(frame/12);await page.screenshot({path:path.join(frames,String(frame).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});
  }
  const output=path.join(dir,'silent-acting.mp4');
  cp.execFileSync('ffmpeg',['-v','error','-y','-framerate','12','-i',path.join(frames,'%04d.jpg'),'-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-threads','2',output]);
  cp.execFileSync('ffmpeg',['-v','error','-i',output,'-f','null','-']);
  report.editions.push({format,viewport,samples,maxBoneError,maxContactError,maxFootError,reverseSeekPixelIdentity:true,videoSha256:hash(fs.readFileSync(output)),frames:288,fps:12,duration:24,errors});
  console.log(format,'browser constraints and native silent export passed');await page.close();
 }} finally{await browser.close();}
 fs.writeFileSync(path.join(root,'browser-verification.json'),JSON.stringify(report,null,2)+'\n');
})().catch(e=>{console.error(e);process.exit(1)});
