# Episode 18: castle tower at bedtime. Toasty the big dragon yawns... stinky! He forgot to brush his teeth. Plip rides on the giant toothbrush.
# Reusable: dragon() (jaw 0-1, teeth clean per tooth, moods, cheeks), brush() (giant toothbrush), tube() (toothpaste), cup(), arm(), foam(), nightcap(), pal18(), soap() (friend in a bubble), castle().
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at,key
SKY=(.20,.62,1);INK=(.16,.12,.25);TEAL=(.13,.72,.70);CREAM=(1,.93,.72);CORAL=(1,.52,.50);GOLD=(1,.82,.36);PINK=(1,.50,.68);MINT=(.55,.95,.84);LILA=(.76,.62,1)
R6=[RED,ORG,(.98,.74,.08),GRN,BLU,PUR];DUR=26.4;_el=D.el;SHD=[1]
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col,rot=0):
    if rx<.5 or ry<.5:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
def glow(c,x,y,r,col,a):
    if a<=0 or r<1:return
    g=C.RadialGradient(x,y,r*.05,x,y,r);g.add_color_stop_rgba(0,*lt(col,.3),a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,2*PI);c.fill()
def star(c,x,y,r,a=1,col=(1,1,1)):
    if r<1 or a<=0:return
    c.new_path()
    for i in range(8): q=r if i%2==0 else r*.24;an=i*PI/4-PI/2;c.line_to(x+q*math.cos(an),y+q*S(an))
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def foam(c,x,y,s,seed=0,a=1):
    if s<.03:return
    r=random.Random(seed);pts=[(r.uniform(-60,60),r.uniform(-24,20),r.uniform(22,36)) for _ in range(9)]
    for dx,dy,q in pts: el(c,x+dx*s,y+dy*s+4*s,q*s,q*s,(.68,.86,.96),a)
    for dx,dy,q in pts: el(c,x+dx*s-1,y+dy*s-3*s,q*s*.9,q*s*.9,(.97,1,1),a)
    for dx,dy,q in pts[::2]: el(c,x+dx*s-q*s*.3,y+dy*s-q*s*.45,q*s*.2,q*s*.2,(1,1,1),a)
def bub(c,x,y,r,a=1):                               # soap bubble
    if r<2 or a<=0:return
    g=C.RadialGradient(x-r*.2,y-r*.25,r*.45,x,y,r);g.add_color_stop_rgba(0,.8,.97,1,.05*a);g.add_color_stop_rgba(.8,.62,.95,.95,.20*a);g.add_color_stop_rgba(1,1,.78,.95,.62*a)
    c.set_source(g);c.new_path();c.arc(x,y,r,0,2*PI);c.fill();c.new_path();c.set_line_width(max(1.5,r*.03));c.set_source_rgba(1,1,1,.8*a);c.arc(x,y,r*.98,0,2*PI);c.stroke()
    c.new_path();c.set_line_cap(1);c.set_line_width(max(2,r*.09));c.set_source_rgba(1,1,1,.9*a);c.arc(x,y,r*.78,PI*1.08,PI*1.36);c.stroke();el(c,x+r*.5,y+r*.52,r*.07,r*.07,(1,1,1),.8*a)
# ---- things
def brush(c,x,y,up,paste=0,k=1):                    # origin = brush head; handle to the right, up 1 bristles up, -1 down
    c.save();c.translate(x,y);c.scale(k,k*(up if abs(up)>.06 else .06))
    for i in range(9): rr(c,-86+19.5*i,-62,17,56,7);c.set_source_rgb(*((1,1,1) if i%2 else (.55,.83,1)));c.fill()
    if paste>0:
        for i in range(5): ball(c,-64+32*i,-68-5*(i%2),25*paste,19*paste,(1,1,1) if i%2 else (.55,.93,.86))
    c.new_path();c.move_to(-98,-6);c.curve_to(-104,-22,-90,-20,-80,-20);c.line_to(84,-20);c.curve_to(130,-20,150,-8,190,-8);c.line_to(410,-16);c.curve_to(446,-16,446,30,410,28);c.line_to(190,20);c.curve_to(140,20,120,24,84,24);c.line_to(-80,24);c.curve_to(-104,24,-98,4,-98,-6);c.close_path();lin(c,-20,28,(1,.62,.36),(.93,.38,.24));c.fill()
    line(c,[(-70,-4),(76,-4)],7,(1,.82,.62));line(c,[(215,-1),(395,-5)],8,(1,.82,.62));c.restore()
def tube(c,x,y,press):                              # lies on the floor, nozzle to the right; origin = middle of the bottom
    el(c,x,y+4,150,18,(.10,.08,.28),.3);c.save();c.translate(x,y)
    h=1-.45*press
    c.new_path();c.move_to(-140,-14);c.line_to(-140,-20-14*h);c.curve_to(-60,-30-86*h,40,-30-96*h,84,-92*h-8);c.curve_to(110,-70*h-10,110,-30,84,-4);c.curve_to(20,2,-70,2,-140,-14);c.close_path();lin(c,-120,0,(.97,.99,1),(.62,.86,.93));c.fill()
    c.new_path();c.move_to(-60,-8);c.curve_to(-40,-40*h,-40,-70*h,-56,-24-68*h);c.line_to(10,-26-88*h);c.curve_to(30,-60*h,26,-30,8,-4);c.close_path();c.set_source_rgb(.25,.78,.72);c.fill()
    at(c,-22,-54*h-6,.8,lambda:star(c,0,0,30));box(c,-156,-52,24,48,6,(1,.60,.38));c.rotate(-.30);box(c,92,-52,34,40,8,(1,.60,.38));c.restore()
