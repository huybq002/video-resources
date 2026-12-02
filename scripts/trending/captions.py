"""Measured pixel wrapping and punctuation-aware verbatim caption chunks.

Times are estimated inside measured narration cues, never advertised as alignment.
"""
from PIL import ImageFont


def layout(summary, timeline, width, font_size=48):
    font=ImageFont.truetype('DejaVuSans-Bold.ttf',font_size)
    result=[]
    for beat,cue in zip(summary['beats'],timeline['cues']):
        words=beat['narration'].split();groups=[];lines=[''];start=0
        for i,word in enumerate(words):
            proposed=(lines[-1]+' '+word).strip()
            if font.getlength(word)>width:raise ValueError('Caption word exceeds native text width')
            if font.getlength(proposed)>width:
                if len(lines)==2:
                    groups.append((start,i,lines));start=i;lines=[word]
                else:lines.append(word)
            else:lines[-1]=proposed
            if word.endswith(('.', '?','!', ';',':')) and i-start>=3:
                groups.append((start,i+1,lines));start=i+1;lines=['']
        if any(lines):groups.append((start,len(words),lines))
        duration=cue['endMs']-cue['startMs']
        for a,b,lines in groups:
            result.append({'startMs':cue['startMs']+round(duration*a/len(words)),
                           'endMs':cue['startMs']+round(duration*b/len(words)),
                           'lines':lines,'text':' '.join(words[a:b])})
    return result
