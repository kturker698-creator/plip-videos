# Episode 9: Plip drives the sleepy train (bedtime, winter night). Reusable: engine(), wagon(), sheep() (steam puff sheep), pillow(), quilt(), teddy(),
# lamp(), snowtree(), hut(), cam() (key framed side scrolling camera), aurora().
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,wheel,at
from ep2 import cap,zz
SKY=(.16,.60,1);RY=1500;INK=(.16,.12,.25);GOLD=(1,.82,.36);TEAL=(.13,.60,.66);CORAL=(.98,.48,.44);SNOW=(.86,.91,1);LAV=(.70,.62,.96);MINT=(.55,.86,.74);PINK=(1,.70,.78);CREAM=(1,.95,.84);BROWN=(.72,.50,.34)
BASE=D.blink;SHUT=lambda t,ph:.1;SHD=D.shadow;NOS=lambda *a:None
FY=RY-96;WX=lambda i:470+330*i+150
S1,S2,S3=5.6,11.6,17.6;GN=[26.7,28.6,30.5];END=33.4;PS=36.0
LEG=[(3.2,S1,0,-1400),(9.2,S2,-1400,-2900),(15.2,S3,-2900,-4400),(21.4,END,-4400,-8300)]
def ease(u,a=.2):                                             # soft start, steady middle, soft stop
    v=1/(1-a);return v*u*u/(2*a) if u<a else (1-v*(1-u)**2/(2*a) if u>1-a else v*(u-a/2))
def X(t):
    x=0
    for a,b,p,q in LEG:
        if t>=a:x=lerp(p,q,ease(P(t,a,b)))
    return x
def key(t,K):
    if t<=K[0][0]:return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<b[0]: u=sm(P(t,a[0],b[0]));return [lerp(p,q,u) for p,q in zip(a[1:],b[1:])]
    return K[-1][1:]
CAM=[(0,330,1.02),(3.4,330,1.02),(4.6,500,.84),(5.3,560,1.0),(6.0,WX(0)-40,1.27),(9.1,WX(0)-40,1.27),(10.2,650,.82),(11.0,800,.95),(11.8,WX(1)-20,1.27),(15.1,WX(1)-20,1.27),(16.2,800,.76),(17.0,1050,.95),(17.8,WX(2)-20,1.22),(21.3,WX(2)-20,1.22),
 (22.8,712,.715),(25.9,712,.715),(26.8,WX(0),1.42),(28.1,WX(0),1.42),(28.7,WX(1),1.42),(30.0,WX(1),1.42),(30.6,WX(2),1.36),(31.9,WX(2),1.36),(33.2,712,.715),(34.3,712,.715),(35.3,226,1.40),(37.9,226,1.40),(39.4,712,.715)]
def cam(t): return key(t,CAM)
def glow(c,x,y,r,col,a):
    if a<=0:return
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,2*PI);c.fill()
def sheep(c,x,y,s,t,k=1,asleep=False,a=1):                     # k 0 = steam puff, 1 = sheep
    def f():
        w=3*S(t*3)
        if a<1:c.push_group()
        if k>0:
            for d in(-44,-18,22,46): line(c,[(d,30),(d,30+34*k)],15,(.42,.36,.58))
        for dx,dy,r in((-58,4,38),(-26,-28,46),(24,-32,48),(62,0,40),(-28,26,38),(26,28,40),(0,0,56)): el(c,dx,dy+w*.3,r,r,(.80,.84,.98))
        for dx,dy,r in((-56,0,34),(-26,-32,42),(24,-36,44),(60,-4,36),(0,-6,54),(-24,18,34),(26,20,34)): el(c,dx,dy+w*.3,r,r,(.97,.98,1))
        if k>0:
            D.blink=SHUT if asleep else BASE
            c.save();c.translate(-62,-14);c.scale(back(k),back(k))
            for d in(-1,1): el(c,d*42,-6,20,11,(.99,.80,.76),1,d*.45)
            c.save();c.scale(38,34);c.arc(0,0,1,0,2*PI);c.restore();shade(c,(1,.87,.82),0,0,38);c.fill()
            for q,e in((-20,-24),(0,-32),(20,-24)): el(c,q,e,17,15,(.97,.98,1))
            face(c,0,2,.42,t,.8,(0,0),"smile",(1,.55,.6));c.restore();D.blink=BASE
        if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
    at(c,x,y,s,f)
def lamp(c,x,y,on,s=1):
    glow(c,x,y,190*s,(1,.80,.40),.55*on)
    rr(c,x-17*s,y-22*s,34*s,44*s,12*s);c.set_source_rgb(*mix((.42,.42,.62),(1,.90,.55),on));c.fill()
    line(c,[(x-15*s,y-25*s),(x+15*s,y-25*s)],9*s,INK);line(c,[(x-15*s,y+24*s),(x+15*s,y+24*s)],9*s,INK)