def cup(c,x,y,rot,k=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k)
    c.new_path();c.move_to(-72,-80);c.line_to(-58,72);c.curve_to(-40,90,40,90,58,72);c.line_to(72,-80);c.close_path();lin(c,-80,90,(1,.72,.45),(.95,.45,.30));c.fill()
    el(c,0,-80,72,18,(.99,.84,.62));el(c,0,-78,60,13,(.45,.80,1));star(c,0,4,34,1,(1,.93,.70));c.restore()
def nightcap(c,x,y,col,t,k=1,ph=0):
    c.save();c.translate(x,y);c.scale(k,k);w=10*S(t*2+ph)
    c.new_path();c.move_to(-74,0);c.curve_to(-60,-90,-10,-122,44,-112);c.curve_to(92,-100,110,-60,112+w,-18);c.curve_to(92,-46,70,-52,56,-50);c.curve_to(70,-34,74,-16,74,0);c.close_path();shade(c,col,0,-50,90);c.fill()
    for a,b in((-30,-50),(18,-78),(24,-26)): star(c,a,b,13,1,(1,.95,.7))
    rr(c,-86,-16,172,32,16);c.set_source_rgb(1,.98,.95);c.fill();ball(c,112+w,-8,20,20,(1,1,1));c.restore()
def pal18(c,who,x,y,h,t,k=.62,sq=0,mouth="smile",tilt=0,look=(0,0),arms=.1,foamy=0,air=0):
    c.save();c.translate(x,y);c.scale(k,k)
    if who=="plip": plip(c,0,0,h,SKY,t,sq,look,mouth,arms,tilt)
    elif who=="berry": berry(c,0,0,h,t,sq,mouth,tilt)
    elif who=="duck": duck(c,0,0,h,t,sq,1 if mouth=="open" else 0,tilt,.3*(mouth=="open"))
    else: frog(c,0,0,h,t,sq,mouth,air,.999)
    px,py,pk={"plip":(0,-262,1.0),"berry":(6,-196,.92),"duck":(-38,-228,.72),"frog":(0,-168,.72)}[who]
    piv=-150 if who=="plip" else 0
    c.translate(0,-h+piv);c.rotate(tilt if who!="frog" else 0);c.translate(0,-piv);c.scale(1+sq,1-sq)
    nightcap(c,px,py,dict(plip=(.98,.62,.30),berry=(.52,.46,.95),duck=(.35,.70,.98),frog=(1,.50,.62))[who],t,pk,len(who))
    if foamy>0: foam(c,px+20,py-78*pk,1.2*foamy,len(who))
    c.restore()
# ---- the dragon; origin = between the eyes
def mpath(c,d):                                     # mouth opening, d = depth
    c.new_path();c.move_to(-228,104);c.curve_to(-150,146,150,146,228,104);c.curve_to(238,104+d*.75,150,128+d,0,128+d);c.curve_to(-150,128+d,-238,104+d*.75,-228,104);c.close_path()
def lip(x): u=(x+228)/456;return 104+3*u*(1-u)*42
def bot(x,d): return 128+d-(abs(x)/228)**2.6*d*.42
def tooth(c,x,y,w,h,s,k,bit):                       # s 1 hangs down, -1 stands up; k 0 yellow .. 1 clean
    col=mix((.93,.84,.42),(1,1,.985),k);c.save();c.translate(x,y);c.scale(1,s)
    c.new_path();c.move_to(-w/2,-16);c.line_to(-w/2+1,h*.55);c.curve_to(-w/2+4,h*1.12,w/2-4,h*1.12,w/2-1,h*.55);c.line_to(w/2,-16);c.close_path();lin(c,-10,h,lt(col,.1),dk(col,.05));c.fill_preserve();c.set_line_width(3);c.set_source_rgba(.45,.25,.35,.35);c.stroke()
    if bit and k<.6:
        a=1-k/.6
        if bit==1: el(c,2,h*.6,17,8,(.36,.72,.30),a,.5);line(c,[(-9,h*.6-6),(12,h*.6+6)],2.5,(.22,.52,.22)) if a>.5 else None
        elif bit==2: el(c,-4,h*.55,12,12,(1,.55,.22),a);el(c,-4,h*.55,5,5,(1,.78,.42),a)
        else: el(c,4,h*.5,9,7,(.62,.40,.22),a);el(c,-10,h*.72,6,5,(.62,.40,.22),a)
    c.restore()
