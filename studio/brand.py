import sys;sys.argv=["x"]
import draw as D
from draw import *
D.blink=lambda *_:1
SKY=(.16,.60,1)
# ---------- profile picture
s=C.ImageSurface(C.FORMAT_RGB24,1600,1600);c=C.Context(s);c.scale(2,2)
g=C.RadialGradient(400,430,40,400,430,560);g.add_color_stop_rgb(0,1,.93,.50);g.add_color_stop_rgb(1,1,.72,.13);c.set_source(g);c.paint()
for i in range(16):
    a=i*PI/8+.1;c.move_to(400,440);c.line_to(400+900*math.cos(a-.1),440+900*S(a-.1));c.line_to(400+900*math.cos(a+.1),440+900*S(a+.1));c.close_path();c.set_source_rgba(1,1,1,.20);c.fill()
g=C.RadialGradient(400,520,120,400,520,400);g.add_color_stop_rgba(0,1,1,1,.55);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.paint()
c.save();c.translate(400,850);c.scale(2.22,2.22);plip(c,0,0,0,SKY,0.02,0,(0,0),"open",1.75,0);c.restore()
s.write_to_png("p.png")
# ---------- banner 2560x1440, safe area x507-2053, y508-931
BW,BH=2560,1440
s=C.ImageSurface(C.FORMAT_RGB24,BW,BH);c=C.Context(s)
lin(c,0,950,(.27,.66,.98),(.83,.95,1));c.paint()
for i,col in enumerate([RED,ORG,YEL,GRN,BLU,PUR]):
    c.set_line_width(47);c.set_source_rgba(*lt(col,.25),.9);c.arc(1280,1330,1130-46*i,PI,2*PI);c.stroke()
c.save();c.translate(300,640);c.scale(1.15,1.15)
for i in range(10): c.rotate(PI/5);c.set_line_width(20);c.set_line_cap(1);c.set_source_rgb(*YEL);c.move_to(0,-122);c.line_to(0,-156);c.stroke()
c.arc(0,0,102,0,2*PI);shade(c,YEL,0,0,102);c.fill();face(c,0,-8,.62,1,2.4);c.restore()
for x,y,k in[(150,250,1.6),(700,190,1.2),(1330,330,1),(1900,170,1.7),(2380,330,1.2),(2230,590,1.1),(75,800,.8)]: cloud(c,x,y,k,1)
def h2(pts,a,b,y0):
    c.move_to(-20,BH);c.line_to(-20,pts[0]);x=-20;st=(BW+40)/(len(pts)-1)
    for i in range(len(pts)-1): c.curve_to(x+st/2,pts[i],x+st/2,pts[i+1],x+st,pts[i+1]);x+=st
    c.line_to(BW+20,BH);c.close_path();lin(c,y0,y0+520,a,b);c.fill()
h2([820,755,815,770,825,760,815],(.52,.82,.50),(.40,.72,.42),750)
h2([880,858,872,862,874,858,880],(.62,.88,.47),(.30,.66,.34),855)
el(c,2300,985,250,78,(.25,.58,.35));el(c,2300,979,238,69,(.35,.72,.98))
D.W=2560;whale(c,2300,975,1,1.0,"open");D.W=1080
R=random.Random(4)
for i in range(26):
    x,y=R.uniform(30,2530),R.uniform(985,1420)
    if not(2030<x<2560 and y<1130): flower(c,x,y,1,20+i,i)
for i,x in enumerate((60,450,2010)): flower(c,x,920,1,22+i,i)
def at(x,y,k,fn): c.save();c.translate(x,y);c.scale(k,k);fn();c.restore()
at(612,915,.98,lambda:berry(c,0,0,0,1,0,"open",-.05))
at(822,926,1.04,lambda:plip(c,0,0,0,SKY,.02,0,(.3,0),"joy" if 0 else "open",1.75,.05))
at(1748,912,.98,lambda:duck(c,0,0,0,1,0,.6,0,.3))
at(1950,928,.98,lambda:frog(c,0,0,0,1,0,"open"))
R6=[RED,ORG,YEL,GRN,BLU,PUR]
c.save();c.translate(1312-540,0);word(c,"Plip &",50.35,0,99,R6,166,672);word(c,"Friends",50.35,0,99,[GRN,BLU,PUR,RED,ORG,YEL],166,846);c.restore()
s.write_to_png("b.png")
