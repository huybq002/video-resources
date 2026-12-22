"""Four complete verified native editions, documents and real listening previews."""
from pathlib import Path
import json,hashlib,shutil,zipfile,subprocess,importlib.util
ROOT=Path(__file__).resolve().parents[4];r=ROOT/'outputs/kilonova';v=json.loads((r/'verification.json').read_text());assert len(v['editions'])==4
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();d=r/'final';d.mkdir(exist_ok=True);rows=[]
for a in v['editions']:
 p=r/a['language']/a['edition']/'project';name=a['language']+('-master.mp4' if a['edition']=='youtube' else '-portrait.mp4');assert h(p/'output.mp4')==a['sha256'];shutil.copyfile(p/'output.mp4',d/name);rows.append({**a,'file':name})
for name in ['verification.json','brief.md','revision-log.json']:shutil.copyfile(r/name,d/name)
for name in ['source-ledger.json','scene-research.md','asset-credits.md','narration-to-picture.md']:shutil.copyfile(r/'research'/name,d/name)
report=ROOT/'reports/2026-12-09-kilonova-director-review.md';assert report.exists();shutil.copyfile(report,d/'director-review.md')
spec=importlib.util.spec_from_file_location('author',Path(__file__).with_name('author.py'));A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
for lang in ['vi','en']:
 p=r/lang/'youtube/project';subprocess.run(['ffmpeg','-v','error','-y','-ss','5','-i',str(p/'output.mp4'),'-frames:v','1',str(d/f'thumbnail-{lang}.jpg')],check=True)
 s=json.loads((p/'summary.json').read_text());t=json.loads((p/'timeline.json').read_text());lines=[s['title'],'','AI narration. Original material/nuclear/orbit/recycling diagrams, NASA artist visualisations and actual ESO spectral montage. Artist views are not resolved merger footage; the mechanism is not a literal Au197 pathway. Gold/platinum production does not establish a unique event of origin for every object.','Visual credit: NASA\'s Goddard Space Flight Center/CI Lab, https://svs.gsfc.nasa.gov/12740/; NASA factual media guidelines, raw artwork only. No NASA soundtrack reused.','Spectrum: ESO/E. Pian et al./S. Smartt & ePESSTO, https://www.eso.org/public/images/eso1733j/, CC BY4.0 https://creativecommons.org/licenses/by/4.0/, resized/positioned. Strontium identification is supported separately by the2019 ESO release, not a new peak annotation on this chart.','Star-forming region: ESO/H. Drass et al., https://www.eso.org/public/images/eso1625a/, CC BY4.0; resized/positioned generic infrared Orion example, not GW170817 ejecta.',
'Music: Seeds of Heavy Light, original sparse bowed harmonic-like tones and metallic overtones, newly composed for measured cues; no external samples, no piano/drums. Isolated/mixed previews are actual production audio; no continuous listening or acoustic approval claimed.','Captions and annotations: text only, transparent, no borders.','Review: actual sampled encoded images and independent complete decoding; see director-review for failed iterations and remaining reading warnings.','','Sources:']+s['sources']+['','Chapters:']
 for i,c in enumerate(t['cues']):
  sec=int(c['startMs']/1000);lines.append(f'{sec//60:02d}:{sec%60:02d} '+A.HEAD[i][lang=='en'])
 (d/f'description-{lang}.txt').write_text('\n'.join(lines)+'\n')
 for kind,audio in [('voice','voiceover.wav'),('music','score.wav'),('mix','mix.wav')]:subprocess.run(['ffmpeg','-v','error','-y','-i',str(p/audio),'-t','25','-c:a','libmp3lame','-q:a','3',str(d/f'preview-{lang}-{kind}.mp3')],check=True)
(d/'manifest.json').write_text(json.dumps({'editions':rows},indent=2)+'\n');(d/'README.md').write_text('# Kilonova — four complete native editions\n\n'+''.join(f'- [{a["file"]}]({a["file"]}): {a["duration"]:.3f}s\n' for a in rows)+'\nSame complete narration PCM and timeline within each language. Source credits, limitations, actual revision/review scope and real voice/music/mix previews included. No continuous listening or artistic approval claimed.\n')
zp=r/'Kilonova_VI_EN_4_videos.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:
 for p in sorted(d.iterdir()):z.write(p,p.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert len([n for n in z.namelist() if n.endswith('.mp4')])==4
 for p in d.iterdir():assert hashlib.sha256(z.read(p.name)).hexdigest()==h(p)
(r/'zip-manifest.json').write_text(json.dumps({'archive':zp.name,'sha256':h(zp),'CRC':'passed','entry_sha256':{p.name:h(p) for p in d.iterdir()}},indent=2)+'\n');print(zp)
