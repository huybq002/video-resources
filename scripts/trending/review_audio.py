#!/usr/bin/env python3
"""Audit actual speech for unexpected repeated phrases; ASR is not listening approval.

Run with an environment containing faster-whisper, e.g. --model base. A supplied
transcript must be a real timestamped transcription of --audio, never script text.
The receipt binds both files and exposes recognition errors for editorial review.
"""
import argparse,collections,hashlib,json,re,subprocess,unicodedata
from pathlib import Path

def tokens(text):return re.findall(r'[^\W_]+',unicodedata.normalize('NFC',text).lower(),re.UNICODE)
def repeated_spans(expected,segments,width=8):
    words=[]
    for s in segments:
        for word in s.get('words',[]):
            words.extend({'text':v,'start':word['start'],'end':word['end']} for v in tokens(word.get('word','')))
    if not words:raise ValueError('Timestamped ASR words are required; script-as-transcript is not a speech check')
    reference=tokens(expected);counts=collections.Counter(tuple(reference[i:i+width]) for i in range(len(reference)-width+1))
    locations=collections.defaultdict(list)
    for i in range(len(words)-width+1):locations[tuple(w['text'] for w in words[i:i+width])].append(i)
    findings=[];covered=set()
    for gram,at in locations.items():
        distinct=[]
        for i in at:
            if not distinct or i-distinct[-1]>=width:distinct.append(i)
        if len(distinct)>max(1,counts[gram]):
            bounds=tuple((round(words[i]['start'],2),round(words[i+width-1]['end'],2)) for i in distinct)
            if any(abs(bounds[0][0]-v)<1 for v in covered):continue
            covered.add(bounds[0][0]);findings.append({'phrase':' '.join(gram),'expected_occurrences':counts[gram],
                'recognized_occurrences':len(distinct),'spans_seconds':bounds,'status':'inspect-unexpected-speech-repetition'})
    return findings

def verify_receipt(project, audio_name='voiceover.wav', review_dir='review/speech'):
    """Gate only opted-in productions, binding actual narration, text and ASR findings."""
    project=Path(project);summary=json.loads((project/'summary.json').read_text())
    folder=project/review_dir;report=json.loads((folder/'audio-review.json').read_text())
    sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
    for field,file in [('audio_sha256',project/audio_name),('summary_sha256',project/'summary.json'),('transcript_sha256',folder/'recognized.json')]:
        if report.get(field)!=sha(file):raise ValueError('Speech review is stale: '+field)
    segments=json.loads((folder/'recognized.json').read_text())
    expected=' '.join(b['narration'] for b in summary['beats'])
    recognized_count=sum(len(tokens(w.get('word',''))) for segment in segments for w in segment.get('words',[]))
    if recognized_count<max(8,len(tokens(expected))*.55):raise ValueError('Speech transcription is too incomplete for a repetition review')
    findings=repeated_spans(expected,segments)
    if findings or report.get('unexpected_repeated_spans') or report.get('status')!='no-unexpected-eight-token-repetition-detected':
        raise ValueError('Unexpected generated speech repetition requires correction and a new speech review')
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--audio',type=Path,required=True);p.add_argument('--summary',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--transcript',type=Path);p.add_argument('--model',default='base');a=p.parse_args()
    summary=json.loads(a.summary.read_text());language=summary['language'];expected=' '.join(b['narration'] for b in summary['beats'])
    if a.transcript:segments=json.loads(a.transcript.read_text())
    else:
        import numpy as np
        from faster_whisper import WhisperModel
        raw=subprocess.run(['ffmpeg','-v','error','-i',str(a.audio),'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout
        model=WhisperModel(a.model,device='cpu',compute_type='int8',cpu_threads=4)
        result,_=model.transcribe(np.frombuffer(raw,dtype=np.float32),language=language,beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=True)
        segments=[{'start':s.start,'end':s.end,'text':s.text,'words':[{'word':w.word,'start':w.start,'end':w.end} for w in s.words]} for s in result]
    recognized_count=sum(len(tokens(w.get('word',''))) for segment in segments for w in segment.get('words',[]))
    if recognized_count<max(8,len(tokens(expected))*.55):raise ValueError('Speech transcription is too incomplete for a repetition review')
    a.out.mkdir(parents=True,exist_ok=True);transcript=a.out/'recognized.json';transcript.write_text(json.dumps(segments,ensure_ascii=False,indent=2)+'\n')
    sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest();findings=repeated_spans(expected,segments)
    report={'status':'requires-editorial-review' if findings else 'no-unexpected-eight-token-repetition-detected','audio_sha256':sha(a.audio),'summary_sha256':sha(a.summary),'transcript_sha256':sha(transcript),'unexpected_repeated_spans':findings,'recognition_method':('Supplied timestamped ASR cache; its original recognition must be reviewed' if a.transcript else 'faster-whisper '+a.model+'; no prompt or script supplied to recognition'),'limits':['ASR may miss or misrecognize words, especially names and Vietnamese.','Zero repeated spans does not establish complete word accuracy, emotional delivery or acoustic approval.','This checks repeated recognized phrases, not whether two paraphrased sentences redundantly explain the same point.']}
    (a.out/'audio-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False,indent=2))
    if findings:raise SystemExit(2)
if __name__=='__main__':main()
