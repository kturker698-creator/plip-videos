# Episode 12: the little octopus has cold feet (bedtime, underwater night, count to 8 with a twist). Reusable: octo()/tent() (octopus, 8 movable feet),
# sock() (striped, numbered), clamback()/clamfront() (shell bed), chest() (treasure chest), crab() (baby crab in a sock), jelly() (lantern jellyfish), weed(), coral(), bigwhale() (side view), fish().
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at
from ep2 import cap
from ep9 import key,glow,pillow
SKY=(.20,.64,1);INK=(.16,.12,.25);OCT=(1,.52,.46);SHELL=(.93,.66,.86);GOLD=(1,.82,.36);TEAL=(.13,.72,.70);ICE=(.60,.80,1);CRAB=(1,.45,.30)
SC=[RED,ORG,(.98,.76,.12),GRN,TEAL,BLU,PUR,(1,.45,.68)];NONE=lambda *a:None
D.shadow=NONE;BASE=D.blink;SHUT=lambda t,ph:.1
OX,OY=540,1070                                              # octopus body base
LAND=[5.25+.75*i for i in range(7)];HUG=19.5;SLEEP=22.6
REST=[(-400,165),(-290,260),(-176,308),(-59,328),(59,328),(176,308),(290,260),(400,165)]
def ball(c,x,y,rx,ry,col):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
def bez(p,u): v=1-u;return tuple(v**3*p[0][i]+3*v*v*u*p[1][i]+3*v*u*u*p[2][i]+u**3*p[3][i] for i in(0,1))
def sock(c,x,y,rot,k,i,sx=1,sy=1,num=True):
    col=SC[i];L=lt(col,.62)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k*sx,k*sy)
    def path():
        c.new_path();c.move_to(-36,-70);c.line_to(36,-70);c.line_to(36,4);c.curve_to(62,8,96,14,96,46);c.curve_to(96,80,62,84,20,84);c.curve_to(-20,84,-36,62,-36,30);c.close_path()
    path();lin(c,-70,84,lt(col,.12),dk(col,.08));c.fill();path();c.save();c.clip();c.new_path()
    if i%3==0:
        for q in range(-3,4): c.rectangle(-50,q*34-4,170,14);c.set_source_rgb(*L);c.fill()
    elif i%3==1:
        for q in range(16): el(c,-26+(q%4)*32+(q//4%2)*16,-44+(q//4)*32,8,8,L)
    else:
        for q in range(-3,4): line(c,[(-46+22*j,q*34+(9 if j%2 else -7)) for j in range(9)],8,L)
    el(c,88,48,30,40,lt(col,.45));el(c,-32,66,30,30,lt(col,.45));c.restore();c.new_path()
    rr(c,-44,-94,88,34,15);lin(c,-94,-60,(1,1,1),lt(col,.55));c.fill()
    if num:
        el(c,0,-18,27,27,(1,1,1));c.save();c.translate(0,-18);c.scale(1 if sx>0 else -1,1);c.rotate(-rot if sx>0 else rot);c.select_font_face(FONT,0,1);c.set_font_size(46);s=str(i+1);e=c.text_extents(s);c.move_to(-e[4]/2,16);c.set_source_rgb(*dk(col,.15));c.show_text(s);c.restore()
    c.restore();c.new_path()
def tent(c,p,cold,s=1,pre=None,post=None):
    n=60
    if pre: pre()
    for e,col in((6,dk(OCT,.28)),(0,OCT)):
        for i in range(n+1):
            u=i/n;x,y=bez(p,u);r=lerp(50,25,u**.8)+e;q=mix(col,ICE if not e else dk(ICE,.35),cold*sm(P(u,.72,.95)));el(c,x,y,r,r,q)
    if post: post()
    for i in range(4,13):
        u=i/14;x,y=bez(p,u);r=lerp(50,25,u**.8);x2,y2=bez(p,u+.02);a=math.atan2(y2-y,x2-x);el(c,x-s*r*.45*S(a),y+s*r*.45*math.cos(a),r*.22,r*.22,lt(OCT,.55),.9)
def foot(i,t):                                                # bezier of tentacle i
    sd=-1 if i<4 else 1;q=(abs(i-3.5)-.5)/3;dx,dy=REST[i];cold=1-P(t,3,5)
    x=OX+dx+(9*S(t*2+i*1.7));y=OY+dy+8*S(t*2.4+i)
    if t<3: w=1-P(t,2.6,3);x+=w*(5*S(t*47+i*2));y+=w*(20*S(t*13+i*2.1))
    if i<7:
        y+=26*jump1(t,LAND[i],.5)
        if t>LAND[6]+.1 and t<10.5: y-=26*abs(S((t-9.75)*PI/.375+i))
    elif 10.5<t<17.2: x+=6*S(t*12);y-=34*abs(S(t*5))
    p0=(OX+sd*lerp(26,112,q),OY-50);p=[p0,(p0[0]+dx*.42,OY+40+40*(1-q)),(x-dx*.05,y-150),(x,y)]
    if i==7:
        k=sm(P(t,HUG-.55,HUG+.1));w=7*S(t*1.6)
        p=[p[0]]+[tuple(lerp(a,b,k) for a,b in zip(u,v)) for u,v in zip(p[1:],[(760,1050),(1060,1290+w),(1037,1560+w)])]
    return p
def jump1(t,a,d): x=(t-a)/d;return S(PI*x)*(1-x) if 0<x<1 else 0
def arcs(c,x,y,s):
    for d in(-1,1): c.set_line_width(10*s);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(x+d*44*s,y-8*s,20*s,PI*.12,PI*.88);c.stroke()
def octo(c,t,m,look,slp,sq):
    c.save();c.translate(OX,OY);c.rotate(.02*S(t*1.7));c.scale(1+sq,1-sq)
    ball(c,0,-30,150,74,dk(OCT,.06))
    c.new_path();c.move_to(-128,-20);c.curve_to(-150,-90,-196,-120,-196,-210);c.curve_to(-196,-345,-100,-400,0,-400);c.curve_to(100,-400,196,-345,196,-210);c.curve_to(196,-120,150,-90,128,-20);c.curve_to(80,16,-80,16,-128,-20);c.close_path();shade(c,OCT,0,-210,205);c.fill()
    el(c,-92,-318,26,44,(1,1,1),.45,.6)
    for a,b,r in((40,-352,15),(84,-322,20),(120,-280,12)): el(c,a,b,r,r,dk(OCT,.14),.8)
    if slp:
        for d in(-1,1): el(c,d*108,-118,28,17,(1,.32,.42),.5)
        arcs(c,0,-158,1.42);o=max(0,S(t*2.1));el(c,0,-104,12+5*o,8+9*o,(.45,.10,.20))
    else: face(c,0,-162,1.42,t,.7,look,m,(1,.32,.42))
    c.restore()
def scallop(a): return 400+34*abs(S(a*4.5))
def clamback(c):
    x0,y0=OX,OY+110;n=120
    def path(k): c.new_path();c.move_to(x0,y0);[c.line_to(x0+k*scallop(a)*1.10*math.cos(a),y0+k*scallop(a)*1.12*S(a)) for a in [PI+.02+(PI-.04)*i/n for i in range(n+1)]];c.close_path()
    path(1.0);c.set_line_join(1);c.set_line_width(26);c.set_source_rgb(*dk(SHELL,.25));c.stroke_preserve();lin(c,y0-460,y0,lt(SHELL,.12),dk(SHELL,.30));c.fill()
    path(.90);lin(c,y0-400,y0,(1,.90,.95),(.88,.62,.86));c.fill()
    for i in range(1,9): a=PI+PI*i/9*.98+.03;line(c,[(x0+90*math.cos(a),y0+90*S(a)),(x0+395*math.cos(a),y0+400*S(a))],7,(.90,.68,.86))
def clamfront(c):
    x0,y0=OX,OY+60
    c.new_path();c.move_to(x0-450,y0);c.curve_to(x0-430,y0+190,x0-190,y0+290,x0,y0+290);c.curve_to(x0+190,y0+290,x0+430,y0+190,x0+450,y0);c.close_path();c.set_line_join(1);c.set_line_width(22);c.set_source_rgb(*dk(SHELL,.32));c.stroke_preserve();lin(c,y0,y0+290,lt(SHELL,.05),dk(SHELL,.32));c.fill()
    for i in range(-3,4): line(c,[(x0+i*118,y0+16),(x0+i*62,y0+275-10*abs(i))],7,dk(SHELL,.28))
    el(c,x0,y0,452,44,(1,.92,.96));el(c,x0,y0+8,420,30,(.96,.78,.90))
def chest(c,x,y,k,op,n,t):
    WD=(.62,.38,.26)
    def f():
        el(c,0,4,170,20,(.03,.05,.2),.35)
        if op>0:
            c.save();c.translate(0,-128);c.scale(1,-op);rr(c,-140,-8,280,96,40);lin(c,0,90,dk(WD,.45),dk(WD,.25));c.fill();c.restore()   # lid, seen from inside
            line(c,[(-132,-128-84*op),(132,-128-84*op)],16,GOLD);glow(c,0,-150,260,(1,.88,.5),.55*op)
            for i in range(6,6-n,-1): sock(c,(-90,60,-30,95,0,-60,35)[i],-150-(i%3)*12,(-.5,.4,.1,.8,-.2,-.9,.3)[i],.72,i,1 if i%2 else -1,1,False)
        else:
            c.new_path();c.move_to(-140,-120);c.curve_to(-140,-215,140,-215,140,-120);c.close_path();lin(c,-200,-120,lt(WD,.2),WD);c.fill()
            for q in(-96,96): line(c,[(q,-126),(q*.92,-184)],20,GOLD,0)
        box(c,-140,-130,280,130,14,WD)
        for q in(-45,): line(c,[(-134,q-20),(134,q-20)],5,dk(WD,.3))
        for q in(-96,96): line(c,[(q,-126),(q,-4)],20,GOLD,0)
        line(c,[(-138,-124),(138,-124)],14,GOLD);rr(c,-24,-136,48,56,12);c.set_source_rgb(*dk(GOLD,.1));c.fill();el(c,0,-112,8,10,INK);line(c,[(0,-108),(0,-96)],6,INK)
    at(c,x,y,k,f)
def crab(c,x,y,k,t,u,yaw=0):                                   # sleeps in sock 8; u = how far it peeks out
    def f():
        b=.035*S(t*2.6);c.scale(1+b,1-b);el(c,24,84,86,13,(.03,.05,.2),.35)
        if u>0:
            c.save();c.translate(0,lerp(10,-112,u));w=.05*S(t*2.6)
            for d in(-1,1):
                line(c,[(d*17,-20),(d*(24+4*S(t*2)),-66)],9,dk(CRAB,.12));ball(c,d*24,-72,17,17,(1,.93,.88))
                c.set_line_width(5);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path()
                if yaw>.3: c.arc(d*24,-66,8,PI*1.1,PI*1.9)
                else: c.arc(d*24,-78,9,PI*.12,PI*.88)
                c.stroke()
            ball(c,0,6,50,40,CRAB);[el(c,d*33,10,10,6,(1,.75,.6),.8) for d in(-1,1)];el(c,0,14,6+7*yaw,5+11*yaw,(.45,.10,.20))
            c.restore()
        c.save();c.translate(0,84);c.scale(1,1);c.translate(0,-84);sock(c,0,0,0,1,7,1);c.restore()
        if u>.75:
            for d in(-1,1): ball(c,d*30,-88,19,15,CRAB);line(c,[(d*30,-99),(d*30,-88)],4,dk(CRAB,.35))
    at(c,x,y,k,f)
def snore(c,x,y,t,s=1):                                       # bubble grows and shrinks with the breath
    r=(12+20*max(0,S(t*2.6)))*s;el(c,x+r*.7,y-r*.7,r,r,(.75,.92,1),.55);el(c,x+r*.4,y-r*1.05,r*.25,r*.25,(1,1,1),.9)
def zz(c,x,y,t,s=1,col=(1,1,1)):
    for i in range(3):
        q=(t*.4+i/3)%1;c.save();c.translate(x+60*q*s+10*S(q*7),y-150*q*s);c.select_font_face(FONT,0,1);c.set_font_size((34+36*q)*s);c.move_to(0,0);c.set_source_rgba(*col,.9*S(PI*q));c.show_text("z");c.restore();c.new_path()
def jelly(c,x,y,k,col,t,ph,lum=1):
    y+=22*S(t*.9+ph);b=S(t*2+ph);glow(c,x,y,250*k,col,.30+.32*lum)
    def f():
        for i in range(5):
            pts=[((i-2)*24+12*S(t*2+ph+j*.7+i),10+j*15) for j in range(9)];line(c,pts,7,lt(col,.45))
        c.scale(1+.05*b,1-.06*b);c.new_path();c.move_to(-78,14);c.curve_to(-84,-94,84,-94,78,14)
        for i in range(4): a=78-39*i;c.curve_to(a-8,28,a-31,28,a-39,14)
        c.close_path();lin(c,-70,20,lt(col,.75),lt(col,.12));c.fill();el(c,-34,-38,10,18,(1,1,1),.7,.5)
        for d in(-1,1):
            c.set_line_width(5);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(d*22,-14,8,PI*.1,PI*.9);c.stroke();el(c,d*40,0,9,5,(1,.45,.55),.6)
        c.new_path();c.arc(0,-4,7,PI*.15,PI*.85);c.stroke()
    at(c,x,y,k,f)
def weed(c,x,y,h,t,col,ph):
    pts=[(x+(26*u+10)*S(t*1.3+ph+u*3)*u,y-h*u) for u in [i/12 for i in range(13)]];line(c,pts,24,dk(col,.18));line(c,pts,13,lt(col,.10))
    for i in range(2,12): px,py=pts[i];s=1 if i%2 else -1;el(c,px+s*20,py-4,22,10,col,1,-s*.5)
def coral(c,x,y,k,col):
    def br(x,y,a,l,w,n):
        X,Y=x+l*math.cos(a),y+l*S(a);line(c,[(x,y),(X,Y)],w,col)
        if n: br(X,Y,a-.45,l*.74,w*.78,n-1);br(X,Y,a+.45,l*.74,w*.78,n-1)
        else: el(c,X,Y,w*.62,w*.62,lt(col,.45))
    at(c,x,y,k,lambda:br(0,0,-PI/2,70,30,3))
def fish(c,x,y,k,t,sx=1):
    def f():
        c.scale(sx,1);w=.35*S(t*14);c.save();c.translate(-52,0);c.scale(1-abs(w)*.5,1);c.new_path();c.move_to(6,0);c.line_to(-44,-34);c.line_to(-34,0);c.line_to(-44,34);c.close_path();c.set_line_join(1);c.set_line_width(10);c.set_source_rgb(*ORG);c.stroke_preserve();c.fill();c.restore()
        ball(c,0,0,60,44,GOLD);el(c,-14,0,9,34,(1,1,1),.75);el(c,-4,-44,24,12,ORG,1,.3);el(c,24,-8,12,14,INK);el(c,20,-13,4,5,(1,1,1));el(c,48,12,7,6+3*S(t*9),(.45,.1,.2))
    at(c,x,y,k,f)
def bigwhale(c,x,y,k,t,a):
    if a<=0:return
    c.push_group();c.save();c.translate(x,y+14*S(t*.9));c.rotate(-.05+.03*S(t));c.scale(k,k);W1=(.36,.52,.88)
    c.save();c.translate(-290,-20);c.rotate(.16*S(t*1.5));[el(c,-58,d*34-8,64,26,dk(W1,.12),1,d*.55) for d in(-1,1)];c.restore()
    c.new_path();c.move_to(-310,-20);c.curve_to(-200,-60,-120,-150,60,-150);c.curve_to(230,-150,300,-70,296,10);c.curve_to(290,100,160,130,20,122);c.curve_to(-120,112,-210,30,-310,-20);c.close_path();lin(c,-150,125,lt(W1,.12),dk(W1,.05));c.fill_preserve();c.save();c.clip();el(c,130,120,240,84,lt(W1,.62))
    for i in range(5): line(c,[(10+44*i,70+2*i),(0+44*i,124)],5,lt(W1,.35))
    c.restore();c.new_path();el(c,40,96,34,74,dk(W1,.12),1,.5+.15*S(t*1.4))
    c.set_line_width(9);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(190,-22,18,PI*.1,PI*.9);c.stroke();el(c,214,14,20,11,(1,.6,.7),.6);c.new_path();c.arc(262,6,22,PI*.35,PI*.85);c.stroke()
    c.restore();c.pop_group_to_source();c.paint_with_alpha(a)
rn=random.Random(12)
PLK=[(rn.uniform(-60,1140),rn.uniform(0,1600),rn.uniform(2,5),rn.uniform(0,6),rn.uniform(8,22)) for _ in range(70)]
BUB=[(rn.uniform(0,1080),rn.uniform(0,1900),rn.uniform(5,15),rn.uniform(60,130),rn.uniform(0,6)) for _ in range(16)]
PEB=[(rn.uniform(-100,1180),rn.uniform(1590,1900),rn.uniform(8,24),rn.choice([(.52,.50,.80),(.62,.56,.84),(.44,.46,.76)])) for _ in range(46)]
def burst(c,x,y,d,n=9,R=120,seed=1):
    if not 0<=d<.8:return
    r=random.Random(seed)
    for i in range(n): a=r.uniform(0,6.28);q=R*r.uniform(.5,1)*(1-(1-d/.8)**2);el(c,x+q*math.cos(a),y+q*S(a)-60*d,r.uniform(6,14)*(1-d/.8)+1,r.uniform(6,14)*(1-d/.8)+1,(.85,.95,1),.85*(1-d/.8)+.1)
CAM=[(0,540,945,1.10),(2.5,540,945,1.10),(3.3,540,960,1.0),(12.6,540,960,1.0),(13.3,730,1545,1.95),(16.9,730,1545,1.95),(17.6,540,960,1.0),(18.8,540,960,1.0),(19.6,555,945,1.03),(21.6,555,945,1.03),(22.8,555,955,1.03),(27,555,975,1.03)]
CX,CY=205,1735
def frame(c,t):
    D.blink=BASE;D.shadow=NONE;c.new_path();dim=sm(P(t,21.8,23.6))
    lin(c,0,1700,mix((.10,.42,.74),(.05,.17,.46),dim),mix((.10,.16,.48),(.06,.08,.32),dim));c.paint()
    cx,cy,z=key(t,CAM);c.save();c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy)
    for i in range(5):                                        # moon rays
        x=120+230*i+30*S(t*.4+i);g=C.LinearGradient(0,-60,0,1250);a=(.17+.05*S(t*.8+i*2))*(1-.35*dim);g.add_color_stop_rgba(0,.75,.92,1,a);g.add_color_stop_rgba(1,.75,.92,1,0);c.set_source(g);c.new_path();c.move_to(x-30,-100);c.line_to(x+50,-100);c.line_to(x-110,1250);c.line_to(x-290,1250);c.close_path();c.fill()
    for y0,am,fr,a,b in((1180,60,.006,(.13,.27,.62),(.12,.20,.52)),(1330,46,.0085,(.15,.23,.58),(.14,.18,.50))):
        c.new_path();c.move_to(-300,2300);[c.line_to(x,y0+am*S(x*fr+y0)+am*.4*S(x*fr*2.7)) for x in range(-300,1400,30)];c.line_to(1400,2300);c.close_path();lin(c,y0-60,y0+400,a,b);c.fill()
    bigwhale(c,lerp(-420,660,P(t,21.4,27.6)),262,.88,t,.95*sm(P(t,21.4,22.2)))
    c.new_path();c.move_to(-300,2400);[c.line_to(x,1475+16*S(x*.008+1)) for x in range(-300,1400,30)];c.line_to(1400,2400);c.close_path();lin(c,1450,1950,(.66,.60,.90),(.36,.34,.68));c.fill()
    for x,y,r,q in PEB: el(c,x,y,r,r*.5,q)
    for i,(x,h) in enumerate(((20,470),(66,360),(1040,430),(1000,300))): weed(c,x,1540+10*(i%2),h,t,(.18,.62,.52) if i%2 else (.22,.70,.46),i*1.4)
    coral(c,940,1520,.8,(.95,.42,.55));coral(c,120,1510,.6,(.98,.62,.36))
    for i,(x,y,k,q,ph) in enumerate(((110,700,.80,(.62,.55,1),0),(975,735,.72,(.35,.90,.85),2),(900,215,.55,(1,.62,.80),4),(170,250,.6,(1,.80,.45),1))): jelly(c,x,y,k,q,t,ph,dim)
    # ---------------- octopus in the shell bed
    clamback(c);pillow(c,OX,OY-150,3.3)
    clamfront(c)
    n=sum(t>=a for a in LAND);slp=t>SLEEP+.6
    look=(0,.6);m="sad"
    if 2.2<t<3.6: look=(-.8,1);m="o"
    if 3.6<t<LAND[0]: m="open"
    if n: m="open" if t-LAND[n-1]<.4 else "smile";look=(lerp(-1,.6,n/7),1)
    if LAND[6]+.1<t<10.5: m="joy"
    if 10.5<t<13: m="o";look=(1,1)
    if 13<t<17.2: m="o";look=(1,1)
    if 17.2<t<HUG: m="open" if t<18.3 else "smile";look=(1,1) if t<18.5 else (1,.5)
    if t>HUG: m="joy"
    if t>21.9: m="o" if t<SLEEP+.3 else "smile";look=(0,.4)
    sq=.012*S(t*2.6)+(squash(t,LAND[n-1],.05) if n else 0)+squash(t,HUG,.07)+(.010*S(t*50) if t<2.7 else 0)
    if t>21.9 and t<SLEEP+.6: D.blink=(lambda t,ph:.45)
    ob=D.blink;D.blink=BASE
    # Plip
    px,py=key(t,[(0,-190,1500),(1.7,-190,1500),(2.9,450,1770),(10.4,450,1770),(10.9,410,1765),(12.5,410,1765),(13.3,560,1745),(17.3,560,1745),(18.7,560,1745),(19.4,905,1640),(27,905,1640)])
    h=10+10*S(t*2.4);tilt=0;arms=.4+.15*S(t*3);pm="smile";pl=(0,-.8);psq=0
    if t<2.9: tilt=.28*(1-P(t,2.4,2.9));pl=(1,-.6);pm="o" if t>1.9 else "smile";arms=1+.6*S(t*16)
    if 2.9<t<3.6: pl=(-1,.2);arms=.4;
    if 3.6<t<LAND[0]-.6: pm="open";arms=1.7+.2*S(t*12)
    for a in LAND:
        q=P(t,a-.60,a-.1)
        if 0<q<1: h+=70*S(PI*q);arms=2.1;pm="open";psq=-.05*S(PI*q)
    if LAND[6]<t<10.4: pm="joy";arms=1.8+.3*S(t*12);h+=40*abs(S((t-9.75)*PI/.375))
    if 10.4<t<12.6: pl=(-1,.6);pm="o";tilt=-.14;arms=.5
    if 12.6<t<17.3: pl=(1,.4);pm="o" if t<15.2 else "smile";arms=.5
    if 17.3<t<18.8: pl=(.6,-1);pm="smile"
    if 18.8<t<HUG: pm="open";arms=1.9;h+=70*S(PI*P(t,18.8,HUG))
    if t>=HUG: pm="joy";arms=1.0+.1*S(t*2);tilt=-.05+.03*S(t*1.6);psq=squash(t,HUG,.12)
    if t>SLEEP+.2: pm="smile";D.blink=SHUT
    tn=[foot(i,t) for i in range(8)]
    def drawplip():
        glow(c,px,py-h-110,230,(.55,.85,1),.30)
        def f(): plip(c,0,0,h/.72,SKY,t,psq,pl,pm,arms,tilt);cap(c,0,0,h/.72,psq,tilt,t)
        at(c,px,py,.72,f)
    for i in(0,7,1,6,2,5,3,4):
        if i==7 and t>18.8: continue
        on=t>=(LAND[i] if i<7 else 99);tent(c,tn[i],1-sm(P(t,LAND[i],LAND[i]+.1)) if i<7 else 1,-1 if i<4 else 1)
        if on:
            x,y=tn[i][3];p=tn[i][2];r=math.atan2(-(x-p[0]),y-p[1]);w=back(P(t,LAND[i],LAND[i]+.3));sock(c,x,y-14,r,.84*lerp(1.25,1,w),i,-1 if i<4 else 1)
    D.blink=ob;octo(c,t,m,look,slp,sq);D.blink=SHUT if t>SLEEP+.2 else BASE
    # chest and little fish
    op=back(P(t,3.45,3.9));gone=sum(t>=a-.55 for a in LAND);shk=8*S(t*38) if 10.9<t<11.5 else 0
    if t>11.4:
        u=P(t,11.4,12.1);fx=CX+lerp(0,70,u)+max(0,t-12.1)*(-260);fish(c,fx,lerp(CY-90,CY-330,sm(u))+8*S(t*4),.8,t,1 if t<12.35 else -1)
    chest(c,CX+shk,CY,.95,op,7-gone if t>3.45 else 0,t);burst(c,CX,CY-190,t-3.5,12,190,3)
    # sock number 8 with somebody inside
    k8=lerp(0,1,back(P(t,14.3,14.75))) if t<16.3 else 1-.35*sm(P(t,16.4,16.9))
    if t<18.8: drawplip()
    crab(c,735,1690,.92,t,max(0,k8),S(PI*P(t,15.2,16.2))**.6 if 15.2<t<16.2 else 0)
    if t<14.3 and t>12.4: snore(c,747,1604,t,1.1)
    if t>16.5: snore(c,792,1560,t,.8)
    for i,(x,hh) in enumerate(((816,150),(851,190),(888,130))): weed(c,x,1790,hh,t,(.24,.74,.50),i*2+.5)
    if t>=18.8:
        drawplip();x,y=tn[7][3];k=sm(P(t,HUG-.25,HUG+.2));tn_=[(lambda e=e:tip(c,x,y,k,t,e)) if k>0 else None for e in(6,0)]
        tent(c,tn[7],1-sm(P(t,HUG,HUG+.6)),1,*tn_)             # the tip curls across Plip's tummy
        D.blink=ob;octo(c,t,m,look,slp,sq);D.blink=SHUT if slp else BASE
        for i in range(5):                                    # hearts
            q=(t-HUG-.1-i*.28)/1.5
            if 0<q<1: heart(c,905+(0,-75,55,-35,85)[i]+16*S(q*6+i),1345-230*q,.95*back(min(1,q*4))*(1-sm(P(q,.7,1))),(1,.42,.58))
    # flying socks
    for i,a in enumerate(LAND):
        q=P(t,a-.55,a)
        if 0<q<1: x0,y0=CX,CY-190;x1,y1=foot(i,a)[3];sock(c,lerp(x0,x1,q),lerp(y0,y1-14,q)-4*170*q*(1-q),-2*PI*sm(q)*(1 if i<4 else -1),.84,i,-1 if i<4 else 1)
        burst(c,*foot(i,a)[3],t-a,8,130,i)
    if t<2.7:                                                 # cold little puffs around the toes
        for i in range(8):
            x,y=foot(i,t)[3];q=(t*1.1+i*.29)%1;sf(c,x+(-34 if i<4 else 34),y+30-70*q,15*S(PI*q)+.5,t+i,.95*S(PI*q))
    if dim>0:
        c.save();c.identity_matrix();c.set_source_rgba(.03,.03,.22,.20*dim);c.paint();c.restore()
        for x,y,k,q,ph in((110,700,.80,(.62,.55,1),0),(975,735,.72,(.35,.90,.85),2)): glow(c,x,y+22*S(t*.9+ph),330,q,.38*dim)
    if slp: zz(c,OX+225,OY-280,t,1.0)
    c.restore();c.new_path()
    for x,y,r,p,v in PLK: el(c,(x+v*t)%1140-30,y+16*S(t*.7+p),r,r,(.75,1,.95),(.30+.30*S(t*1.5+p))*.9)
    for x,y,r,v,p in BUB:
        Y=(y-v*t)%1980-40;X=x+14*S(t*1.6+p);el(c,X,Y,r,r,(.75,.92,1),.28);c.set_line_width(2.5);c.set_source_rgba(.9,1,1,.6);c.new_path();c.arc(X,Y,r,0,2*PI);c.stroke();el(c,X-r*.3,Y-r*.35,r*.22,r*.22,(1,1,1),.9)
    v=sm(P(t,12.7,13.3))*(1-sm(P(t,16.9,17.5)))
    if v>0: g=C.LinearGradient(0,0,0,900);g.add_color_stop_rgba(0,.06,.10,.42,.80*v);g.add_color_stop_rgba(.7,.06,.10,.42,.68*v);g.add_color_stop_rgba(1,.06,.10,.42,0);c.set_source(g);c.rectangle(0,0,W,900);c.fill()
    ICEW=[(.20,.55,.95),(.16,.68,.92)]
    word(c,"BRRR!",t+.45,.0,3.3,ICEW,270,365);word(c,"Cold feet!",t,.55,2.85,[(.45,.40,.88)],160,545)
    word(c,"Cozy socks!",t,3.5,5.1,SC,165,500)
    for i,a in enumerate(LAND): word(c,str(i+1),t,a-.06,a+(.72 if i<6 else .75),[SC[i]],390,570)
    word(c,"Number 8?",t,10.6,12.75,[SC[7]],190,510);word(c,"Zzz...",t,13.0,14.4,[PUR],220,520)
    word(c,"Shh!",t,14.45,17.1,[SC[7]],250,410);word(c,"Baby crab!",t,14.85,17.1,[CRAB],180,600)
    word(c,"Keep it!",t,17.55,18.95,[TEAL],215,510)
    word(c,"8",t,HUG-.05,21.8,[SC[7]],280,360);word(c,"Warm hug!",t,HUG+.3,21.8,[RED,SC[7]],160,550)
    word(c,"Good night!",t,22.9,30,[(.45,.40,.88),PUR,BLU],170,545)
def sf(c,x,y,r,t,a):
    for i in range(3): q=t+i*PI/3;c.set_line_cap(1);c.set_line_width(max(1,r*.3));c.set_source_rgba(.88,.97,1,a);c.new_path();c.move_to(x-r*math.cos(q),y-r*S(q));c.line_to(x+r*math.cos(q),y+r*S(q));c.stroke()
def heart(c,x,y,k,col):
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k);c.new_path();c.move_to(0,24);c.curve_to(-46,-6,-26,-36,0,-14);c.curve_to(26,-36,46,-6,0,24);c.close_path();c.set_line_join(1);c.set_line_width(9);c.set_source_rgb(1,1,1);c.stroke_preserve();c.set_source_rgb(*col);c.fill();c.restore()
def tip(c,x,y,k,t,e):
    p=[(x,y),(x-20,y+72),(x-130,y+72),(x-228+6*S(t*1.6),y+30)];n=40
    for i in range(int(n*k)+1): X,Y=bez(p,i/n);r=lerp(25,17,i/n)+e;el(c,X,Y,r,r,dk(OCT,.28) if e else mix(ICE,OCT,P(t,HUG,HUG+.6)))
if __name__=="__main__": run.main(frame,A)
