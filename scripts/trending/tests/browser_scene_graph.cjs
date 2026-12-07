// Actual browser contract check for an authored project; never speech/listening approval.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'/home/huybq1/.npm/_npx/e41f203b7505f1fb/node_modules/playwright');
const fs=require('fs'),path=require('path'),crypto=require('crypto');
(async()=>{
 const dir=path.resolve(process.argv[2]),out=path.join(dir,'review','scene-graph-browser');fs.mkdirSync(out,{recursive:true});
 const edit=JSON.parse(fs.readFileSync(path.join(dir,'edit-plan.json'))),portrait=JSON.parse(fs.readFileSync(path.join(dir,'summary.json'))).video_format==='tiktok';
 const browser=await chromium.launch({executablePath:process.env.PUPPETEER_EXECUTABLE_PATH||'/opt/google/chrome/chrome',args:['--no-sandbox','--allow-file-access-from-files','--disable-partial-raster','--disable-lcd-text']});
 try{
 const page=await browser.newPage({viewport:portrait?{width:1080,height:1920}:{width:1920,height:1080}});await page.goto('file://'+path.join(dir,'index.html'));await page.evaluate(()=>document.fonts.ready);
 const pivots=[];
 for(let i=0;i<edit.shots.length;i++)for(const m of edit.shots[i].motion||[])if(m.pivot){
  const shot=edit.shots[i],positions=[];
  for(const f of [0,.25,.5,.75,.999]){
   const t=(shot.startMs+(shot.endMs-shot.startMs)*(m.start+(m.end-m.start)*f))/1000;
   await page.evaluate(t=>{window.__timelines.trending.seek(t)},t);
   positions.push(await page.evaluate(({selector,pivot})=>{let el=document.querySelector(selector);let world=el.closest('.stage-world');let matrix=world.getScreenCTM().inverse().multiply(el.getScreenCTM());let p=new DOMPoint(...pivot).matrixTransform(matrix);return{x:p.x,y:p.y}}, {selector:`#s${i} ${m.target}`,pivot:m.pivot}));
  }
  const error=Math.max(...positions.map(p=>Math.hypot(p.x-positions[0].x,p.y-positions[0].y)));if(error>.15)throw Error('Rotating tool left its wrist pivot: '+error);pivots.push({shot:shot.id,target:m.target,max_pivot_error_px:error});
 }
 const contacts=[];
 for(let i=0;i<edit.shots.length;i++)for(const c of edit.shots[i].scene_graph?.contacts||[]){
  let s=edit.shots[i],ms=Math.min(s.startMs+(s.endMs-s.startMs)*c.at,s.endMs-40);
  await page.evaluate(t=>{window.__timelines.trending.seek(t)},ms/1000);
  const result=await page.evaluate(({i,c})=>{let obj=document.querySelector(`#s${i} ${c.target}`),support=document.querySelector(`#s${i} ${c.support}`);if(!obj||!support)throw Error('Missing physical contact geometry');let a=obj.getBoundingClientRect(),b=support.getBoundingClientRect();return {gap_px:Math.abs(a.bottom-b.top),horizontal_overlap_px:Math.min(a.right,b.right)-Math.max(a.left,b.left)}},{i,c});
  if(result.gap_px>2||result.horizontal_overlap_px<=0)throw Error('Object floats off support '+s.id+' '+c.target+': '+JSON.stringify(result));
  contacts.push({shot:s.id,target:c.target,support:c.support,seconds:ms/1000,...result});
 }
 let negative_control_float_detected=null;
 if(contacts.length){
  let c=contacts[0],i=edit.shots.findIndex(s=>s.id===c.shot);
  await page.evaluate(t=>{window.__timelines.trending.seek(t)},c.seconds);
  negative_control_float_detected=await page.evaluate(({i,c})=>{let o=document.querySelector(`#s${i} ${c.target}`),s=document.querySelector(`#s${i} ${c.support}`),old=o.getAttribute('transform');try{o.setAttribute('transform',(old||'')+' translate(0 -20)');return Math.abs(o.getBoundingClientRect().bottom-s.getBoundingClientRect().top)>2}finally{if(old===null)o.removeAttribute('transform');else o.setAttribute('transform',old)}},{i,c});
  if(!negative_control_float_detected)throw Error('Contact checker missed the deliberately floating negative control');
 }
 const samples=[];
 for(let i=0;i<edit.shots.length;i++){
  const s=edit.shots[i],t=(s.startMs+(s.endMs-s.startMs)*.70)/1000;
  await page.evaluate(t=>{window.__timelines.trending.seek(t)},t);let first=await page.screenshot();let before=await page.locator('#root').evaluate(el=>el.outerHTML);
  await page.evaluate(()=>{window.__timelines.trending.seek(0)});await page.evaluate(t=>{window.__timelines.trending.seek(t)},t);let reverse=await page.screenshot();let after=await page.locator('#root').evaluate(el=>el.outerHTML);
  if(before!==after)throw Error('Reverse seek changed actual drawing/style DOM '+s.id);
  if(!first.equals(reverse)){fs.writeFileSync(path.join(out,'seek-first.png'),first);fs.writeFileSync(path.join(out,'seek-reverse.png'),reverse);throw Error('Non-deterministic reverse seek '+s.id);}
  let file=`scene-${String(i).padStart(2,'0')}.png`;fs.writeFileSync(path.join(out,file),first);samples.push({shot:s.id,seconds:t,file,sha256:crypto.createHash('sha256').update(first).digest('hex')});
 }
 fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({status:'browser-mechanics-only',html_sha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(dir,'index.html'))).digest('hex'),direction_sha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(dir,'direction-check.json'))).digest('hex'),pivots,contacts,negative_control_float_detected,reverse_seek_pixel_identity:true,reverse_seek_dom_identity:true,samples},null,2)+'\n');console.log(JSON.stringify({pivots,contacts,negative_control_float_detected,samples:samples.length,reverse_seek_pixel_identity:true}));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
