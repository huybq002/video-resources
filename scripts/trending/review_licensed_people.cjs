// Check actual rendered SVG foot anchors, uniform scale and deliberate floating control.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'/home/huybq1/.npm/_npx/e41f203b7505f1fb/node_modules/playwright');
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
(async()=>{
 const dir=path.resolve(process.argv[2]),receipt=JSON.parse(fs.readFileSync(path.join(dir,'licensed-people.json'))),edit=JSON.parse(fs.readFileSync(path.join(dir,'edit-plan.json'))),portrait=JSON.parse(fs.readFileSync(path.join(dir,'summary.json'))).video_format==='tiktok';
 const out=path.join(dir,'review/licensed-people');fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({executablePath:'/opt/google/chrome/chrome',args:['--no-sandbox','--allow-file-access-from-files','--disable-partial-raster','--disable-lcd-text']});
 try{
 const page=await browser.newPage({viewport:portrait?{width:1080,height:1920}:{width:1920,height:1080}});console.log('browser-ready');await page.goto('file://'+path.join(dir,'index.html'));console.log('page-loaded');await page.evaluate(()=>document.fonts.ready);console.log('fonts-ready');
 const samples=[];let negative=false;
 for(const scene of receipt.scenes){
  console.log('scene',scene.shot);const i=edit.shots.findIndex(s=>s.id===scene.shot),shot=edit.shots[i];if(i<0)throw Error('Unknown character scene');
  await page.evaluate(t=>{window.__timelines.trending.seek(t)},(shot.startMs+shot.endMs)/2000);
  for(const person of scene.people){
   const selector=`#s${i} .${person.instance}`;
   const measure=()=>page.evaluate(({selector,expected})=>{const el=document.querySelector(selector),world=el.closest('.stage-world'),b=el.getBBox(),m=world.getScreenCTM().inverse().multiply(el.getScreenCTM());const p=new DOMPoint(b.x+b.width/2,b.y+b.height).matrixTransform(m);return{floor_error:Math.abs(p.y-expected[1]),x_error:Math.abs(p.x-expected[0]),scale_x:Math.hypot(m.a,m.b),scale_y:Math.hypot(m.c,m.d)}} ,{selector,expected:person.floor_anchor});
   console.log('measuring',selector);const value=await measure();console.log('measured',JSON.stringify(value));if(value.floor_error>.2||value.x_error>.2||Math.abs(value.scale_x-value.scale_y)>1e-6)throw Error('Illustration floats or is stretched '+JSON.stringify(value));
   if(!negative){
    const old=await page.locator(selector).getAttribute('transform');await page.locator(selector).evaluate((e,old)=>e.setAttribute('transform','translate(0 -20) '+old),old);
    negative=(await measure()).floor_error>19;await page.locator(selector).evaluate((e,old)=>e.setAttribute('transform',old),old);if(!negative)throw Error('Floor checker missed floating negative control');
   }
   samples.push({shot:scene.shot,asset:person.asset,...value});
  }
  const file=scene.shot+'.png';await page.screenshot({path:path.join(out,file)});
 }
 const result={status:'static-placement-only-not-artistic-approval',samples,negative_control_float_detected:negative,html_sha256:sha(path.join(dir,'index.html')),direction_sha256:sha(path.join(dir,'direction-check.json')),receipt_sha256:sha(path.join(dir,'licensed-people.json'))};
 fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify({people:samples.length,max_floor_error:Math.max(...samples.map(x=>x.floor_error)),negative_control:negative}));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