def pillow(c,x,y,s=1,sq=0,rot=0):
    def f():
        c.scale(1+sq,1-sq);c.translate(0,-34)
        c.move_to(-96,-34);c.curve_to(-50,-22,50,-22,96,-34);c.curve_to(84,-10,84,10,96,34);c.curve_to(50,24,-50,24,-96,34);c.curve_to(-84,10,-84,-10,-96,-34);c.close_path()
        c.set_line_join(1);c.set_line_width(16);c.set_source_rgb(*PINK);c.stroke_preserve();shade(c,(1,.90,.93),0,0,90);c.fill()
        for a,b in((-52,-4),(0,4),(52,-4)):
            c.save();c.translate(a,b);c.scale(.75,.75);c.move_to(0,14);c.curve_to(-26,-4,-14,-20,0,-8);c.curve_to(14,-20,26,-4,0,14);c.close_path();c.set_source_rgb(1,.50,.60);c.fill();c.restore()
    at(c,x,y,s,f,rot)
def quilt(c,x,top,w,h,cols,t,lump=0,rot=0):                      # patchwork, top edge wavy; top centre at (x,top)
    c.save();c.translate(x,top);c.rotate(rot)
    def path():
        c.new_path();c.move_to(-w/2,h);c.line_to(-w/2,18);c.curve_to(-w/2,0,-w*.34,-lump,0,-lump);c.curve_to(w*.34,-lump,w/2,0,w/2,18);c.line_to(w/2,h)
        for i in range(6): a=w/2-w*(i+.5)/6;c.curve_to(a+w/20,h+16,a-w/20,h+16,w/2-w*(i+1)/6,h)
        c.close_path()
    path();c.save();c.clip();n=6
    for i in range(n):
        for j in range(8):
            u=w/n;px=-w/2+i*u;py=-lump+j*u;c.rectangle(px,py,u+1,u+1);c.set_source_rgb(*cols[(i+2*j)%len(cols)]);c.fill()
            if (i+j)%2: el(c,px+u/2,py+u/2,u*.16,u*.16,(1,1,1),.75)
    c.restore();path();c.set_line_width(7);c.set_source_rgba(1,1,1,.85);c.stroke();c.restore()
def teddy(c,x,y,s,t,sq=0,asleep=False,rot=0):
    def f():
        c.scale(1+sq,1-sq)
        for d in(-1,1): el(c,d*52,-18,34,24,dk(BROWN,.10));el(c,d*58,-16,18,14,(.93,.76,.58))
        c.save();c.translate(0,-72);c.scale(74,68);c.arc(0,0,1,0,2*PI);c.restore();shade(c,BROWN,0,-72,74);c.fill();el(c,0,-62,42,42,(.93,.76,.58))
        for d in(-1,1): el(c,d*70,-88,20,38,dk(BROWN,.08),1,-d*.5)
        for d in(-1,1): el(c,d*56,-222,28,28,dk(BROWN,.08));el(c,d*56,-222,15,15,(.93,.76,.58))
        c.save();c.translate(0,-172);c.scale(80,68);c.arc(0,0,1,0,2*PI);c.restore();shade(c,BROWN,0,-172,80);c.fill()
        el(c,0,-150,36,26,(.95,.80,.62))
        for d in(-1,1): line(c,[(d*30-9,-180),(d*30,-174),(d*30+9,-180)] if asleep else [(d*30,-181),(d*30,-179)],6 if asleep else 17,INK)
        el(c,0,-162,11,8,INK);c.set_line_width(5);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(0,-152,12,PI*.15,PI*.85);c.stroke()
        for d in(-1,1): c.move_to(0,-108);c.curve_to(d*20,-134,d*46,-128,d*40,-108);c.curve_to(d*46,-88,d*20,-84,0,-108);c.close_path();c.set_source_rgb(*CORAL);c.fill()
        el(c,0,-108,9,9,dk(CORAL,.15))
    at(c,x,y,s,f,rot)
def snowtree(c,x,y,s,t,far=0):
    G1=mix((.16,.44,.46),(.24,.32,.58),far);SN=mix((.90,.95,1),(.50,.56,.82),far)
    def f():
        c.rectangle(-13,-40,26,44);c.set_source_rgb(*mix((.42,.30,.34),(.26,.26,.46),far));c.fill()
        for i,(w,y0,h) in enumerate(((104,-30,120),(84,-105,110),(60,-180,100))):
            c.move_to(-w,y0);c.curve_to(-w*.4,y0+16,w*.4,y0+16,w,y0);c.line_to(0,y0-h);c.close_path();c.set_line_join(1);c.set_line_width(14);c.set_source_rgb(*lt(G1,.05*i));c.stroke_preserve();c.fill()
            c.move_to(-w*.52,y0-h*.50);c.curve_to(-w*.25,y0-h*.30,-w*.12,y0-h*.52,0,y0-h*.36);c.curve_to(w*.14,y0-h*.52,w*.28,y0-h*.30,w*.52,y0-h*.50);c.line_to(0,y0-h-4);c.close_path();c.set_line_width(8);c.set_source_rgb(*SN);c.stroke_preserve();c.fill()
    at(c,x,y,s,f)
