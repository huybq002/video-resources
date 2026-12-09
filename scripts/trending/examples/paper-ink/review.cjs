// Actual browser checks and optional frame export of the silent native fixture.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'/home/huybq1/.npm/_npx/e41f203b7505f1fb/node_modules/playwright');
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
(async()=>{
 const root=path.resolve(process.argv[2]),render=process.argv.includes('--render');
 const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||'/opt/google/chrome/chrome',args:['--no-sandbox','--allow-file-access-from-files']});
 console.log('browser ready');
 try{
 const selected=process.argv.find(a=>a.startsWith('--format='))?.split('=')[1];
 if(selected&&!['youtube','tiktok'].includes(selected))throw Error('Unknown native format');
 for(const fmt of selected?[selected]:['youtube','tiktok']){
  const dir=path.join(root,fmt),proof=JSON.parse(fs.readFileSync(path.join(dir,'proof.json')));
  const out=path.join(dir,'review');fs.mkdirSync(out,{recursive:true});
  const page=await browser.newPage({viewport:{width:proof.width,height:proof.height}});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.goto('file://'+path.join(dir,'index.html'));console.log(fmt,'page loaded');await page.evaluate(()=>document.fonts.ready);console.log(fmt,'fonts ready');
  const seek=t=>page.evaluate(t=>{window.__timelines.trending.seek(t,false);},t);
  const values=[];
  for(const [i,shot] of proof.shots.entries()){
   console.log(fmt,'checking',i);
   const m=shot.motion.find(m=>'strokeDashoffset' in m.from),selector=`#s${i} ${m.target}`;
   for(const f of [0,.5,1]){
    const t=shot.start+shot.duration*(m.start+(m.end-m.start)*f);await seek(t);
    const v=await page.locator(selector).evaluate(e=>parseFloat(getComputedStyle(e).strokeDashoffset));
    if(Math.abs(v-1000*(1-f))>1)throw Error('Ink is not being progressively revealed '+JSON.stringify({fmt,i,f,v}));
    values.push({shot:i,fraction:f,stroke_offset:v});
   }
   await seek(shot.start+5.5);
   const box=await page.locator(`#s${i} .caption`).boundingBox();
   if(box.x<0||box.y<0||box.x+box.width>proof.width||box.y+box.height>proof.height)throw Error('Caption escapes native picture');
   const before=await page.screenshot();await seek(23.95);await seek(.2);await seek(shot.start+5.5);
   const after=await page.screenshot();if(hash(before)!==hash(after))throw Error('Reverse seek is not deterministic');
   for(const local of [0.15,1,2,3.5,5.5]){
    await seek(shot.start+local);await page.screenshot({path:path.join(out,`s${i}-${local}.png`)});
   }
  }
  // An actually hidden path must reveal different pixels, not just metadata.
  await seek(.03*6);const empty=await page.locator('#s0 svg').screenshot();await seek(.30*6);const ink=await page.locator('#s0 svg').screenshot();
  if(hash(empty)===hash(ink))throw Error('Path reveal did not change pixels');
  const result={status:'browser-mechanics-only-not-artistic-approval',html_sha256:hash(fs.readFileSync(path.join(dir,'index.html'))),ink_samples:values,reverse_seek_pixel_identity:true,caption_bounds:true,reveal_changes_pixels:true,render_fps:null};
  if(errors.length)throw Error(errors.join('\n'));
  fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));
  if(render){
   const frames=path.join(dir,'frames'),source=path.join(dir,'frames-source.json');
   if(!fs.existsSync(source)||JSON.parse(fs.readFileSync(source)).html_sha256!==result.html_sha256){
    fs.rmSync(frames,{recursive:true,force:true});fs.writeFileSync(source,JSON.stringify({html_sha256:result.html_sha256,fps:12}));
   }
   fs.mkdirSync(frames,{recursive:true});
   for(let i=0;i<24*12;i++){
    const file=path.join(frames,String(i).padStart(5,'0')+'.png');if(fs.existsSync(file))continue;
    await seek(i/12);await page.screenshot({path:file});
   }
   result.render_fps=12;
  }
  if(errors.length)throw Error(errors.join('\n'));
  fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));
  console.log(fmt+': normalized ink, pixel changes, reverse seek, captions PASS');await page.close();
 }
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
