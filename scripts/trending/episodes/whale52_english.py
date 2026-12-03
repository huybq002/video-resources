#!/usr/bin/env python3
"""English localization of the original whale film; leaves Vietnamese editions intact."""
import json,shutil,sys,html
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'scripts/trending'),str(ROOT/'scripts/books')]
from episodes import whale52 as base
from PIL import ImageFont
WORDS=dict(zip(base.HEAD,['Different voice = lonely?','An unusual signal','Sound ≠ emotion','52 vibrations per second','One number, many limits','Energy travels; water vibrates','About 1,500 m/s','Long range has limits','Microphones cannot read minds','Unconfirmed hypotheses','How a larynx makes sound','Hear · recognize · respond','The story we imagine','Different, and still unknown']))
WORDS.update({'Minh họa · không nhận dạng cá thể':'Illustration · not an identified animal','Ghi được âm thanh':'Sound recorded','Cảm xúc: chưa biết':'Feelings: unknown','Tần số không phải căn cước':'Frequency is not an identity','Sơ đồ khái niệm · không số đo':'Conceptual · not measured data','Cùng biên độ · khác tần số':'Same amplitude · different frequency','Đồ thị khái niệm · không bản ghi':'Conceptual curves · not a recording','Hạt nước dao động tại chỗ':'Water particles vibrate locally','Nước biển':'Seawater','Không khí':'Air','So sánh trong cùng khoảng thời gian':'Compared over the same time','Tản năng lượng · hấp thụ · tiếng ồn':'Spreading · absorption · noise','Lai giống?':'Hybrid ancestry?','Bộ máy phát âm?':'Vocal anatomy?','Chưa có xác nhận':'Not confirmed','Cơ chế chung · không khám cá thể':'General model · not this animal','Nghe thấy?':'Detect it?','Nhận ra?':'Recognize it?','Đáp lại?':'Respond?','Ta đang kể câu chuyện của ai?':'Whose story are we telling?'})
original_tx=base.tx
current_width=1500

def english_tx(x,y,text,size=32,color=base.WHITE,anchor='middle'):
 text=WORDS.get(text,text);size=max(28,size);font=ImageFont.truetype('DejaVuSans-Bold.ttf',size);rows=['']
 for word in text.split():
  candidate=(rows[-1]+' '+word).strip()
  if rows[-1] and font.getlength(candidate)>current_width:rows.append(word)
  else:rows[-1]=candidate
 return ''.join(original_tx(x,y+j*size*1.2,row,size,color,anchor) for j,row in enumerate(rows))
original_artwork=base.artwork

def english_artwork(i,v,fmt,lang):
 global current_width
 current_width=630 if fmt=='tiktok' else 1480
 svg,motions,family=original_artwork(i,v,fmt,lang)
 if i==9:
  for m in motions:
   m.update(start=0,end=1,**{'from':{'x':-120,'opacity':.55},'to':{'x':0,'opacity':1}})
 return svg,motions,family

def build():
 from assemble_editions import assemble
 from retention import finish_narration
 from batch import check_excerpt
 base.tx=english_tx;base.artwork=english_artwork
 root=ROOT/'outputs/whale52';master=root/'en/youtube/project';base.make_plan(master,list(range(14)),None)
 for part,(a,b) in enumerate(((0,7),(7,14)),1):
  summary=json.loads((master/'summary.json').read_text());summary['video_format']='tiktok';summary['beats']=summary['beats'][a:b];summary['title']+=f' · Part {part}';summary['retention']['resolution']='Sound travels through water; recordings do not measure loneliness.' if part==1 else 'An unusual voice invites curiosity without unsupported claims of isolation.'
  short=root/f'en/shorts/part-{part:02d}/project';assemble([(master,i) for i in range(a,b)],summary,short);timing=finish_narration(short,json.loads((short/'timeline.json').read_text()),1800);(short/'timeline.json').write_text(json.dumps(timing,indent=2));shutil.copyfile(master/'voice.json',short/'voice.json');check_excerpt(master,short,{'start_beat':a,'end_beat':b});base.make_plan(short,list(range(a,b)),None)
if __name__=='__main__':build()