def hut(c,x,y,s,col,far=0):
    def f():
        rr(c,-70,-90,140,94,8);c.set_source_rgb(*mix(col,(.30,.32,.60),far));c.fill()
        glow(c,-28,-46,60,(1,.8,.4),.5);glow(c,30,-46,60,(1,.8,.4),.5)
        for d in(-30,30): rr(c,d-17,-66,34,36,6);c.set_source_rgb(1,.86,.48);c.fill()
        c.rectangle(34,-172,24,50);c.set_source_rgb(*mix(col,(.24,.26,.52),.6));c.fill()
        c.move_to(-98,-82);c.line_to(0,-166);c.line_to(98,-82);c.close_path();c.set_line_join(1);c.set_line_width(20);c.set_source_rgb(*mix((.95,.97,1),(.58,.64,.90),far));c.stroke_preserve();c.fill()
    at(c,x,y,s,f)
def aurora(c,t,a=1):
    for j,(col,y0,h) in enumerate((((.35,.95,.75),500,330),((.70,.55,1),640,300),((.40,.80,1),410,260))):
        for i in range(78):
            x=i*14-4;y=y0+60*S(x*.0052+t*.22+j*1.9)+26*S(x*.013-t*.3+j);b=(.19+.12*S(x*.009+t*.5+j*2))*a
            g=C.LinearGradient(0,y-h,0,y+40);g.add_color_stop_rgba(0,*col,0);g.add_color_stop_rgba(.8,*col,b);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.rectangle(x,y-h,14,h+40);c.fill()
def moon(c,x,y,t,slp):
    glow(c,x,y,270,(1,.95,.75),.35);c.save();c.translate(x,y);c.rotate(.10*S(t*.8)-.12)
    c.push_group();c.new_path();c.arc(0,0,112,0,2*PI);shade(c,(1,.93,.66),0,0,112);c.fill()
    c.set_operator(C.OPERATOR_DEST_OUT);c.arc(78,-26,90,0,2*PI);c.set_source_rgb(0,0,0);c.fill();c.pop_group_to_source();c.paint()
    line(c,[(-66,-10),(-55,-3),(-44,-10)] if slp else [(-55,-10),(-55,-8)],7 if slp else 17,INK);el(c,-74,18,14,9,(1,.55,.5),.6)
    c.set_line_width(6);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(-40,26,13,PI*.2,PI*.95);c.stroke();c.restore()
rn=random.Random(9)
DOTS=[(rn.uniform(0,W),rn.uniform(0,1050),rn.uniform(1.6,4.4),rn.uniform(0,6)) for _ in range(85)]
FLK=[(rn.uniform(0,W+80),rn.uniform(0,H),rn.uniform(4,10),rn.uniform(45,95),rn.uniform(0,6)) for _ in range(60)]
FEA=[(rn.uniform(-1,1),rn.uniform(.5,1),rn.uniform(0,6)) for _ in range(16)]
def tiles(cx,f,step,lo=-150,hi=1230):                         # i, screen x, rng
    i=math.floor((lo+cx*f)/step)
    while i*step-cx*f<hi+step:
        r=random.Random(i*77+step);yield i,i*step-cx*f+r.uniform(-.2,.2)*step,r
        i+=1
def bgd(c,cx,z,t):
    lin(c,0,1500,(.07,.08,.28),(.44,.40,.74));c.paint()
    for x,y,r,p in DOTS: el(c,x,y,r,r,(1,1,.92),.45+.35*S(t*1.6+p))
    aurora(c,t);moon(c,900,176,t,t>PS+.8)
    zz_=1+(z-1)*.25
    def lay(f): c.save();c.translate(540,RY);c.scale(zz_,zz_);c.translate(-540,-RY);f();c.restore()
    def mount():
        for i,x,r in tiles(cx,.06,330,-500,1500):
            h=r.uniform(330,520);w=330;c.move_to(x-w,1330);c.line_to(x-26,1330-h);c.curve_to(x-10,1330-h-18,x+10,1330-h-18,x+26,1330-h);c.line_to(x+w,1330);c.close_path();lin(c,1330-h,1330,(.36,.38,.72),(.40,.40,.74));c.fill()
            q=.3;c.move_to(x-26-(w-26)*q,1330-h+h*q);c.line_to(x-26,1330-h);c.curve_to(x-10,1330-h-18,x+10,1330-h-18,x+26,1330-h);c.line_to(x+26+(w-26)*q,1330-h+h*q)
            c.line_to(x+60,1330-h+h*q-34);c.line_to(x+14,1330-h+h*q+16);c.line_to(x-40,1330-h+h*q-30);c.close_path();c.set_source_rgb(.80,.84,1);c.fill()
    lay(mount)
    def wave(y0,amp,fr,f,a,b):
        c.move_to(-400,2200)
        for x in range(-400,1500,30): u=x+cx*f;c.line_to(x,y0+amp*S(u*fr)+amp*.5*S(u*fr*2.3+1))
        c.line_to(1500,2200);c.close_path();lin(c,y0-amp,y0+260,a,b);c.fill()
    hy=lambda x,y0,amp,fr,f:y0+amp*S((x+cx*f)*fr)+amp*.5*S((x+cx*f)*fr*2.3+1)
    def far():
        wave(1235,34,.0050,.16,(.52,.56,.86),(.46,.50,.82))
        for i,x,r in tiles(cx,.16,190,-400,1450):
            if r.random()<.35: hut(c,x,hy(x,1235,34,.005,.16)+22,.62,r.choice([(.80,.42,.44),(.90,.62,.36),(.46,.58,.86)]),.35)
            else: snowtree(c,x,hy(x,1235,34,.005,.16)+20,r.uniform(.45,.66),t,.75)
    lay(far)
    def mid():
        wave(1345,24,.0044,.45,(.70,.76,.98),(.62,.68,.95))
        for i,x,r in tiles(cx,.45,300,-400,1450): snowtree(c,x,hy(x,1345,24,.0044,.45)+24,r.uniform(.85,1.2),t,.28)
    lay(mid)