TX=[-172,-104,-35,35,104,172];BX=[-138,-69,0,69,138]
def dragon(c,t,o,eye=1,look=(0,0),mood="smile",ct=(0,)*6,cb=(0,)*5,tong=0,puff=0,blush=0,inside=None):
    d=o*310;ch=246+max(0,d-40)*.86
    for s in(-1,1):                                  # horns, ears
        c.save();c.scale(s,1)
        c.new_path();c.move_to(96,-176);c.curve_to(110,-250,150,-290,196,-292);c.curve_to(186,-250,190,-210,176,-140);c.close_path();lin(c,-290,-150,(1,.80,.70),CORAL);c.fill()
        c.save();c.translate(262,-60);c.rotate(.10*S(t*2.2));c.new_path();c.move_to(-30,34);c.curve_to(20,-70,90,-96,128,-92);c.curve_to(112,-40,116,0,74,36);c.curve_to(40,56,0,56,-30,34);c.close_path();c.set_source_rgb(*dk(TEAL,.12));c.fill()
        c.new_path();c.move_to(0,22);c.curve_to(30,-36,66,-60,96,-66);c.curve_to(86,-30,80,0,56,18);c.close_path();c.set_source_rgb(*lt(CORAL,.2));c.fill();c.restore();c.restore()
    for i,(sx,sy,r) in enumerate(((0,-226,40),)): c.new_path();c.move_to(-44,-196);c.curve_to(-24,-240,-6,-262,0,-286);c.curve_to(6,-262,24,-240,44,-196);c.close_path();c.set_source_rgb(*CORAL);c.fill()
    P_=30*puff
    c.new_path();c.move_to(0,-216);c.curve_to(170,-216,250,-130,262,-20);c.curve_to(330+P_,40,336+P_*1.6,150,300+P_,ch*.62+30);c.curve_to(262,ch-20,140,ch+14,0,ch+14);c.curve_to(-140,ch+14,-262,ch-20,-300-P_,ch*.62+30);c.curve_to(-336-P_*1.6,150,-330-P_,40,-262,-20);c.curve_to(-250,-130,-170,-216,0,-216);c.close_path()
    g=C.RadialGradient(-110,-130,30,0,60,430);g.add_color_stop_rgb(0,*lt(TEAL,.42));g.add_color_stop_rgb(.55,*TEAL);g.add_color_stop_rgb(1,*dk(TEAL,.25));c.set_source(g);c.fill()
    for x,y,r in((-70,-160,20),(-24,-178,12),(-108,-124,11),(216,-36,16),(196,-84,10)): el(c,x,y,r,r*.85,dk(TEAL,.14),.8)
    c.new_path();c.move_to(-206,66);c.curve_to(-150,10,150,10,206,66);c.curve_to(250,90,250,104,228,112);c.curve_to(150,150,-150,150,-228,112);c.curve_to(-250,104,-250,90,-206,66);c.close_path();c.set_source_rgba(*lt(TEAL,.30),.75);c.fill()
    for s in(-1,1): el(c,s*48,52,15,11,dk(TEAL,.48),1,s*.4)
    # eyes
    for s in(-1,1):
        ex=s*122
        if mood=="joy" and eye>.1:
            c.new_path();c.set_line_width(17);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(ex,-26,40,PI*1.12,PI*1.88);c.stroke()
        elif eye<.12 or (eye>.9 and (t+1.1)%3.3<.13): c.new_path();c.set_line_width(15);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(ex,-62,44,PI*.14,PI*.86);c.stroke()
        else:
            b=min(1.08,eye);q=min(1,b);k=max(1,b);ly=24-140*q      # sleepy lid comes down from above
            c.save();c.save();c.translate(ex,ly);c.rotate(s*.20*P(1-q,.02,.2));c.new_path();c.move_to(-90,-14);c.curve_to(-40,12,40,12,90,-14);c.line_to(90,220);c.line_to(-90,220);c.close_path();c.restore()
            if q<.98:c.clip()
            else:c.new_path()
            el(c,ex,-46,60*k,70*k,(1,1,1));px,py=ex+look[0]*20,-46+look[1]*24;el(c,px,py,41,51,INK);el(c,px-13,py-18,15,17,(1,1,1));el(c,px+14,py+18,8,8,(1,1,1),.85);c.restore()
            if q<.98:
                w=60*math.sqrt(max(0,1-((ly+46)/70)**2));c.save();c.translate(ex,ly);c.rotate(s*.20*P(1-q,.02,.2));c.new_path();c.set_line_width(10);c.set_line_cap(1);c.set_source_rgb(*dk(TEAL,.40));c.move_to(-w-4,-8);c.curve_to(-w*.4,9,w*.4,9,w+4,-8);c.stroke();c.restore()
        el(c,s*236,64,42,26,(1,.48,.52),.45+.4*blush)
    if d>8:
        mpath(c,d);c.set_source_rgb(.42,.09,.20);c.fill_preserve();c.save();c.clip()
        el(c,0,128+d*1.02+8-20*abs(tong),150,d*.40+16*tong,(1,.45,.52));el(c,0,128+d*1.0-18*abs(tong),16,d*.26,(.90,.33,.42),.7)
        h=min(74,d*.50)
        for i,x in enumerate(BX): tooth(c,x,bot(x,d)+4,64,h*.86,-1,cb[i],(0,3,0,1,2)[i])
        for i,x in enumerate(TX): tooth(c,x,lip(x)-2,66,h*(1.12 if i in(1,4) else .96),1,ct[i],(0,1,0,3,0,2)[i])
        c.restore()
        if inside: inside()
        mpath(c,d);c.set_line_width(9);c.set_line_join(1);c.set_source_rgb(*dk(TEAL,.36));c.stroke()
    elif puff>.2: el(c,0,140,24,19,(.42,.09,.20));c.new_path();c.set_line_width(8);c.set_source_rgb(*dk(TEAL,.36));c.arc(0,140,24,0,2*PI);c.stroke()
    else: c.new_path();c.set_line_width(12);c.set_line_cap(1);c.set_source_rgb(*dk(TEAL,.45));c.move_to(-120,130);c.curve_to(-60,186,60,186,120,130);c.stroke()
