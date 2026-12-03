#!/usr/bin/env python3
"""Original MV using owner-provided cutout parts and the unchanged song."""
from pathlib import Path
import json,shutil,hashlib
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'outputs/music-video/finding-my-own-beat';P=OUT/'render';A=P/'assets';A.mkdir(parents=True,exist_ok=True)
src=OUT/'asset-review/character.png';im=Image.open(src).convert('RGBA');v=np.array(im);rgb=v[:,:,:3].astype(float);green=rgb[:,:,1]-np.maximum(rgb[:,:,0],rgb[:,:,2]);alpha=np.clip((105-green)/60,0,1);v[:,:,3]=(alpha*255).astype('uint8');v[:,:,1]=np.minimum(rgb[:,:,1],np.maximum(rgb[:,:,0],rgb[:,:,2])+4).clip(0,255).astype('uint8');im=Image.fromarray(v)
boxes={'head':(86,38,248,238),'hairback':(487,38,652,216),'hairfront':(303,37,465,178),'torso':(399,225,551,463),'skirt':(629,439,819,662),'upperarm':(872,42,945,163),'forearm':(871,155,945,274),'hand':(872,277,940,368),'thigh':(864,386,947,558),'shin':(862,548,944,688),'shoe':(863,676,971,746)}
manifest=[]
for name,box in boxes.items():
 f=A/(name+'.png');im.crop(box).save(f);manifest.append({'name':name,'source':str(src.relative_to(ROOT)),'crop':box,'file':'assets/'+f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
shutil.copy2('/home/huybq1/Music/Finding_My_Own_Beat.mp3',P/'song.mp3');shutil.copy2(ROOT/'outputs/whale52/vi/youtube/project/assets/gsap.min.js',A/'gsap.min.js')
# Scene-specific actions with a visible start, consequence and changed state.
shots=[
(0,6.2,'room','wide','still','empty-room'),(6.2,12.34,'room','detail','frame','frame-hesitate'),
(12.34,19,'room','medium','seated','sit-grief'),(19,24.52,'room','wide','seated','cold-room'),(24.52,31.02,'room','detail','frame','photo-memory'),(31.02,37.16,'room','medium','standup','stand-choice'),
(37.16,43.66,'door','wide','open-door','open-door'),(43.66,49.98,'door','medium','rain-hand','breathe-rain'),
(49.98,56.4,'door','wide','step','first-step'),(56.4,63,'street','medium','resolve','find-light'),(63,69.6,'street','wide','stumble','catch-balance'),(69.6,76.38,'street','medium','recover','rise-first'),
(76.38,82.1,'room','detail','pour','fill-cup'),(82.1,88.08,'street','wide','walk','own-footsteps'),(88.08,95.06,'street','medium','reflection','memory-passes'),(95.06,101.78,'street','wide','walk','move-on'),
(101.78,108,'roof','wide','dance-small','start-rhythm'),(108,114.5,'roof','medium','dance-small','open-shoulders'),(114.5,121,'roof','wide','dance-turn','weight-change'),(121,127.66,'roof','medium','resolve','rise-second'),
(127.66,134,'roof','detail','tap','listen-hand'),(134,140.02,'roof','wide','dance-small','answer-feet'),
(140.02,144.68,'street','medium','reflection','meet-reflection'),(144.68,147.78,'street','close','resolve','look-up'),
(147.78,154,'roof','wide','dance-full','full-phrase-a'),(154,160.02,'roof','medium','dance-full','full-phrase-b'),(160.02,166.52,'roof','wide','dance-turn','full-phrase-c'),(166.52,172.02,'roof','wide','resolve','free-space'),
(172.02,176.5,'room','detail','put-frame','close-memory'),(176.5,180.767347,'room','wide','leave','life-continues')]
plan={'duration':180.767347,'audio_sha256':hashlib.sha256((P/'song.mp3').read_bytes()).hexdigest(),'shots':[dict(start=a,end=b,set=c,framing=d,action=e,id=f) for a,b,c,d,e,f in shots],'assets':manifest,'notes':['Original native backgrounds with owner-provided character sprite parts.','New procedural articulated motions, not a preexisting dance/walk rig.','No verified lyric subtitles or lip sync.']};(P/'mv-plan.json').write_text(json.dumps(plan,indent=2))
html=(Path(__file__).with_name('finding_beat.html')).read_text().replace('__PLAN__',json.dumps(plan)).replace('__DURATION__',str(plan['duration']))
(P/'index.html').write_text(html);(P/'hyperframes.json').write_text(json.dumps({'$schema':'https://hyperframes.studio/schema.json','entry':'index.html'}))
# Actual keyed parts review, not an AI-generated style mockup.
tiles=[]
for name in boxes:
 x=Image.open(A/(name+'.png'));x.thumbnail((180,200));t=Image.new('RGB',(220,240),'#aaaab1');t.paste(x,((220-x.width)//2,30),x);ImageDraw.Draw(t).text((8,8),name,fill='black');tiles.append(t)
sheet=Image.new('RGB',(220*6,480),'#303846')
for i,t in enumerate(tiles):sheet.paste(t,((i%6)*220,(i//6)*240))
sheet.save(OUT/'asset-review/keyed-parts.jpg');print(P)