LC=X(24.7)+712;LK=(LC-860,LC+760)                          # lake
def ground(c,x0,x1,t):
    lin(c,RY-60,RY+520,(.84,.89,1),(.56,.62,.92));c.rectangle(x0,RY-52,x1-x0,1500);c.fill()
    a,b=LK
    if b>x0-200 and a<x1+200:
        c.save();c.move_to(a,RY-60);c.curve_to(a+60,RY+30,a-90,RY+100,a-40,RY+230);c.curve_to(a+20,RY+380,a-120,RY+600,a-120,RY+1500);c.line_to(b+120,RY+1500);c.curve_to(b+120,RY+600,b-20,RY+380,b+40,RY+230);c.curve_to(b+90,RY+100,b-60,RY+30,b,RY-60);c.close_path()
        lin(c,RY-60,RY+560,(.26,.42,.80),(.13,.20,.52));c.fill_preserve();c.clip()
        for i in range(26): q=random.Random(i);u=a+q.uniform(0,b-a);v=RY+150+q.uniform(0,420);line(c,[(u-40+14*S(t+i),v),(u+40+14*S(t+i),v)],6,(.45,.62,.95))
        n=8;u=(b-a)/n                                           # stone bridge
        c.rectangle(a-200,RY+8,b-a+400,120);
        for i in range(n): c.new_sub_path();c.arc_negative(a+u*(i+.5),RY+130,u*.38,0,-PI);c.close_path()
        c.set_fill_rule(1);lin(c,RY,RY+130,(.66,.62,.84),(.48,.45,.72));c.fill();c.set_fill_rule(0)
        line(c,[(a-60,RY+18),(b+60,RY+18)],20,(.90,.94,1));c.restore()
    i=math.floor(x0/62)
    while i*62<x1: rr(c,i*62,RY+2,36,16,6);c.set_source_rgb(.50,.38,.44);c.fill();i+=1
    line(c,[(x0,RY+1),(x1,RY+1)],10,(.40,.42,.62));line(c,[(x0,RY-2),(x1,RY-2)],4,(.78,.82,.96))
def fore(c,cx,x0,x1,t):
    i=math.floor(x0/420)
    while i*420<x1+300:
        r=random.Random(i*13+5);x=i*420+r.uniform(-90,90)
        if not LK[0]-170<x<LK[1]+170:
            if r.random()<.55: snowtree(c,x,RY+300+r.uniform(-20,60),r.uniform(.8,1.0),t)
            else:
                y=RY+250+r.uniform(0,90);el(c,x,y+26,110,26,(.48,.54,.86),.35)
                for dx,dy,q in((-50,0,44),(0,-22,56),(52,0,46)): el(c,x+dx,y+dy,q,q*.8,(.93,.96,1))
                el(c,x,y+20,110,26,(.93,.96,1))
        i+=1
def platform(c,x,t,w=360):
    y=RY-196;box(c,x-w/2,y,w,190,14,(.62,.46,.56));line(c,[(x-w/2+4,y+2),(x+w/2-4,y+2)],30,(.95,.97,1))
    y-=6
    for d in(-1,1): line(c,[(x+d*(w/2-16),y),(x+d*(w/2-16),y-330)],13,(.32,.30,.50));el(c,x+d*(w/2-16),y-334,14,12,(.95,.97,1))
    gy=lambda u:y-322+76*4*u*(1-u);xx=lambda u:x-w/2+16+(w-32)*u
    line(c,[(xx(q/20),gy(q/20)) for q in range(21)],5,(.32,.30,.50))
    for q in range(8): u=(q+.5)/8;cc=(GOLD,CORAL,MINT,LAV)[q%4];glow(c,xx(u),gy(u)+14,50,cc,.45+.12*S(t*2+q));el(c,xx(u),gy(u)+14,11,14,lt(cc,.35))