def body(c,t,br):
    c.save();c.translate(540,1740);c.scale(1+.012*br,1+.018*br);c.translate(-540,-1740)
    for s in(-1,1):                                  # wings
        c.save();c.translate(540+s*230,1330);c.scale(s,1);c.rotate(.06*S(t*1.8));c.new_path();c.move_to(0,40);c.curve_to(50,-90,150,-140,262,-120);c.curve_to(226,-80,232,-40,240,-4);c.curve_to(196,-14,168,10,160,54);c.curve_to(120,36,90,60,76,100);c.curve_to(40,80,10,80,0,40);c.close_path();lin(c,-140,100,(1,.74,.62),CORAL);c.fill()
        for a,b in((232,-4),(156,46)): line(c,[(12,40),(a-4,b-8)],6,(.90,.42,.42))
        c.restore()
    c.new_path();c.move_to(760,1640);c.curve_to(960,1700,1040,1620,1000,1500);c.set_line_width(84);c.set_line_cap(1);c.set_source_rgb(*dk(TEAL,.12));c.stroke()   # tail
    c.save();c.translate(996,1478);c.rotate(-.25+.12*S(t*2.4));c.new_path();c.move_to(-58,20);c.curve_to(-70,-40,-20,-60,0,-104);c.curve_to(20,-60,70,-40,58,20);c.curve_to(30,6,-30,6,-58,20);c.close_path();c.set_source_rgb(*CORAL);c.fill();c.restore()
    c.new_path();c.move_to(540,1180);c.curve_to(760,1180,850,1400,850,1560);c.curve_to(850,1720,740,1756,540,1756);c.curve_to(340,1756,230,1720,230,1560);c.curve_to(230,1400,320,1180,540,1180);c.close_path();shade(c,TEAL,540,1460,330);c.fill()
    c.new_path();c.move_to(540,1230);c.curve_to(680,1230,744,1420,744,1560);c.curve_to(744,1700,660,1742,540,1742);c.curve_to(420,1742,336,1700,336,1560);c.curve_to(336,1420,400,1230,540,1230);c.close_path();lin(c,1230,1742,CREAM,dk(CREAM,.12));c.fill()
    for y,w in((1440,176),(1530,196),(1620,190)): c.new_path();c.move_to(540-w,y);c.curve_to(540-w*.4,y+34,540+w*.4,y+34,540+w,y);c.set_line_width(7);c.set_line_cap(1);c.set_source_rgba(.88,.72,.48,.7);c.stroke()
    c.restore()
    for s in(-1,1):
        ball(c,540+s*252,1722,112,66,dk(TEAL,.03))
        for i in(-1,0,1): el(c,540+s*252+i*52,1764-abs(i)*5,20,16,(1,.90,.74))
def arm(c,s,px,py):
    line(c,[(540+s*250,1400),(540+s*(275+.1*abs(px-540)),(1400+py)/2+50),(px,py)],86,dk(TEAL,.08));line(c,[(540+s*250,1396),(540+s*(275+.1*abs(px-540)),(1400+py)/2+42),(px,py-6)],56,TEAL)
def paw(c,px,py):
    ball(c,px,py,62,56,TEAL)
    for i in(-1,0,1): el(c,px+i*32,py+34-abs(i)*7,13,13,(1,.90,.74))
# ---- place
rn=random.Random(18);ST=[(rn.uniform(-60,W+60),rn.uniform(-60,1000),rn.uniform(2,5.5),rn.uniform(0,6)) for _ in range(95)]
BG=None
def tower(b,x,y,w,h,col,roof,r):
    b.rectangle(x-w/2,y,w,h);lin(b,y,y+h,lt(col,.10),dk(col,.14));b.fill()
    for i in range(4): b.rectangle(x-w/2-10+i*(w+20)/3.5,y-20,(w+20)/7+6,26);b.set_source_rgb(*lt(col,.14));b.fill()
    b.new_path();b.move_to(x-w/2-20,y-14);b.line_to(x,y-w*1.35);b.line_to(x+w/2+20,y-14);b.close_path();lin(b,y-w*1.35,y,lt(roof,.18),roof);b.fill()
    for i in range(2): rr(b,x-14,y+40+i*110,28,46,14);b.set_source_rgb(*((1,.84,.46) if (r+i)%2 else (.42,.36,.62)));b.fill()
