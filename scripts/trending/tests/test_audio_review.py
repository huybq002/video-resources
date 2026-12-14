import sys,unittest,json,tempfile,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from review_audio import repeated_spans,verify_receipt

def recognized(text):return [{'words':[{'word':w,'start':i*.3,'end':(i+1)*.3} for i,w in enumerate(text.split())]}]
class AudioReviewTests(unittest.TestCase):
 def test_rejects_generated_speech_loop_absent_from_script(self):
  phrase='chưa đủ chứng minh nó xảy ra vì cuộc khai quật'
  self.assertTrue(repeated_spans(phrase,recognized(phrase+' '+phrase)))
 def test_allows_an_explicit_authored_callback_but_not_a_third_loop(self):
  phrase='a properly authored and meaningful return to an earlier event'
  self.assertFalse(repeated_spans(phrase+' '+phrase,recognized(phrase+' '+phrase)))
  self.assertTrue(repeated_spans(phrase+' '+phrase,recognized(' '.join([phrase]*3))))
 def test_untranscribed_script_is_not_a_pass(self):
  with self.assertRaises(ValueError):repeated_spans('abc',[{'text':'abc'}])
 def test_receipt_rejects_a_changed_voice_and_recomputed_bad_transcript(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp);folder=p/'review/speech';folder.mkdir(parents=True)
   phrase='one original sentence containing enough words for the speech checker'
   (p/'summary.json').write_text(json.dumps({'beats':[{'narration':phrase}]}));(p/'voiceover.wav').write_bytes(b'explicit synthetic hash fixture')
   (folder/'recognized.json').write_text(json.dumps(recognized(phrase)))
   sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
   report={'status':'no-unexpected-eight-token-repetition-detected','unexpected_repeated_spans':[],**{f:sha(q) for f,q in [('audio_sha256',p/'voiceover.wav'),('summary_sha256',p/'summary.json'),('transcript_sha256',folder/'recognized.json')]}}
   (folder/'audio-review.json').write_text(json.dumps(report));verify_receipt(p)
   (p/'voiceover.wav').write_bytes(b'changed narration')
   with self.assertRaisesRegex(ValueError,'stale'):verify_receipt(p)
   report['audio_sha256']=sha(p/'voiceover.wav');(folder/'recognized.json').write_text(json.dumps(recognized(phrase+' '+phrase)));report['transcript_sha256']=sha(folder/'recognized.json');(folder/'audio-review.json').write_text(json.dumps(report))
   with self.assertRaisesRegex(ValueError,'repetition'):verify_receipt(p)
 def test_incomplete_recognition_cannot_pass_receipt_verification(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp);folder=p/'review/speech';folder.mkdir(parents=True)
   (p/'summary.json').write_text(json.dumps({'beats':[{'narration':' '.join(['long complete spoken material']*30)}]}));(p/'voiceover.wav').write_bytes(b'synthetic fixture')
   (folder/'recognized.json').write_text(json.dumps(recognized('only a tiny portion was recognized from this fixture')))
   sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
   report={'status':'no-unexpected-eight-token-repetition-detected','unexpected_repeated_spans':[],**{f:sha(q) for f,q in [('audio_sha256',p/'voiceover.wav'),('summary_sha256',p/'summary.json'),('transcript_sha256',folder/'recognized.json')]}}
   (folder/'audio-review.json').write_text(json.dumps(report))
   with self.assertRaisesRegex(ValueError,'incomplete'):verify_receipt(p)
if __name__=='__main__':unittest.main()