def dream(c,x,t):                                              # Dream Station, x = centre
    y=RY-150;box(c,x-920,y,1560,150,14,(.56,.46,.66));line(c,[(x-916,y+2),(x+636,y+2)],30,(.95,.97,1))
    box(c,x-330,y-400,660,398,20,(.46,.44,.78))
    for d in(-215,0,215):
        glow(c,x+d,y-250,170,(1,.8,.4),.4);c.new_path();c.arc(x+d,y-280,56,PI,2*PI);c.line_to(x+d+56,y-160);c.line_to(x+d-56,y-160);c.close_path();c.set_source_rgb(1,.86,.50);c.fill_preserve();c.set_line_width(12);c.set_source_rgb(.92,.94,1);c.stroke();line(c,[(x+d,y-334),(x+d,y-160)],8,(.92,.94,1))
    c.move_to(x-400,y-392);c.line_to(x-250,y-560);c.line_to(x+250,y-560);c.line_to(x+400,y-392);c.close_path();c.set_line_join(1);c.set_line_width(34);c.set_source_rgb(.93,.96,1);c.stroke_preserve();c.fill()
    rr(c,x-290,y-520,580,96,30);c.set_source_rgb(*GOLD);c.fill();rr(c,x-280,y-510,560,76,24);c.set_source_rgb(.30,.26,.58);c.fill()
    c.select_font_face(FONT,0,1);c.set_font_size(58);s="DREAM STATION";w=c.text_extents(s)[4];c.move_to(x-w/2,y-452);c.set_source_rgb(1,.95,.75);c.show_text(s)
    for d in(-870,480): line(c,[(x+d,y),(x+d,y-300)],14,(.32,.30,.50));lamp(c,x+d,y-320,1,1.3)
def engine(c,x,t,a,plipfn,puff=0,hl=1):
    b=3*S(X(t)/70);el(c,x+215,RY+8,240,16,(.1,.1,.3),.25);c.save();c.translate(x,b)
    glow(c,-6,RY-160,230,(1,.88,.5),.55*hl)
    y=RY
    box(c,30,y-116,400,60,18,(.32,.30,.56))                      # frame
    c.rectangle(236,y-350,180,240);c.set_source_rgb(.24,.24,.46);c.fill();plipfn()
    box(c,222,y-196,208,112,18,CORAL)                             # cab wall
    for q in(232,420): line(c,[(q,y-190),(q,y-372)],16,dk(CORAL,.12))
    c.move_to(196,y-372);c.curve_to(230,y-428,422,y-428,456,y-372);c.close_path();c.set_line_join(1);c.set_line_width(20);c.set_source_rgb(*dk(TEAL,.12));c.stroke_preserve();c.fill()
    c.move_to(204,y-392);c.curve_to(236,y-440,416,y-440,448,y-392);c.curve_to(410,y-404,380,y-388,340,y-400);c.curve_to(300,y-388,250,y-404,204,y-392);c.close_path();c.set_source_rgb(.95,.97,1);c.fill()
    s=1+.05*puff;c.move_to(74,y-216);c.line_to(66-6*puff,y-318*s);c.line_to(134+6*puff,y-318*s);c.line_to(126,y-216);c.close_path();shade(c,CORAL,100,y-270,60);c.fill();rr(c,54,y-336*s,92,28,14);c.set_source_rgb(*GOLD);c.fill()
    rr(c,18,y-228,240,128,60);lin(c,y-228,y-100,lt(TEAL,.35),dk(TEAL,.16));c.fill()  # boiler
    for q in(66,206): line(c,[(q,y-226),(q,y-103)],12,GOLD,0)
    el(c,176,y-228,24,20,GOLD);el(c,18,y-164,17,46,dk(TEAL,.25));el(c,4,y-164,20,27,GOLD);el(c,0,y-164,14,20,mix((.5,.5,.7),(1,.97,.75),hl))
    c.move_to(272,y-150);c.save();c.translate(326,y-138);n=5;c.new_path()
    for i in range(10): q=-PI/2+i*PI/5;r=30 if i%2==0 else 17;(c.line_to if i else c.move_to)(r*math.cos(q),r*S(q))
    c.close_path();c.set_line_width(9);c.set_line_join(1);c.set_source_rgb(*GOLD);c.stroke_preserve();c.fill();c.restore()
    c.translate(0,-b)
    for q,r in((82,40),(184,40),(332,58)): wheel(c,q,y-r-4,r,a/r)
    k=a/40;c.save();line(c,[(82+20*math.cos(k),y-44+20*S(k)),(184+20*math.cos(k),y-44+20*S(k))],13,(.84,.87,.95));c.restore()
    line(c,[(430,y-76),(482,y-76)],14,(.30,.30,.50));c.restore()
def wagon(c,x,i,t,col,inside,over,on,sq=0):                      # x = left edge; 300 wide
    b=3*S(X(t)/70+i+1);el(c,x+150,RY+8,150,14,(.1,.1,.3),.25)
    c.save();c.translate(x+150,RY-60);c.scale(1+sq*.5,1-sq);c.translate(-150,-(RY-60)+b);y=RY
    rr(c,238,y-250,54,170,26);c.set_source_rgb(*dk(col,.14));c.fill();rr(c,6,y-196,40,120,20);c.fill()   # bed ends
    line(c,[(282,y-120),(282,y-352)],12,(.32,.30,.50));line(c,[(282,y-352),(250,y-352)],10,(.32,.30,.50));lamp(c,250,y-318,on)
    rr(c,26,y-140,240,50,22);c.set_source_rgb(.97,.97,1);c.fill()
    c.save();c.translate(150,FY);inside();c.restore()
    box(c,4,y-132,292,74,24,col);line(c,[(26,y-112),(274,y-112)],8,lt(col,.5))
    for q in(66,118,182,234): el(c,q,y-84,7,7,lt(col,.6))
    c.save();c.translate(150,FY);over();c.restore()
    c.translate(0,-b)
    for q in(70,230): wheel(c,q,y-36,32,X(t)/32)
    if i<2: line(c,[(296,y-76),(336,y-76)],14,(.30,.30,.50))
    c.restore()