def castle(c,t):
    global BG
    if BG is None:
        BG=C.ImageSurface(C.FORMAT_RGB24,1320,2160);b=C.Context(BG);b.translate(120,120)
        g=C.LinearGradient(0,-120,0,1420)
        for p,col in((0,(.12,.09,.34)),(.45,(.30,.20,.56)),(.8,(.72,.42,.68)),(1,(.98,.68,.62))): g.add_color_stop_rgb(p,*col)
        b.set_source(g);b.paint()
        for pts,a,z in(([1190,1090,1160,1060,1150,1100,1180],(.52,.36,.66),(.62,.42,.70)),([1280,1230,1250,1200,1240,1190,1260],(.38,.30,.60),(.46,.36,.66))): lin(b,1060,1400,a,z);b.save();b.translate(-120,0);b.scale(1.24,1);hill(b,pts,0);b.fill();b.restore()
        tower(b,70,850,150,620,(.50,.42,.74),(.86,.40,.52),1);tower(b,1015,800,160,680,(.46,.40,.72),(.86,.40,.52),0);tower(b,-60,1010,120,450,(.42,.36,.68),(.40,.52,.86),0);tower(b,1140,980,120,450,(.42,.36,.68),(.40,.52,.86),1)
        # battlement and floor
        for i in range(8): box(b,-110+176*i,1300,112,110,10,(.62,.56,.82))
        b.rectangle(-130,1390,1340,200);lin(b,1390,1560,(.60,.54,.80),(.46,.40,.68));b.fill()
        r=random.Random(3)
        for j in range(3):
            for i in range(10): rr(b,-150+150*i+(75 if j%2 else 0),1398+52*j,140,44,9);b.set_source_rgba(1,1,1,r.uniform(.02,.12));b.fill()
        b.rectangle(-130,1548,1340,520);lin(b,1548,2000,(.50,.42,.70),(.32,.26,.54));b.fill()
        for j,y in enumerate((1548,1604,1676,1766,1880)):
            line(b,[(-130,y),(1220,y)],5,(.38,.31,.58))
            hh=(56,72,90,114,170)[j]
            for i in range(-6,8): x0=540+(i+.5*(j%2))*(120+34*j);x1=540+(i+.5*(j%2))*(120+34*j)*1.10;line(b,[(x0,y),(x1,y+hh)],4,(.38,.31,.58))
        for q,col in((1,(.95,.48,.52)),(.93,(1,.86,.66)),(.87,(.56,.40,.80))): el(b,540,1770,560*q,132*q,col)
        for i in range(18): a=2*PI*i/18;star(b,540+440*math.cos(a),1770+96*S(a),16,.9,(1,.86,.66))
    c.set_source_surface(BG,-120,-120);c.paint()
    for x,y,r,p in ST: el(c,x,y,r,r,(1,.98,.88),(.5+.35*S(t*1.4+p))*(1-P(y,800,1010)))
    at(c,925,120,.8,lambda:(glow(c,0,0,230,(1,.93,.66),.45),el(c,0,0,84,84,(1,.95,.74)),el(c,-30,-20,17,15,(.96,.86,.62)),el(c,25,30,12,11,(.96,.86,.62)),el(c,20,-35,9,8,(.96,.86,.62))))
    for x,p in((36,0),(1044,2)):                     # lanterns
        g=.85+.15*S(t*3+p);line(c,[(x,1560),(x,1330)],14,(.36,.28,.50));glow(c,x,1290,170,(1,.78,.36),.55*g);rr(c,x-30,1250,60,82,16);c.set_source_rgb(1,.86,.48);c.fill();line(c,[(x-34,1250),(x+34,1250)],13,(.36,.28,.50));line(c,[(x-34,1332),(x+34,1332)],13,(.36,.28,.50));el(c,x,1296,12,20*g,(1,1,.88))
# ---- show
CAM=[(0,(1.09,540,1075)),(1.5,(1.09,540,1075)),(2.6,(1,540,960)),(6.8,(1,540,960)),(7.5,(1.14,560,1010)),(13.9,(1.14,560,1010)),(14.6,(1,540,960)),(16.9,(1,540,960)),(17.3,(1.16,540,1010)),(18.7,(1.16,540,1010)),(19.3,(1,540,960)),(26.4,(1,540,960))]
FR=dict(berry=(500,1812),plip=(700,1826),duck=(905,1806),frog=(285,1816))
BUB=dict(plip=(928,870,19.75),berry=(150,860,20.0),duck=(925,1240,20.2),frog=(152,1235,20.35))
def lids(t,ph):
    if t>21.6: return max(.1,1-P(t,21.7+.25*ph,22.3+.25*ph))
    return blink(t,ph)
