"""Delivery cannot silently rewrite content, invent controls or remove inner pauses."""
import copy
import importlib.util
import sys
import json
import hashlib
import tempfile
import unittest
from pathlib import Path

MODULE=Path(__file__).resolve().parents[1]/'directed_narration.py'
spec=importlib.util.spec_from_file_location('directed_narration',MODULE)
delivery=importlib.util.module_from_spec(spec);spec.loader.exec_module(delivery)

class DirectedNarrationTests(unittest.TestCase):
 def test_normal_prepare_routes_opted_in_summary_to_directed_synthesis(self):
  import video
  from types import SimpleNamespace
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);args=SimpleNamespace(summary=root/'summary.json',project=root/'project',genre='explainer',voice='Thanh Bình')
   # Use the same imported module that the public prepare entry point resolves.
   import directed_narration as public_delivery
   with patch.object(video,'load_summary',return_value=self.example()),patch.object(public_delivery,'prepare',return_value='directed') as routed:
    self.assertEqual(video.prepare(args),'directed')
    routed.assert_called_once_with(args.summary,args.project,args.voice)
 def example(self):
  return {'delivery':{'version':1},'beats':[{'narration':'Chờ một phút. Vì sao?', 'delivery':{'intent':'Ask, then allow thought','segments':[{'text':'Chờ một phút.','pause_after_ms':380},{'text':'Vì sao?','edge_prosody':{'rate':'-6%','pitch':'+2Hz'}}]}}]}
 def test_words_cannot_be_added_deleted_or_reordered(self):
  delivery.validate(self.example())
  for text in ('Chờ hai phút.','Một phút chờ.','Chờ phút.'):
   d=self.example();d['beats'][0]['delivery']['segments'][0]['text']=text
   with self.subTest(text=text),self.assertRaisesRegex(ValueError,'words in order'):delivery.validate(d)
 def test_unsupported_or_excessive_controls_and_pauses_abort(self):
  for mutation in ({'edge_prosody':{'rate':'+13%'}},{'edge_prosody':{'pitch':'+9Hz'}},{'edge_prosody':{'emotion':'sad'}},{'pause_after_ms':901},{'pause_after_ms':True}):
   d=self.example();d['beats'][0]['delivery']['segments'][0].update(mutation)
   with self.subTest(mutation=mutation),self.assertRaises(ValueError):delivery.validate(d)
 def test_trim_retains_breath_context_and_internal_silence_exactly(self):
  import numpy as np
  sr=1000
  raw=np.concatenate([np.zeros(300),np.ones(200)*.2,np.zeros(450),np.ones(200)*.2,np.zeros(300)]).astype('float32')
  clip,meta=delivery.outer_silence(raw,sr)
  self.assertEqual(meta,{'trim_start_samples':220,'trim_end_samples':220})
  np.testing.assert_array_equal(clip,raw[220:-220])
  np.testing.assert_array_equal(clip[280:730],np.zeros(450))
  with self.assertRaisesRegex(ValueError,'no measurable speech'):delivery.outer_silence(np.zeros(1000),sr)
 def test_actual_pause_is_checked_even_with_a_rehashed_receipt(self):
  import numpy as np
  import soundfile as sf
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);data=self.example();data['language']='vi'
   (root/'summary.json').write_text(json.dumps(data));(root/'voice.json').write_text(json.dumps({'voice':'Thanh Bình'}))
   sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
   pieces=[];segments=[];cursor=0
   for j,segment in enumerate(data['beats'][0]['delivery']['segments']):
    file=root/f'phrase-{j}.wav';sf.write(file,np.ones(100,dtype='int16')*1000,1000,subtype='PCM_16')
    file.with_suffix('.json').write_text(json.dumps({'request':{'text':segment['text'],'voice':'Thanh Bình','prosody':{}}}))
    pause=380 if j==0 else 0
    segments.append({'cache_file':file.name,'sha256':sha(file),'actual_voice':'Thanh Bình','startMs':cursor,'endMs':cursor+100,'pauseAfterMs':pause})
    pieces.extend([np.ones(100,dtype='int16')*1000,np.zeros(pause,dtype='int16')]);cursor+=100+pause
   audio=np.concatenate(pieces+[np.zeros(2200,dtype='int16')]);sf.write(root/'voiceover.wav',audio,1000,subtype='PCM_16')
   record={'summary_sha256':sha(root/'summary.json'),'voice_sha256':sha(root/'voiceover.wav'),'phrases':[{'beat':0,'segments':segments}]}
   (root/'narration-delivery.json').write_text(json.dumps(record))
   self.assertEqual(delivery.verify_delivery(root)['phrases'],2)
   audio[200]=100;sf.write(root/'voiceover.wav',audio,1000,subtype='PCM_16');record['voice_sha256']=sha(root/'voiceover.wav');(root/'narration-delivery.json').write_text(json.dumps(record))
   with self.assertRaisesRegex(ValueError,'actual silence'):delivery.verify_delivery(root)

if __name__=='__main__':unittest.main()