def fr(c,n,x,y,k,t,h=0,sq=0,m="smile",slp=False,rot=0,q=0,flap=0,shd=False):
    D.blink=SHUT if slp else BASE;D.shadow=SHD if shd else NOS
    if slp: sq+=.03*S(t*2)
    def f():
        if n=="berry": berry(c,0,0,h/k,t,sq,m)
        elif n=="duck": duck(c,0,0,h/k,t,sq,q,0,flap)
        else: frog(c,0,0,h/k,t,sq,"open" if m in("open","o") else "smile",0,1 if shd else .999)
    at(c,x,y,k,f,rot);D.blink=BASE;D.shadow=SHD
Q1=[PINK,(1,.55,.62),CREAM];Q2=[LAV,(.50,.70,1),CREAM,MINT];Q3=[MINT,(.98,.80,.42),(.42,.74,.60)]
WC=[(.98,.72,.28),(.56,.50,.92),(.36,.72,.58)]
def yawn(t,g): return .15<t-g<.95
def arc(t,a,d,p,q,h):
    u=P(t,a,a+d);return lerp(p[0],q[0],u),lerp(p[1],q[1],u)-4*h*u*(1-u)
PF=-196+96                                                      # platform top relative to FY
def crew(c,i,t,layer):                                         # layer: "plat" on platform / flying, "in", "over"; origin = wagon centre, FY
    if i==0:
        g=GN[0];slp=t>g+.95;a=S1;land=a+2.0
        psq=squash(t,a+1.05,.3)+squash(t,land,.45)+squash(t,land+.62,.2)+(.12 if t>land else 0)
        if layer=="plat":
            if t<a+.45: pillow(c,-140,PF,.95)
            elif t<a+1.05: x,y=arc(t,a+.45,.6,(-140,PF),(0,0),110);pillow(c,x,y,.95,0,-2*PI*sm(P(t,a+.45,a+1.05)))
            if t<land-.65: fr(c,"berry",16,PF,.84,t,(abs(S(t*6))*22 if t<a+.4 else 0),squash(t,a+.4,.1),"open",shd=True)
            elif t<land: x,y=arc(t,land-.65,.65,(16,PF),(0,-46),190);fr(c,"berry",x,y,.84,t,0,-.08,"open",rot=.2*S(8*t))
        if layer=="in":
            if t>=a+1.05: pillow(c,0,2,.98,psq*.8)
            if t>=land:
                h=jump(t,land+.12,.5,90)+jump(t,land+.72,.34,34);fr(c,"berry",0,-44+18*max(0,psq),.84,t,h,squash(t,land,.25)+squash(t,land+.62,.15),"o" if yawn(t,g) else("open" if t<S1+3.4 or g-.6<t<g+.95 else "smile"),slp,rot=-.13*sm(P(t,g+.9,g+1.5)))
            d=t-land
            if 0<d<2.2:
                for vx,vy,p in FEA: el(c,vx*170*(1-math.exp(-3*d))+16*S(3*t+p),-70-210*vy*(1-math.exp(-4*d))+80*d*d*.5,15,6,(1,1,1),.95*(1-P(d,1.4,2.2)),S(t*3+p))
        if layer=="over":
            k=sm(P(t,g+.5,g+1.2))
            if k>0: quilt(c,0,lerp(20,-52,k),236,lerp(20,92,k),Q1,t,10+3*S(t*2))
    if i==1:
        g=GN[1];slp=t>g+.95;a=S2;cov=a+2.1;popt=a+2.75
        if layer=="plat":
            if t<a+.4: fr(c,"duck",24,PF,.80,t,abs(S(t*6+1))*18,0,"open",shd=True,flap=.3*abs(S(t*8)))
            elif t<a+1.05: x,y=arc(t,a+.4,.65,(24,PF),(0,-6),170);fr(c,"duck",x,y,.80,t,0,-.08,flap=.8*abs(S(t*18)))
            if t<a+1.0: quilt(c,-140,PF-64,116,56,Q2,t,8)
        if layer=="in" and t>=a+1.05:
            hid=cov<=t<popt;s=squash(t,a+1.05,.2)+squash(t,popt,.25)
            if not hid: fr(c,"duck",6,-6-lerp(60,0,P(t,popt,popt+.01))*(t>=popt)*0,.80,t,jump(t,popt,.4,40),s,slp=slp,q=.9 if yawn(t,g) else max([S(PI*P(t,v,v+.26)) for v in(popt+.1,popt+.42)]),flap=0)
        if layer=="over":
            if a+1.0<=t<cov:                                    # blanket whirls up and floats down
                u=P(t,a+1.0,a+1.45);v=sm(P(t,a+1.45,cov))
                if u<1: x,y=lerp(-140,10,u),lerp(PF-64,-430,back(u));w=lerp(104,250,u)
                else: x,y=10+46*S(9*(t-a-1.45))*(1-v),lerp(-430,-216,v);w=250
                quilt(c,x,y,w,lerp(56,120,u) if u<1 else lerp(120,250,v),Q2,t,26,.18*S(9*(t-a-1.45))*(1-v)*(u>=1))
            elif cov<=t<popt: j=P(t,cov,popt);quilt(c,6+5*S(t*34)*j,-206-10*abs(S(t*17))*j,250,240,Q2,t,30)
            elif t>=popt: k=sm(P(t,popt,popt+.22));quilt(c,2,lerp(-206,-62,k),lerp(250,240,k),lerp(240,102,k),Q2,t,lerp(30,12,k)+(3*S(t*2) if slp else 0))
    if i==2:
        g=GN[2];slp=t>g+.95;a=S3;tl=a+2.0;fl=a+2.75;TS=1.02;top=-238*TS+4
        ts=squash(t,tl,.22)+squash(t,fl,.2)
        if layer=="plat":
            if t<a+1.35: teddy(c,-136,PF,.86,t,.02*S(t*3))
            elif t<tl: x,y=arc(t,a+1.35,.65,(-136,PF),(0,0),190);teddy(c,x,y,lerp(.86,TS,P(t,a+1.35,tl)),t,-.06,rot=.3*S(PI*P(t,a+1.35,tl)))
            if t<a+.4: fr(c,"frog",22,PF,.80,t,abs(S(t*6+2))*22,0,"open",shd=True)
            elif t<a+1.05: x,y=arc(t,a+.4,.65,(22,PF),(0,0),180);fr(c,"frog",x,y,.80,t,0,-.1,"open")
        if layer=="in":
            if a+1.05<=t<tl: fr(c,"frog",0,0,.80,t,0,squash(t,a+1.05,.2)+.25*P(t,tl-.12,tl),"open" if t>a+1.4 else "smile")
            if t>=tl:
                teddy(c,0,0,TS,t,ts+(.015*S(t*2) if slp else 0),slp)
                if t<fl: x,y=arc(t,tl,.75,(0,-60),(0,top),190);fr(c,"frog",x,y,.80,t,0,-.1,"open",rot=2*PI*sm(P(t,tl+.05,fl-.05))*0)
                else: fr(c,"frog",0,top*(1-ts)+2,.80,t,0,squash(t,fl,.22),"o" if yawn(t,g) else("open" if t<fl+.9 else "smile"),slp,rot=.06*S(t*1.4) if slp else 0)
        if layer=="over":
            k=sm(P(t,g+.5,g+1.2))
            if k>0: quilt(c,0,lerp(20,-66,k),236,lerp(20,106,k),Q3,t,12+3*S(t*2))
