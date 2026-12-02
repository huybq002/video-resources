"""Measured pixel wrapping and punctuation-aware verbatim caption chunks.

Times are estimated inside measured narration cues, never advertised as alignment.
"""
from PIL import ImageFont


def _rebalance_tails(groups, words, font, width):
    """Keep a wrapped sentence ending from flashing as a one-word caption.

    Preserve deliberate short sentences and every word. Only redistribute a
    continuation whose preceding group did not end at a sentence boundary.
    """
    def wrap(a,b):
        lines=['']
        for word in words[a:b]:
            trial=(lines[-1]+' '+word).strip()
            if font.getlength(trial)>width:lines.append(word)
            else:lines[-1]=trial
        return lines
    result=[]
    for a,b,lines in groups:
        if result and b-a<4 and not words[a-1].endswith(('.', '?','!', ';',':')):
            pa,pb,previous=result[-1]
            joined=wrap(pa,b)
            if len(joined)<=2:
                result[-1]=(pa,b,joined)
                continue
            # Balance the two display times while retaining two native lines.
            candidates=[]
            # Seven-word spans cannot form two groups of four. Allow a
            # three-word continuation rather than leaving the final word alone.
            for cut in range(pa+3,b-2):
                left,right=wrap(pa,cut),wrap(cut,b)
                if len(left)<=2 and len(right)<=2:
                    candidates.append((abs((cut-pa)-(b-cut)),cut,left,right))
            if candidates:
                _,cut,left,right=min(candidates,key=lambda x:x[0])
                result[-1]=(pa,cut,left);result.append((cut,b,right))
                continue
        result.append((a,b,lines))
    return result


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
        groups=_rebalance_tails(groups,words,font,width)
        duration=cue['endMs']-cue['startMs']
        for a,b,lines in groups:
            result.append({'startMs':cue['startMs']+round(duration*a/len(words)),
                           'endMs':cue['startMs']+round(duration*b/len(words)),
                           'lines':lines,'text':' '.join(words[a:b])})
    return result
