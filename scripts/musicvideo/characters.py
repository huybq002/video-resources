"""Reusable restrained human illustration. Complex actions fail explicitly.

Supply authored cast colors; supports only standing, seated and a fixed umbrella
hold. Camera transforms must wrap the complete set, including every support.
"""
from contextlib import contextmanager
from drawing import *

ALLOWED_ACTIONS = frozenset({'stand', 'sit', 'hold-umbrella'})

def validate_action(action):
    if action not in ALLOWED_ACTIONS:
        raise ValueError(f'Unsupported restrained action: {action}; author a supported pose or object cutaway')

@contextmanager
def scene_camera(context, *, target, anchor, zoom=1):
    if zoom <= 0:
        raise ValueError('camera zoom must be positive')
    context.save()
    context.translate(*anchor)
    context.scale(zoom, zoom)
    context.translate(-target[0], -target[1])
    try:
        yield
    finally:
        context.restore()

def character(c,x,floor,s,t,who='ava',mood='neutral',seated=False,facing=1,umbrella=False,*,cast):
 """Authored resting silhouette: no walk cycle, IK, crouch or free wrist targets."""
 d=cast[who];c.save();c.translate(x,floor);c.scale(s*facing,s)
 skin=d['skin'];hair=d['hair'];coat=d['coat'];ink='#343746'
 oval(c,0,5,43,5,'#253e48',.16)
 # Draw curved filled shapes instead of jointed stick limbs.
 def path(points,hue):
  col(c,hue);c.new_path()
  for op,p in points:
   if op=='M':c.move_to(*p)
   elif op=='L':c.line_to(*p)
   elif op=='C':c.curve_to(*p)
   elif op=='Q':pass
  c.close_path();c.fill()
 if seated:
  # Hips sit at -100; knees at -73; shins rest vertically above soles.
  path([('M',(-25,-111)),('C',(-8,-122,14,-119,25,-108)),('L',(63,-94)),('C',(72,-91,75,-84,74,-73)),('L',(69,-8)),('L',(53,-8)),('L',(51,-72)),('L',(-19,-78))],d['pants'])
  path([('M',(-22,-98)),('L',(18,-91)),('L',(45,-76)),('L',(42,-9)),('L',(26,-9)),('L',(24,-64)),('L',(-24,-73))],'#405064')
  for xx in [26,53]:box(c,xx-2,-11,31,11,'#e6d8be',5)
  hip=-103;top=-194
 else:
  path([('M',(-25,-127)),('L',(25,-127)),('C',(27,-89,27,-49,29,-9)),('L',(10,-9)),('L',(-2,-96)),('L',(-12,-9)),('L',(-31,-9)),('C',(-29,-60,-28,-98,-25,-127))],d['pants'])
  stroke(c,[(0,-119),(-2,-96)],'#283b4b',1.4,.5)
  for xx in [-30,10]:box(c,xx-2,-11,32,11,'#e6d8be',5);stroke(c,[(xx-1,-1),(xx+29,-1)],'#47505a',1.5)
  hip=-124;top=-217
 # Near and far arms: relaxed beside torso, or a single pre-authored umbrella hold.
 path([('M',(-24,top+4)),('C',(-43,top+14,-42,hip-30,-36,hip+5)),('L',(-22,hip+5)),('C',(-22,hip-25,-20,top+30,-15,top+16))],coat)
 oval(c,-29,hip+9,7,10,skin)
 path([('M',(-23,top)),('C',(-12,top-9,14,top-9,25,top+2)),('L',(30,hip+5)),('C',(13,hip+13,-10,hip+13,-28,hip+4)),('L',(-29,top+26))],coat)
 # Teal inset, lapel and a quiet clothing seam.
 polygon(c,[(-11,top-1),(11,top-1),(8,top+47),(-4,top+52)],'#d6d8c1' if who!='ava' else '#427e80')
 polygon(c,[(-18,top-2),(-7,top+4),(-11,top+30),(-23,top+15)],'#e2aa70' if who=='ava' else '#98aaa0')
 stroke(c,[(1,top+50),(1,hip+3)],'#e7c391' if who=='ava' else '#a3b8ae',1.2,.65)
 for yy in [hip-31,hip-12]:oval(c,7,yy,1.8,1.8,'#ecddbf')
 if umbrella:
  # Forearm horizontal, hand fixed at shaft; no waving/reaching animation.
  path([('M',(23,top+4)),('C',(40,top+12,41,top+41,41,top+49)),('L',(-39,top+49)),('L',(-39,top+35)),('L',(25,top+34)),('L',(17,top+12))],coat)
  oval(c,-42,top+41,7,10,skin)
 else:
  path([('M',(24,top+3)),('C',(42,top+20,41,hip-26,35,hip+7)),('L',(22,hip+7)),('C',(24,hip-24,22,top+39,17,top+17))],coat)
  oval(c,28,hip+11,7,10,skin)
 # Neck, curved hair silhouette and a small three-quarter face.
 box(c,-6,top-22,15,28,skin,5);hy=top-47
 path([('M',(-28,hy-1)),('C',(-32,hy-43,21,hy-48,28,hy-11)),('C',(32,hy+9,26,hy+30,17,hy+37)),('L',(-28,hy+34)),('C',(-35,hy+21,-31,hy+8,-28,hy-1))],hair)
 oval(c,2,hy+1,21,29,skin);oval(c,-17,hy+7,5,7,skin)
 path([('M',(-25,hy+1)),('C',(-22,hy-35,15,hy-40,27,hy-12)),('C',(12,hy-16,7,hy-13,0,hy-4)),('C',(-8,hy+4,-16,hy+10,-20,hy+22)),('L',(-25,hy+28))],hair)
 # Lids and pupils are restrained; face never rotates independently of body.
 blink=(t+list(cast).index(who)*1.27)%6.3<.12
 for ex in [-1,14]:
  stroke(c,[(ex-3,hy+1),(ex+3,hy+1)],ink,1.3)
  if not blink:oval(c,ex+1,hy+3,1.5,2.2,ink)
 stroke(c,[(-5,hy-7),(2,hy-8+(2 if mood=='sad' else 0))],hair,1.6)
 stroke(c,[(10,hy-8),(17,hy-7)],hair,1.5)
 stroke(c,[(9,hy+7),(11,hy+13),(8,hy+14)],'#bb806c',1)
 # A shallow, anatomically quiet mouth instead of a zigzag smile.
 c.set_line_width(1.5);col(c,'#9b615f');c.move_to(2,hy+22 if mood=='sad' else hy+21);c.curve_to(6,hy+18 if mood=='sad' else hy+25 if mood=='smile' else hy+22,11,hy+18 if mood=='sad' else hy+24,15,hy+22 if mood=='sad' else hy+20);c.stroke()
 oval(c,-5,hy+14,5,2.5,'#cb8b80',.25)
 if who=='ava':box(c,-12,top-6,25,7,'#6da6a0',3)
 c.restore()


def draw_character(context, x, floor, scale, time, *, cast, who, action='stand', mood='neutral', facing=1):
    validate_action(action)
    character(context,x,floor,scale,time,who,mood,seated=action=='sit',facing=facing,umbrella=action=='hold-umbrella',cast=cast)