def puffs(c,xe,t,z):
    T=[1.0,3.45,3.95,6.5,9.4,11.4,13.6,15.5,17.4,19.6,21.8,23.3,24.8,26.3,28.3]
    for n,a in enumerate(T):
        u=(t-a)/5.2
        if 0<u<1:
            mv=P(abs(X(a+1.2)-X(a)),0,300);x=xe+100+(60+470*mv)*u*(1.1-.2*(n%2))+16*S(t*1.3+n);y=RY-340-min(430,max(120,(RY-770)/z-340))*(1-(1-u)**1.6)-14*(n%3)
            sheep(c,x,y,.25+.62*sm(P(u,0,.3)),t+n,P(u,.18,.28),a=(1-P(u,.82,1))*.98,asleep=t>27 and n%2==0)
def frame(c,t):
    D.blink=BASE;D.shadow=SHD;c.new_path()
    xe=X(t);off,z=cam(t);cx=xe+off
    bgd(c,cx,z,t);c.save();c.translate(540,RY);c.scale(z,z);c.translate(-cx,-RY)
    x0,x1=cx-560/z,cx+560/z
    DX=LEG[3][3]+890
    if x0-700<DX<x1+700: dream(c,DX,t)
    ST=[LEG[i][3]+WX(i) for i in range(3)]
    for i,s in enumerate(ST):
        if x0-300<s<x1+300: platform(c,s-24,t,500)
    ground(c,x0-20,x1+20,t)
    for i,s in enumerate(ST):
        if x0-300<s<x1+300: c.save();c.translate(s,FY);crew(c,i,t,"plat");c.restore()
    puffs(c,xe,t,z)
    # Plip in the cab
    def driver():
        slp=t>PS+.55;m="smile";look=(-.8,0);arms=.15+.1*S(t*3);tilt=.02*S(t*2);sq=0
        if .5<t<3: look=(-.2,0);m="open" if t<2 else "smile";arms=.2+(1.4+.4*S(t*12))*(1-P(t,1.9,2.2))
        if 3.2<t<4.7: m="open";arms=1.7;sq=.05*S(PI*P(t,3.3,3.7))
        for a in(S1,S2,S3):
            if a-.2<t<a+3.4: look=(1,0);m="open" if a+1.9<t<a+3 else "smile"
        if 23<t<26: m="o" if t<25 else "smile";look=(0,1)
        if 33.4<t<34.6: look=(1,0)
        if 34.6<t<35.5: m="o";arms=1.6*sm(P(t,34.6,34.9))*(1-P(t,35.2,35.5))
        if 35.4<=t: look=(-.6,-.8) if t<PS else (-.8,0);arms=.1;tilt=-.20*sm(P(t,PS+.2,PS+.9))
        if slp: sq=.025*S(t*2);m="smile"
        D.blink=SHUT if slp else BASE;D.shadow=NOS
        def f(): plip(c,0,0,0,SKY,t,sq,look,m,arms,tilt);cap(c,0,0,0,sq,tilt,t)
        at(c,326,RY-152,.56,f);D.blink=BASE;D.shadow=SHD
    hl=1-.75*sm(P(t,PS+.8,PS+1.6));pf=max([S(PI*P(t,a,a+.4)) for a in(1.0,3.45,3.95,9.4,15.5,21.8)])
    engine(c,xe,t,xe,driver,pf,hl)
    for i in range(3):
        wsq=squash(t,S1+2.0,.05)*(i==0)+squash(t,S3+2.0,.12)*(i==2)+squash(t,S3+2.75,.05)*(i==2)+squash(t,S2+1.05,.05)*(i==1)
        wagon(c,xe+470+330*i,i,t,WC[i],lambda:crew(c,i,t,"in"),lambda:crew(c,i,t,"over"),1-.96*sm(P(t,GN[i]+.95,GN[i]+1.5)),wsq)
    # sheep comes down and becomes Plip's pillow
    if t>34.4:
        u=sm(P(t,34.4,PS));sx=lerp(560,150,u)+40*S(5*u)*(1-u);sy=lerp(RY-720,RY-292,u)+(4*S(t*2) if u>=1 else 0)
        k=P(t,34.4,34.8);sheep(c,xe+sx,sy+12*squash(t,PS,.4),.90,t,1,t>PS+1.0,k)
    for i,a in enumerate(GN):
        if t>a+1.5: zz(c,xe+WX(i)+30,FY-(200 if i<2 else 390),t,i*.3)
    if t>PS+1.1: zz(c,xe+350,RY-440,t,.5)
    # whale under the bridge
    wx=LC-40
    if x0-300<wx<x1+300:
        wy=RY+300;D.shadow=NOS
        for q in range(3): v=(t*.25+q/3)%1;c.save();c.translate(wx,wy+16);c.scale(1,.2);c.new_path();c.arc(0,0,160+130*v,0,2*PI);c.restore();c.set_line_width(6);c.set_source_rgba(.75,.88,1,.5*(1-v));c.stroke()
        D.blink=SHUT;c.save();c.translate(wx-540,wy-1000);whale(c,540,1000,1,t*.5);c.restore();D.blink=BASE
        at(c,wx-14,wy+62+6*S(t*1.5),.72,lambda:cap(c,0,0,0,0,0,t))
        v=(t*.42)%1;r=16+44*v;bx,by=wx-128,wy-60
        for q in range(2):
            v=(t*.33+q*.5)%1;r=14+34*sm(P(v,0,.5));px=wx-150-24*S(v*9)-60*v;py=wy-70-190*v
            c.new_path();c.arc(px,py,r,0,2*PI);c.set_source_rgba(.75,.92,1,.28*(1-P(v,.8,1)));c.fill_preserve();c.set_line_width(4);c.set_source_rgba(1,1,1,.7*(1-P(v,.8,1)));c.stroke();el(c,px-r*.35,py-r*.4,r*.2,r*.2,(1,1,1),.8*(1-P(v,.8,1)))
        D.shadow=SHD
    fore(c,cx,x0-200,x1+200,t);c.restore()
    for x,y,r,v,p in FLK:
        el(c,(x+26*S(t*.8+p)-(cx*.12))%(W+80)-40,(y+v*t)%(H+40)-20,r,r,(1,1,1),.75)
    V=[(.98,.45,.52),(.55,.48,.95),(.20,.66,.62),(.96,.60,.20)]
    word(c,"The sleepy",t,.3,3.2,[V[1]],150,440);word(c,"TRAIN",t,.7,3.2,V,235,660)
    word(c,"Choo-choo!",t,3.45,5.5,[V[0],V[3]],175,520)
    word(c,"pillow",t,S1+.4,S1+3.7,[V[0]],240,520);word(c,"blanket",t,S2+.4,S2+3.7,[V[1]],230,520);word(c,"teddy bear",t,S3+.4,S3+3.8,[V[2]],180,470)
    word(c,"Shhh...",t,22.9,26.0,[V[1]],210,520)
    for a,n,k in zip(GN,("Berry!","Duck!","Frog!"),(V[0],V[3],V[2])): word(c,"Good night,",t,a,a+1.75,[V[1]],140,410);word(c,n,t,a+.15,a+1.75,[k],210,610)
    word(c,"Good night,",t,PS-.1,PS+2.5,[V[1]],150,410);word(c,"Plip!",t,PS+.2,PS+2.5,[(.16,.56,.95)],230,630)
    word(c,"Sweet",t,39.0,42.6,[V[1],V[0]],190,410);word(c,"dreams!",t,39.35,42.6,[V[2],V[3]],200,620)
    f=.45*sm(P(t,41.1,42))
    if f>0: c.set_source_rgba(.04,.05,.18,f);c.paint()
if __name__=="__main__": run.main(frame,A)
