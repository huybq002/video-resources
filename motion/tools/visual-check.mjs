// Shared pre-render gate: checks the actual rig and authored film, regardless of subject matter.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { BED_TRANSITION, BED_SEAT } from '../engine/bed.js';
import { Actor, VERB_NAMES } from '../engine/rig.js';
import { DIM, FOOT, skeleton, legSupport } from '../engine/skeleton.js';
import { stageFrame, holderAt } from '../engine/staging.js';

const finite=Number.isFinite;
const distance=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const appearance=['shirt','bottom','bottomColor','top','hair','hairStyle','skin','robe'];

export function checkFilm(film) {
  const errors=[];
  const fail=(where,message)=>errors.push(`${where}: ${message}`);
  const looks=(look,where)=>{
    if(look.bottom!=null&&!['none','shorts','skirt'].includes(look.bottom)) fail(where,'bottom must be none, shorts or skirt (no long trousers)');
    if(look.hairStyle!=null&&!['short','long','bald','curly'].includes(look.hairStyle)) fail(where,'unsupported hairStyle; use the shared hair renderer');
    if(look.top!=null&&!['shirt','tunic'].includes(look.top)) fail(where,'top must be shirt or tunic');
  };
  for(const [id,look] of Object.entries(film.cast||{})) looks(look,`cast ${id}`);
  for(const scene of film.scenes||[]) {
    const where=`scene ${scene.id}`, place=film.places?.[scene.place];
    if(!place){fail(where,`unknown place ${scene.place}`);continue;}
    const layers=['far','mid','front','near'].map(k=>place[k]||[]);
    const minimal=film.style==='B1'||place.visual_mode==='minimal';
    if(place.visual_mode==='minimal'&&film.style!=='B1'&&!(place.visual_reason||'').trim()) fail(where,'minimal setting needs a story-specific visual_reason');
    if(!minimal) {
      if(layers.filter(l=>l.length).length<2||new Set(layers.flat().map(e=>e.type)).size<3)
        fail(where,'setting too sparse: use at least two depth layers and three distinct element types, or justify a minimal setting');
      if(![...(place.ambient||[]),...(place.particles||[]),...(scene.ambient||[]),...(scene.particles||[])].length)
        fail(where,'setting has no ambient life; add movement appropriate to this place');
    }
    for(const a of scene.actions||[]) {
      if(!scene.cast?.[a.who]) fail(where,`action references missing actor ${a.who}`);
      if(!VERB_NAMES.includes(a.verb)) fail(where,`unsupported verb ${a.verb}`);
      if(a.verb==='face'&&![1,-1].includes(a.dir)) fail(where,'face.dir must be +1 or -1');
    }
    const props=scene.props||[];
    const validSpan=c=>finite(c.t0)&&finite(c.t1)&&c.t0<c.t1;
    const point=p=>Array.isArray(p)&&p.length===2&&p.every(finite);
    let interactionsValid=true;
    const interactionFail=message=>{interactionsValid=false;fail(where,message);};
    for(const p of props) {
      if(p.grip&&(!point(p.grip)||p.grip.some(v=>v<0||v>1)))interactionFail(`prop ${p.id}: grip must be two texture coordinates in 0..1`);
      if(p.follow&&!scene.cast?.[p.follow.who])interactionFail(`prop ${p.id}: missing follow actor`);
      const held=(p.held||[]).slice().sort((a,b)=>a.t0-b.t0);
      for(const [i,h] of held.entries()) {
        if(!scene.cast?.[h.who]||!validSpan(h)||!['front','back'].includes(h.hand||'front'))interactionFail(`prop ${p.id}: invalid holder, hand or interval`);
        if(i&&h.t0<held[i-1].t1)interactionFail(`prop ${p.id}: overlapping owners`);
        if(i&&h.who!==held[i-1].who) {
          if(Math.abs(h.t0-held[i-1].t1)>1e-6)interactionFail(`prop ${p.id}: gap in ownership; use handoff`);
          if(!(scene.transfers||[]).some(tr=>tr.prop===p.id&&tr.from===held[i-1].who&&tr.to===h.who&&Math.abs(tr.contact-h.t0)<1e-6))
            interactionFail(`prop ${p.id}: changing owners needs a handoff contact, not a teleport`);
        }
      }
    }
    for(const cue of scene.attention||[]) {
      if(!scene.cast?.[cue.who]||!validSpan(cue)||!(point(cue.target)||scene.cast?.[cue.target]||props.some(p=>p.id===cue.target)))
        interactionFail('attention needs a valid actor, target and time interval');
    }
    for(const tr of scene.transfers||[]) {
      const p=props.find(p=>p.id===tr.prop);
      if(!p||tr.from===tr.to||!scene.cast?.[tr.from]||!scene.cast?.[tr.to]||!validSpan(tr)||
        !(tr.t0<tr.contact&&tr.contact<tr.t1)||!point(tr.point)||
        !['front','back'].includes(tr.fromHand||'front')||!['front','back'].includes(tr.toHand||'front')) {
        interactionFail('handoff needs a prop, two actors, valid hands, contact point and t0 < contact < t1');continue;
      }
      if(p.scale_with_actor)interactionFail(`prop ${p.id}: handoff must preserve world size (remove scale_with_actor)`);
      const before=holderAt(p,tr.contact-1e-6),after=holderAt(p,tr.contact);
      if(before?.who!==tr.from||after?.who!==tr.to||before?.t1!==tr.contact||after?.t0!==tr.contact)
        interactionFail(`prop ${p.id}: ownership must switch exactly on handoff contact`);
    }
    for(const [id,c] of Object.entries(scene.cast||{})) {
      const label=`${where}, actor ${id}`, base=film.cast?.[c.as||id];
      if(!base){fail(label,'missing shared cast look');continue;}
      const look={...base,...c.look,facing:c.facing??1}; looks(look,label);
      if(appearance.some(key=>c.look?.[key]!=null&&c.look[key]!==base[key])&&!(c.costume_change||'').trim())
        fail(label,'appearance changes between scenes; reuse the shared look or explain costume_change');
      const scale=c.s??1;
      if(!finite(scale)||scale<=0||!finite(c.x)||!finite(c.y??900)||![1,-1].includes(look.facing)) {
        fail(label,'invalid scale, floor mark or facing');continue;
      }
      const actions=(scene.actions||[]).filter(a=>a.who===id);
      let supportsValid=true;
      for(const a of actions.filter(a=>a.support)) {
        const r=a.support;
        if(!['seat','bed'].includes(r.kind)||![r.x,r.y,r.floor,r.w].every(finite)||r.w<=0||r.floor<=r.y||
          a.verb!==(r.kind==='seat'?'sit':'lie')) {
          fail(label,'invalid support: need kind, x, y, width w, floor and matching sit/lie verb');supportsValid=false;
        }
        if(r.kind==='bed'&&a.t1-a.t0<BED_TRANSITION) {
          fail(label,`bed action needs at least ${BED_TRANSITION} seconds before release`);supportsValid=false;
        }
        const release=r.kind==='bed'?BED_TRANSITION:1.2;
        if(actions.some(b=>['walk','run'].includes(b.verb)&&b.t0<a.t1+release&&b.t1>a.t0-.05)) {
          fail(label,'travel overlaps supported rest; stop before sitting/lying');supportsValid=false;
        }
      }
      if(!supportsValid)continue;
      const actor=new Actor(`${id}@${scene.id}`,look,actions,[]);
      const times=new Set([scene.t0,Math.max(scene.t0,scene.t1-0.001)]);
      for(let t=scene.t0;t<scene.t1;t+=0.25) times.add(t);
      for(const a of actions) for(const u of [0,.05,.25,.5,.75,.95,1]) {
        const t=a.t0+(a.t1-a.t0)*u;
        if(t>=scene.t0&&t<scene.t1)times.add(t);
      }
      for(const a of actions.filter(a=>a.support?.kind==='bed'))
        for(const offset of [0,.1,BED_SEAT,1.2,1.8,BED_TRANSITION])
          for(const t of [a.t0+offset,a.t1+offset])if(t>=scene.t0&&t<scene.t1)times.add(t);
      for(const t of times) {
        const at=actor.place(t,c.x,c.y??900), p=actor.pose(t,at,scale), s=skeleton(at,p,scale);
        const limbs=[[s.legFront,DIM.thigh,DIM.shin],[s.legBack,DIM.thigh,DIM.shin],
          [s.armFront,DIM.upper,DIM.fore],[s.armBack,DIM.upper,DIM.fore]];
        const bad=limbs.some(([l,a,b])=>!l.flat().every(finite)||Math.abs(distance(l[0],l[1])-a*scale)>1e-6||Math.abs(distance(l[1],l[2])-b*scale)>1e-6);
        const contact=Math.max(legSupport(s.legFront,scale),legSupport(s.legBack,scale));
        let contactBad=false;
        if(p.support?.weight>0) {
          const r=p.support;
          if(Math.abs(at.x-r.x)>25*scale||Math.abs(at.y-r.floor)>1e-6)contactBad=true;
          if(r.kind==='seat') {
            contactBad ||= Math.abs(contact-r.floor)>1e-6;
            if(r.weight>.999)contactBad ||= Math.abs(s.hip[1]+18*scale-r.y)>.01 ||
              [s.legBack,s.legFront].some(l=>Math.abs(l[2][1]+FOOT.sole*scale-r.floor)>.01) || r.w<85*scale;
          } else {
            const q=r.recline||0;
            if(q===0)contactBad ||= Math.abs(contact-r.floor)>1e-5;
            if(r.weight>.999) {
              contactBad ||= Math.abs(s.hip[1]+(18+12*q)*scale-r.y)>.01;
              for(const [side,limb] of [[1,s.legFront],[-1,s.legBack]]) {
                const step=68+side*5;
                const target=[r.x+at.facing*(step+(120+side*4-step)*q)*scale,
                  (r.floor-FOOT.sole*scale)*(1-q)+(r.y-FOOT.sole*scale)*q-Math.sin(Math.PI*q)**2*20*scale];
                contactBad ||= distance(limb[2],target)>.01;
              }
            }
            const body=[...s.legBack,...s.legFront,s.hip,s.sh,s.hc];
            const left=Math.min(...body.map(v=>v[0]),s.hc[0]-DIM.head*scale)-10*scale;
            const right=Math.max(...body.map(v=>v[0]),s.hc[0]+DIM.head*scale)+10*scale;
            contactBad ||= left<r.x-r.w/2 || right>r.x+r.w/2;
            if(q>.999)contactBad ||= Math.abs(Math.max(s.sh[1]+30*scale,s.hip[1]+28*scale,s.hc[1]+DIM.head*scale,contact)-r.y)>.1;
          }
        } else if(s.contacts) {
          for(const [name,limb] of [['front',s.legFront],['back',s.legBack]])
            contactBad ||= distance(limb[2],s.contacts[name].ankle)>.01;
          if(at.journey.from[1]===at.journey.to[1])contactBad ||= Math.abs(contact-at.y)>1e-6;
        } else contactBad=Math.abs(contact-at.y)>1e-6;
        if(bad||!finite(contact)||contactBad) {
          fail(label,`invalid bones or floor contact at ${t.toFixed(2)}s`);break;
        }
      }
      actor.g.destroy();actor.view.destroy();
    }
    if(interactionsValid&&((scene.transfers||[]).length||(scene.attention||[]).length)) {
      const actors={};
      for(const [id,c] of Object.entries(scene.cast||{})) {
        const a=new Actor(id,{...film.cast?.[c.as||id],...c.look,facing:c.facing??1},(scene.actions||[]).filter(a=>a.who===id),[]);
        a.home=[c.x,c.y??900];a.s=c.s??1;actors[id]=a;
      }
      const times=new Set((scene.transfers||[]).flatMap(tr=>[tr.t0,tr.contact,tr.t1,...[.25,.5,.75].map(u=>tr.t0+(tr.t1-tr.t0)*u)]));
      for(const t of times) {
        const {frames}=stageFrame(scene,actors,t);
        for(const [id,f] of Object.entries(frames))for(const [name,target] of Object.entries(f.p.handTargets||{})) {
          const arm=f.joints[name==='back'?'armBack':'armFront'];
          if(!arm.flat().every(finite)||distance(arm[2],target)>.05)
            fail(`${where}, actor ${id}`,`unreachable handoff at ${t.toFixed(2)}s; move actors closer or change the contact point`);
        }
      }
      for(const a of Object.values(actors)){a.g.destroy();a.view.destroy();}
    }
  }
  return errors;
}

export function assertVisuals(film) {
  const errors=checkFilm(film);
  if(errors.length)throw new Error(`Visual preflight failed:\n${errors.map(e=>' - '+e).join('\n')}`);
}

if(path.resolve(process.argv[1]||'')===fileURLToPath(import.meta.url)) {
  const source=path.resolve(process.argv[2]||'.');
  const file=fs.statSync(source).isDirectory()?path.join(source,'film.json'):source;
  const errors=checkFilm(JSON.parse(fs.readFileSync(file,'utf8')));
  if(errors.length){console.error(errors.join('\n'));process.exitCode=1;}
  else console.log('visual preflight: OK (rig, floor contact, wardrobe, identity and setting structure; rendered review still required)');
}