def frame(c,t):
    D.blink=lids
    D.shadow=lambda c,x,y,r,h:(lambda k:el(c,x,y,r*k,r*.2*k,(.10,.06,.28),.28*k))(1/(1+h/250)) if SHD[0] else None
    SHD[0]=1
    c.save();z,cx,cy=key(t,CAM);c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy);castle(c,t)
    B2=PI/.6                                          # one swing per beat
    # ---- dragon state
    o=0;eye=1;look=(0,.5);mood="smile";tong=0;puff=0;blush=0;hx,hy,ht=540,965+5*S(t*2.4),0;br=S(t*2.4)
    if t<1.95: o=lerp(.45,1.04,sm(P(t,0,.5)))*(1-sm(P(t,1.45,1.95)));eye=0;hy-=26*sm(P(t,0,.5))*(1-P(t,1.4,1.9));ht=.03*S(t*5)
    elif t<3.1: look=(-.4,.8);eye=back(P(t,1.95,2.2))
    elif t<4.7: o=.27*back(P(t,3.25,3.5))*(1-sm(P(t,4.5,4.7)));look=(.9*S((t-3.1)*2.6),-.5);blush=1;ht=.05*S((t-3.3)*7)*(1-P(t,4.2,4.6))
    elif t<6.7: look=(-.6,1);o=.12*P(t,6.1,6.3)*(1-P(t,6.45,6.7));mood="smile"
    elif t<14.2:
        o=sm(P(t,6.75,7.2))*(1-sm(P(t,13.95,14.2)));look=(.25*S(t*B2),1)
        if 12.1<t<14.2: mood="joy";o*=.92+.08*S(t*21);ht=.035*S(t*21);tong=.5+.5*S(t*B2*2)
    elif t<16.9:
        puff=back(P(t,15.05,15.25))*(1-P(t,16.35,16.75));look=(-.3,-.8) if t<15.7 else (-1,.1)
        if 15.2<t<16.1: ht=.045*S(t*24);hx+=5*S(t*31)
        if 16.1<t<16.8: ht=-.10*S(PI*P(t,16.1,16.85))
        if 14.6<t<15.05: o=.10
    elif t<18.9: o=.34*back(P(t,16.9,17.15))*(1-sm(P(t,18.6,18.85)));mood="joy" if t<18.5 else "smile"
    elif t<21.6:
        puff=.9*sm(P(t,18.9,19.25))*(1-P(t,19.3,19.6))+.55*P(t,19.5,19.7)*(1-P(t,20.8,21.2));hy-=24*sm(P(t,18.9,19.25))*(1-P(t,19.3,19.5));look=(0,-.3);eye=1 if t<21.2 else 1-.45*P(t,21.2,21.6)
    else: eye=max(.0,.55-.55*P(t,21.9,22.6));hy+=34*sm(P(t,22.2,23.2));ht=.05*sm(P(t,22.2,23.2));br=S(t*2*PI/2.4)
    # ---- brush
    up=1;bx,by=0,0;has=5.0<t<14.75;Y1,Y2=250,300
    ct=[1 if t>14 else sm(P(t,7.35+.33*i,7.75+.33*i)) for i in range(6)];cb=[1 if t>14 else sm(P(t,9.85+.38*i,10.3+.38*i)) for i in range(5)]
    wig=26*S(t*B2*2)
    if t<6.7: k=back(P(t,5.0,5.5));bx,by=-90,lerp(900,470,k)
    elif t<7.25: k=sm(P(t,6.7,7.25));bx=lerp(-90,-178,k);by=lerp(470,Y1,k)
    elif t<9.45: bx=lerp(-178,150,sm(P(t,7.4,9.3)))+wig;by=Y1+5*S(t*B2*4)
    elif t<9.95: k=sm(P(t,9.45,9.95));up=math.cos(PI*k);bx=lerp(150,120,k);by=lerp(Y1,262,k)
    elif t<11.9: up=-1;bx=lerp(120,-140,sm(P(t,9.95,11.8)))+wig;by=262+.0*t+5*S(t*B2*4)+20*(1-abs(bx)/200)
    elif t<14: up=-1;q=sm(P(t,11.9,12.2));bx=lerp(-140,-20,q)+wig*1.3;by=lerp(262,318,q)
    else: up=-1;k=sm(P(t,14,14.75));bx=lerp(-20,200,k);by=lerp(318,1000,k)
    paste=back(P(t,6.25,6.5))*(1-P(t,7.5,8.8))
    ride=7.15<t<14.0
    hanging=1-sm(P(t,9.5,9.9))
    def rider():
        if not ride:return
        SHD[0]=0;px=bx+190
        if t<9.7: at(c,px,by+20,.46,lambda:plipcap(c,0,352,t,2.45,"joy" if t<8.6 else "open",.12*S(t*B2*2)))
        else:
            j=jump(t%.6,0,.6,70) if 12.1<t<13.8 else 0;at(c,px,by-14,.46,lambda:plipcap(c,0,0,t,1.6+.3*S(t*9),"joy",.10*S(t*B2*2),j,squash(t,9.75,.2)))
        SHD[0]=1
    def bfoam():
        f=P(t,7.5,9.3)*(1-P(t,14.9,15.5));q=1 if up>0 else -1
        for i,(x,yy,s) in enumerate(((-150,bot(-150,300)+10,.9),(150,bot(150,300)+14,.8),(-30,438,.85),(70,440,.7))): foam(c,x,yy-(1-o)*250,s*P(f,i*.2,i*.2+.4),i)
        if t<13.95: foam(c,bx-50,by-70*q,.85*P(f,0,.3),11);foam(c,bx+44,by-66*q,.7*P(f,.1,.4),12)
    body(c,t,br)
    # resting left arm
    lp_=(400,1500)
    if 3.2<t<4.6: q=S(PI*P(t,3.2,4.6))**.4;lp_=(lerp(400,300,q),lerp(1500,1330,q))
    if t>22.5: lp_=(430,1520)
    arm(c,-1,*lp_)
    rp=None if has and t<14.75 else (680,1500)
    cx_,cy_,cr=0,0,0;hascup=14.45<t<17
    if hascup:
        u=sm(P(t,14.45,14.75))*(1-sm(P(t,15.1,15.5)));cx_,cy_,cr=lerp(850,650,u),lerp(1560,1130,u),-1.15*sm(P(t,14.65,14.85))*(1-P(t,15.05,15.25));rp=(cx_+62,cy_+30)
        if t>16.6: k=P(t,16.6,17);cx_+=0;cy_+=600*k*k;rp=(lerp(cx_+62,680,k),lerp(1590,1500,k))
    if t>22.5: rp=(650,1520)
    if rp and not hascup: arm(c,1,*rp)
    def hd(): dragon(c,t,o,eye,look,mood,ct,cb,tong,puff,blush,None)
    at(c,hx,hy,1,hd,ht)
    paw(c,*lp_)
    if rp and not hascup: paw(c,*rp)
    if hascup: arm(c,1,*rp);cup(c,cx_,cy_,cr);paw(c,*rp)
    if has:
        ax,ay=540+bx+372,965+by+4;arm(c,1,ax,ay)
        c.save();c.translate(540,965);brush(c,bx,by,up,paste);bfoam();rider();c.restore();paw(c,ax,ay)
    elif t<15.5: c.save();c.translate(540,965);bfoam();c.restore()
    # dripping foam onto the friends, little bubbles
    if 7.6<t<14.6:
        for i in range(14):
            u=((t-7.6)*.45+i*.137)%1;x=540+(-260+520*((i*37)%14)/13)+20*S(t*2+i);bub(c,x,1330-560*u,(10+(i*7)%16)*min(1,u*5),(1-u)*P(t,7.6,8.4))
        for i,(who,ta) in enumerate((("berry",8.8),("duck",10.4),("frog",11.4))):
            fx,fy=FR[who]
            if ta-.5<t<ta: u=(t-ta+.5)/.5;foam(c,lerp(540+(fx-540)*.45,fx,u),lerp(1380,fy-190,u*u),.7,i)
    # spit of water over the wall
    if 16.1<t<16.95:
        u0,u1=P(t,16.45,16.9),P(t,16.12,16.45)
        if u1>u0+.02:
            pt=lambda u:(lerp(548,-90,u),lerp(1104,1215,u)-4*105*u*(1-u))
            for w,col in((46,(.36,.70,1)),(26,(.62,.88,1)),(8,(1,1,1))):
                for j in range(30):
                    a,b=lerp(u0,u1,j/30),lerp(u0,u1,(j+1)/30);line(c,[pt(a),pt(b)],w*(.45+.9*a),col)
            for i in range(16):
                q=(i*.37+t*1.6)%1
                if u0<q<u1: x,y=pt(q);el(c,x+8*S(i*3),y+(34+50*q)*(1 if i%2 else -1)*(.7+.3*S(i*5)),6+8*q,6+8*q,(.62,.88,1),.95)
    if 15.2<t<16.2:
        for i in range(9): u=((t-15.2)*1.5+i/9)%1;bub(c,540+70*S(i*2.4)*(1+u),1095-150*u,9+(i%3)*6,1-u)
    # stinky breath
    if .3<t<3.6:
        for i in range(26):
            a=.3+.045*i;u=(t-a)/1.75
            if 0<u<1:
                an=-1.0+2.0*((i*7)%26)/25;x=540+S(an)*(120+560*u);y=1190+ (430+90*S(i*1.3))*u**.8;r=(34+58*u);cc=((.74,.80,.30),(.62,.74,.30),(.84,.84,.42))[i%3];el(c,x+10*S(t*3+i),y,r,r*.85,cc,.62*(1-u)**.7*min(1,u*6))
        for i in range(5):
            x=160+190*i;a=S(PI*P(t,.9+.1*i,3.2))*.9
            if a>0:
                c.new_path();c.set_line_cap(1);c.set_line_width(13);c.set_source_rgba(.60,.72,.24,a);yy=1500-90*P(t,.9,3.4)
                for q in range(16): c.line_to(x+18*S(q*.6+t*4+i),yy-q*9)
                c.stroke()
    # ---- toothpaste gag
    if 4.7<t<7.9:
        tx=lerp(-220,165,sm(P(t,4.7,5.15)))-420*sm(P(t,7.2,7.9));pr=sm(P(t,6.0,6.08))*(1-.55*P(t,6.6,7));tube(c,tx,1830,pr)
        for i in range(26):
            u=(t-6.03-.010*i)/.34
            if 0<u<1: x=lerp(tx+128,450,u);y=lerp(1770,1370,u)-4*120*u*(1-u);el(c,x,y,24,24,(1,1,1) if i%4<2 else (.55,.93,.86))
    # ---- friends
    stink=P(t,.55,.9)*(1-P(t,2.9,3.3))
    for who in("duck","berry","plip","frog"):
        x,y=FR[who];h=0;sq=0;m="smile";tl=0;lk=(-.3,-1);ar=.1;fo=0;air=0
        n=("frog","berry","plip","duck").index(who)
        if t<.55: tl=0;m="smile"
        elif stink>0: m="o" if t<1.7 else "sad";m="open" if who=="frog" else m;tl=(-.20 if x<540 else .20)*stink+.03*S(t*20)*stink;ar=1.3 if who=="plip" else .1;lk=(0,-.6) if t<1.9 else (0,.6);sq=.06*stink
        if 3.3<t<4.7: m="open" if who!="plip" else "smile";lk=(-.2,-1);h=jump(t,3.45+.08*n,.4,50)
        if 4.8<t<7.1: h=jump(t,4.85+.07*n,.45,60);m="open";ar=1.2
        if 7.2<t<14.4: tl=.10*S(t*B2+n*.4);h=16*abs(S(t*B2));m="open" if (t+n*.5)%2.4<1.5 else "smile"
        if who!="plip" and 8<t<17:
            ta=dict(berry=8.8,duck=10.4,frog=11.4)[who];fo=back(P(t,ta,ta+.3))*(1-sm(P(t,15.6,16.2)));sq+=squash(t,ta,.16)
        if 14.75<t<16.1: lk=(-.3,-1);m="smile"
        if 16.1<t<16.9: lk=(-1,-.4);m="o";tl=-.08
        if 17<t<18.7: m="open";h=jump(t,17.1+.08*n,.45,80);ar=1.8;m="joy" if who=="plip" else "open"
        if 18.75<t<19.5: m="o";ar=1.3;tl=(-.10 if x<540 else .10);sq=.08*P(t,18.8,19)
        if who=="frog":
            if 5.35<t<5.98: u=P(t,5.35,5.98);x=lerp(285,95,u);h=4*430*u*(1-u);air=S(PI*u);y=lerp(1816,1772,u)
            elif 5.98<=t<6.85: x=95;y=1772+30*P(t,5.98,6.06);sq=squash(t,5.98,.28)
            elif 6.85<=t<7.3: u=P(t,6.85,7.3);x=lerp(95,285,u);h=4*170*u*(1-u);air=S(PI*u)
        if who=="plip":
            if 6.75<=t<7.15:
                u=P(t,6.75,7.15);x=lerp(700,540+bx+190,u);y=lerp(1826,965+by+180,u);h=4*60*u*(1-u);SHD[0]=0;pal18(c,who,x,y,h/.55,t,lerp(.62,.46,u),0,"open",0,(-.5,-1),2.2);SHD[0]=1;continue
            if ride: continue
            if 14.0<=t<14.55: u=P(t,14.0,14.55);x=lerp(710,700,u);y=lerp(1270,1826,u*u);h=4*110*u*(1-u);m="open";ar=1.8;SHD[0]=0;pal18(c,who,x,y,h,t,lerp(.46,.62,u),0,m,0,lk,ar);SHD[0]=1;continue
            sq+=squash(t,14.55,.2)
        k=.62;tx_,ty_,ta=BUB[who];r=0
        if t>ta-.45:
            r=128*back(P(t,ta-.45,ta));u=sm(P(t,ta,ta+1.7));bxx=lerp(x,tx_,u)+12*S(t*1.3+n)*u;byy=lerp(y-85,ty_,u)+14*S(t*1.6+n*2)*u;k=lerp(.62,.52,P(t,ta-.45,ta));SHD[0]=0 if u>0 else 1
            m="open" if t<21.4 else "smile";tl=.12*S(t*1.4+n);ar=.8 if t<21.5 else .1;h=0;lk=(0,-.5);sq=0
            pop=24.6
            if who=="frog" and t>=pop:
                q=P(t,pop,pop+.5);gx,gy=lerp(bxx,430,q),lerp(byy+72,1492,q)-4*90*q*(1-q);pal18(c,who,gx,gy,0,t,k,squash(t,pop+.5,.24),m,0,lk,ar)
                d=t-pop
                if d<.35:
                    for i in range(10): an=i*PI/5;el(c,bxx+(120+190*d)*math.cos(an),byy+(120+190*d)*S(an),9*(1-d/.35),9*(1-d/.35),(1,1,1),.9)
                SHD[0]=1;continue
            pal18(c,who,bxx,byy+(98 if who=="plip" else 72)*k/.52,0,t,k,sq,m,tl*(.8 if who!="frog" else 0),lk,ar);bub(c,bxx,byy,r);SHD[0]=1;continue
        pal18(c,who,x,y,h,t,k,sq,m,tl,lk,ar,fo,air)
    # ---- minty bubbles from the dragon
    if t>19.3:
        for i in range(34):
            a=19.32+.05*i;u=(t-a)/3.2
            if 0<u<1:
                an=-1.35+2.7*((i*11)%34)/33;w=.55+.9*((i*17)%23)/22;x=540+S(an)*(60+560*w*u**.7)+24*S(t*2+i);y=1105+330*math.cos(an)*w*S(PI*min(1,u*1.25))*.8-(420+300*w)*u**1.6;bub(c,x,y,(12+(i*13)%34)*min(1,u*5),1-P(u,.75,1))
        for i in range(12):
            u=(t-19.35-.06*i)/1.5
            if 0<u<1: star(c,540+S(-1.2+2.4*i/11)*(80+470*u),1120+260*u-120*u*u,24*(1-u),1-u,MINT)
    if 17.0<t<18.7:                                  # shiny teeth
        for i,(x,y,a) in enumerate(((-150,150,17.15),(20,172,17.4),(165,140,17.65),(-60,225,17.9),(110,215,18.15))):
            s=S(PI*P(t,a,a+.55));c.save();c.translate(540+x,965+y);c.rotate((t-a)*1.4);star(c,0,0,64*s,1);glow(c,0,0,70*s,(1,1,.8),.6*s);c.restore()
    if t>22.9:                                       # snore bubble, z z z
        q=.5-.5*math.cos((t-22.9)*2*PI/2.4);bub(c,540+52,1051+12+40*q,14+42*q,1)
        for i in range(3):
            u=((t-22.9)*.38+i/3)%1
            if t-22.9<(u)/.38: continue
            s=26+30*u;x=735+70*u+10*S(t*2+i);y=790-150*u;c.save();c.translate(x,y);c.rotate(-.12);c.new_path();c.move_to(-s/2,-s/2);c.line_to(s/2,-s/2);c.line_to(-s/2,s/2);c.line_to(s/2,s/2);c.set_line_join(1);c.set_line_cap(1);c.set_line_width(s*.52);c.set_source_rgba(1,1,1,S(PI*u));c.stroke_preserve();c.set_line_width(s*.22);c.set_source_rgba(.42,.38,.95,S(PI*u));c.stroke();c.restore()
    c.restore()
    if t>21.6: c.set_source_rgba(.08,.05,.28,.22*sm(P(t,21.6,24)));c.paint()
    word(c,"YAWN!",t,-.5,1.6,[(1,.52,.30)],290,410)
    word(c,"Stinky!",t,1.65,3.15,[(.50,.68,.16)],270,480)
    word(c,"Did you",t,3.2,4.7,[PUR],190,310);word(c,"brush?",t,3.35,4.7,[PUR],220,540)
    word(c,"Toothpaste!",t,5.0,6.9,R6,200,480)
    word(c,"Brush the",t,7.2,9.45,[BLU],165,305);word(c,"TOP!",t,7.4,9.45,[(.98,.40,.45)],235,530)
    word(c,"Brush the",t,9.6,11.85,[BLU],165,305);word(c,"BOTTOM!",t,9.8,11.85,[(1,.55,.18)],205,530)
    word(c,"Tickle the",t,12.0,14.2,[BLU],165,305);word(c,"TONGUE!",t,12.2,14.2,[PINK],205,530)
    word(c,"Rinse!",t,14.6,16.6,[(.22,.58,.95)],270,480)
    word(c,"SHINY!",t,16.95,18.75,[(.98,.70,.10)],280,480)
    word(c,"Minty",t,19.35,21.5,[(.10,.70,.62)],220,310);word(c,"bubbles!",t,19.55,21.5,[(.10,.70,.62)],200,540)
    word(c,"Good night!",t,22.2,27.5,[(.50,.42,.95)],200,470)
def plipcap(c,x,y,t,arms,m,tl,h=0,sq=0):
    pal18(c,"plip",x,y,h,t,1,sq,m,tl,(-.6,-.3),arms)
if __name__=="__main__": run.main(frame,A)
