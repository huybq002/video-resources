"""Small Cairo drawing primitives shared by music-video illustrations."""
import cairo, math
def col(c,h,a=1):c.set_source_rgba(*(int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)),a)
def box(c,x,y,w,h,hue,r=0):
 if w<=0 or h<=0:return
 col(c,hue);c.new_path()
 if r:
  r=min(r,w/2,h/2);c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,math.pi*1.5);c.close_path()
 else:c.rectangle(x,y,w,h)
 c.fill()
def oval(c,x,y,rx,ry,hue,a=1):
 c.save();c.translate(x,y);c.scale(max(rx,.001),max(ry,.001));col(c,hue,a);c.arc(0,0,1,0,math.tau);c.fill();c.restore()
def stroke(c,points,hue,width=2,a=1):
 col(c,hue,a);c.new_path();c.set_line_width(width);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.move_to(*points[0])
 for p in points[1:]:c.line_to(*p)
 c.stroke()
def polygon(c,pts,hue,a=1):
 col(c,hue,a);c.new_path();c.move_to(*pts[0])
 for p in pts[1:]:c.line_to(*p)
 c.close_path();c.fill()
def label(c,txt,x,y,size,hue='#f7edda',bold=False):
 c.select_font_face('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL);c.set_font_size(size);col(c,hue);c.move_to(x,y);c.show_text(txt)
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def mix(a,b,t):return a+(b-a)*t
