# Episode 13: a mystery truck covered in mud goes through the truck wash. Reusable: truckbody() (ice cream truck), blobs() (mud or foam coat), lump() (mud lump with blinking eyes),
# brush() (spinning wash brush), tub() (whale shower), horn() (dryer), icecream() (giant or small cone), washhall(), beach(), puddle(), mudwave() (scene change).
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,wheel,at,key
SKY=(.16,.60,1);PINK=(1,.55,.68);INK=(.16,.12,.25);MUD=(.60,.43,.29);MINT=(.42,.86,.76);CRM=(1,.96,.86);WAF=(.93,.66,.34);FOAM=(.93,.97,1)
R6=[RED,ORG,(.95,.72,.05),GRN,BLU,PUR];NONE=lambda *a:None;SHD=D.shadow;G=1600;DUR=25.0
_el=D.el
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
rn=random.Random(13)
# ---- time line
T_DUCK,T_FROG,T_CONE,T_HIT=13.75,14.65,16.0,21.15
def speed(ks):                                     # position from key frames with soft start and stop only
    def f(t):
        for (a,p),(b,q) in zip(ks,ks[1:]):
            if t<=b: u=P(t,a,b);return lerp(p,q,u*u*(3-2*u)*.45+u*.55)
        return ks[-1][1]
    return f
def ramp(t,a,b,p,q,e=.12):                         # constant speed with eased ends (e = part of the way)
    u=P(t,a,b);v=1/(1-e)
    s=v*u*u/(2*e) if u<e else(v*(u-e/2) if u<1-e else 1-v*(1-u)**2/(2*e));return lerp(p,q,s)
def TX(t):
    if t<19.7: return ramp(t,3.5,12.1,0,3400)
    return ramp(t,19.7,22.2,3400,5060,.25)
def cam(t):
    return TX(t)-540+260*sm(P(t,19.8,20.6))*(1-sm(P(t,20.8,21.4)))
# ---- coat of mud or foam: one bumpy shape around the truck
CO=[]
for i in range(9): CO.append((-372+68*i,-512+10*S(i*2.1),52+9*S(i*3.3)))
for i in range(6): CO.append((-385+6*S(i*4),-450+62*i,44+8*S(i*2.7)))
for x,y,r in[(196,-432,44),(255,-436,48),(312,-410,50),(356,-350,48),(384,-285,48),(398,-220,46),(392,-155,46)]: CO.append((x,y,r))
for i in range(12): CO.append((-370+69*i,-105+20*S(i*2.9),50+12*S(i*1.7)))
for x in(-230,235):
    for a in range(9): CO.append((x+72*math.cos(a*.7),-88+66*S(a*.7),25+5*S(a*2.2)))
DR=[(-330,60),(-140,85),(-40,50),(60,78),(150,55),(345,64)]
SPOT=[(-300,-400,60,28),(-120,-300,80,34),(40,-420,58,26),(-330,-220,40,20),(120,-230,46,22),(-190,-470,46,18),(300,-210,34,18)]
def blobs(c,t,col,foam=0):
    c.new_path();w=lambda i:5*S(t*(5 if foam else 2.2)+i*1.9)
    for i,(x,y,r) in enumerate(CO): c.new_sub_path();c.arc(x,y,r+w(i),0,2*PI)
    c.rectangle(-385,-515,560,430);c.rectangle(170,-400,215,310)
    if not foam:
        for i,(x,l) in enumerate(DR): c.new_sub_path();c.arc(x,-70+l*.3+4*S(t*3+i),17,0,PI);c.arc(x,-110,17,PI,2*PI);c.close_path()
    lin(c,-560,0,lt(col,.03 if not foam else .5),dk(col,.16 if not foam else .10));c.fill()
    if foam:
        for i in range(64):
            x=-380+(i*137)%760;y=-490+(i*89)%400
            if x>170 and y<-400:continue
            r=30+14*S(i*2.3)+w(i);el(c,x,y+5,r,r,(.76,.88,.98),.55);el(c,x,y,r,r,(1,1,1),.95)
        for i in range(20): el(c,-370+(i*211)%740,-480+(i*97)%390,11,11,((.70,.88,1),(1,.80,.90),(.86,.80,1))[i%3],.8)
    else:
        for x,y,a,b in SPOT: el(c,x,y,a,b,dk(col,.20),.5);el(c,x-a*.25,y-b*.5,a*.55,b*.3,lt(col,.35),.55)
        for i in range(9): el(c,-360+68*i,-528+10*S(i*2.1),17,7,lt(col,.5),.6,-.2)
def lump(c,x,w,h,t,seed,eyes=0,wob=0,look=0):       # origin roof
    c.save();c.translate(x,0);c.rotate(.10*wob*S(t*31+seed));c.scale(1+.05*wob*S(t*37),1-.05*wob*S(t*37))
    c.new_path()
    q=w*.72;c.move_to(-w-16,8);c.curve_to(-w-10,-h*.25,-w*1.02,-h+q*.5,-w*.80,-h+q*.45);c.curve_to(-w*.62,-h-6,-w*.2,-h-12+3*S(t*2),w*.05,-h);c.curve_to(w*.45,-h+4,w*.85,-h+q*.25,w*.92,-h+q*.8);c.curve_to(w*1.08,-h*.3,w+2,-h*.2,w+18,8)
    m=5;st=(2*w+34)/m
    for i in range(m): x=w+18-st*i;dd=24+12*S(i*2.3+seed*3);c.curve_to(x,8+dd,x-st*.85,8+dd,x-st,8)
    c.close_path()
    lin(c,-h-20,40,lt(MUD,.16),MUD);c.fill()
    el(c,-w*.4,-h*.72,w*.26,h*.08,lt(MUD,.5),.6,-.5);el(c,w*.35,-h*.35,w*.2,h*.07,dk(MUD,.2),.5)
    k=int(seed*10)%3                                  # beach things stuck in the mud
    for i in range(5): a=(i-2)*.32+.05*S(t*3+i);x0=w*(-.1+.3*(k-1))+i*7-14;line(c,[(x0,-h+(6 if k==1 else 14)),(x0+34*S(a),-h-34*math.cos(a)+4)],8,((.36,.72,.36),(.45,.80,.40))[i%2])
    if k==2: flower(c,-w*.28,-h+22,1,t,0)
    if h>250:
        c.save();c.translate(w*.12,-h*.50);c.rotate(.3+.06*S(t*3));c.new_path()
        for i in range(10): q=34 if i%2==0 else 17;c.line_to(q*math.cos(i*PI/5-PI/2),q*S(i*PI/5-PI/2))
        c.close_path();c.set_line_join(1);c.set_line_width(16);c.set_source_rgb(1,.60,.38);c.stroke_preserve();c.fill();[el(c,16*math.cos(i*1.257-PI/2),16*S(i*1.257-PI/2),4,4,(1,.85,.65)) for i in range(5)];c.restore()
        el(c,-w*.35,-h*.28,20,15,(1,.80,.84));[line(c,[(-w*.35,-h*.28+10),(-w*.35+j*8,-h*.28-8)],3,(.90,.55,.62)) for j in(-1,0,1)]
    if eyes>0:
        b=eyes*blink(t,seed)
        for d in(-1,1): el(c,d*25,-h*.55,20,23*b,(1,1,1));el(c,d*25+look*8,-h*.55+2,10,13*b,INK)
    c.restore()
def icecream(c,k=1,wob=0):                          # origin = tip of the cone
    c.save();c.scale(k,k);c.rotate(wob)
    c.new_path();c.move_to(0,0);c.line_to(-62,-140);c.line_to(62,-140);c.close_path();c.set_line_join(1);lin(c,-140,0,lt(WAF,.2),dk(WAF,.08));c.fill_preserve();c.save();c.clip()
    for i in range(-6,7):
        line(c,[(i*28-70,-150),(i*28+50,10)],5,dk(WAF,.22));line(c,[(i*28+70,-150),(i*28-50,10)],5,dk(WAF,.22))
    c.restore()
    for y,r,col in((-172,72,(.55,.88,.72)),(-240,62,CRM),(-296,50,PINK)):
        c.new_path()
        for i in range(5): c.new_sub_path();c.arc(-r*.72+i*r*.36,y+r*.5,r*.26,0,2*PI)
        c.set_source_rgb(*dk(col,.05));c.fill();ball(c,0,y,r,r*.88,col);el(c,-r*.4,y-r*.4,r*.2,r*.12,(1,1,1),.7,-.5)
    for i,(x,y) in enumerate([(-34,-190),(20,-200),(44,-160),(-10,-160),(-30,-250),(26,-240),(4,-270),(-16,-310),(22,-300)]):
        line(c,[(x,y),(x+9*math.cos(i*2),y+9*S(i*2))],7,R6[i%6])
    line(c,[(2,-350),(16,-385)],6,(.35,.6,.3));ball(c,0,-346,22,21,RED);el(c,-7,-353,6,5,(1,1,1),.8);c.restore()
def truckbody(c,t,X,hatch=None,driver=None,lights=0):
    box(c,-388,-190,780,66,20,(.40,.42,.56))
    box(c,-385,-520,560,350,36,MINT);rr(c,-385,-235,560,65,20);c.set_source_rgb(*CRM);c.fill()
    for i in range(9): el(c,-352+61*i,-203,15,15,R6[i%6])
    rr(c,-400,-545,592,46,22);lin(c,-545,-499,lt(PINK,.3),PINK);c.fill()
    # hatch
    rr(c,-315,-452,385,172,18);c.set_source_rgb(.36,.26,.45);c.fill_preserve();c.save();c.clip()
    for i in range(5): el(c,-270+72*i,-440,7,7,(1,.9,.5),.9)
    if hatch: hatch()
    c.restore();rr(c,-315,-452,385,172,18);c.set_line_width(9);c.set_source_rgb(1,1,1);c.stroke()
    rr(c,-335,-288,425,24,11);c.set_source_rgb(*CRM);c.fill();rr(c,-335,-270,425,9,4);c.set_source_rgb(*dk(CRM,.18));c.fill()
    for i in range(8):
        x=-339+54*i;c.new_path();c.move_to(x+8,-492);c.line_to(x+46,-492);c.line_to(x+54,-430);c.arc(x+27,-430,27,0,PI);c.close_path();c.set_source_rgb(*((1,1,1) if i%2 else PINK));c.fill()
    # cab
    c.new_path();c.move_to(160,-170);c.line_to(160,-440);c.line_to(275,-440);c.curve_to(325,-440,340,-395,362,-305);c.curve_to(392,-292,396,-270,396,-240);c.line_to(396,-170);c.close_path();lin(c,-440,-170,lt(PINK,.25),dk(PINK,.06));c.fill()
    cabwin(c,driver,1)
    rr(c,205,-205,52,12,6);c.set_source_rgb(1,1,1);c.fill()
    el(c,378,-232,20,25,(1,.93,.55));el(c,374,-239,7,9,(1,1,1),.9);el(c,-384,-215,10,20,RED)
    box(c,352,-182,66,34,15,YEL)
    for x in(-230,235):
        c.new_path();c.arc(x,-90,112,PI,2*PI);c.close_path();c.set_source_rgb(*dk(MINT,.35));c.fill()
        wheel(c,x,-88,88,X/88);el(c,x,-88,20,20,PINK)
    for i in range(12):
        if lights: el(c,-370+49.5*i,-522,11,11,(YEL,(1,1,1),(.6,.95,1))[(i+int(t*3))%3])
def cabwin(c,driver,frame=0,k=1):
    c.save()
    if k<1: c.new_path();c.arc(262,-335,118*k,0,2*PI);c.clip()
    def pth(): c.new_path();c.move_to(192,-265);c.line_to(192,-408);c.line_to(268,-408);c.curve_to(300,-408,312,-370,334,-265);c.close_path()
    pth();c.set_source_rgb(.72,.92,1);c.fill_preserve();c.save();c.clip()
    if driver: driver()
    c.restore();pth();c.set_line_join(1);c.set_line_width(9);c.set_source_rgb(*(1,1,1) if frame else dk(MUD,.25));c.stroke();c.restore()
# ---- places
def scallop(c,x0,x1,y,cols,w=90,h=60):
    n=int(round((x1-x0)/w))
    for i in range(n): c.new_path();c.rectangle(x0+i*w,y,w+1,h);c.new_sub_path();c.arc(x0+i*w+w/2,y+h,w/2,0,PI);c.set_source_rgb(*cols[i%len(cols)]);c.fill()
def umbrella(c,x,y,k,cols,rot=0):
    c.save();c.translate(x,y);c.scale(k,k);c.rotate(rot);line(c,[(0,0),(0,-330)],13,(.95,.95,.95))
    for i in range(6):
        a=PI+i*PI/6;c.new_path();c.move_to(0,-265);c.save();c.translate(0,-265);c.scale(170,120);c.arc(0,0,1,a,a+PI/6+.01);c.restore();c.close_path();c.set_source_rgb(*cols[i%2]);c.fill()
    c.restore()
def backdrop(c,cm,t):
    lin(c,0,1250,(.30,.68,.99),(.86,.96,1));c.paint()
    c.save();c.translate(900,190);c.rotate(t*.3)
    for i in range(10): c.rotate(PI/5);line(c,[(0,-108),(0,-135-7*S(t*4+i))],18,YEL)
    c.restore();ball(c,900,190,88,88,YEL)
    for x,y,s,v in[(160,170,1,12),(520,560,.7,15),(980,520,.8,10),(1250,130,.8,12)]: cloud(c,(x+v*t-cm*.06)%(W+400)-200,y,s,1)
    # sea and sand
    lin(c,1090,1330,(.20,.62,.93),(.45,.86,.93));c.rectangle(0,1090,W,260);c.fill()
    for i in range(16):
        x=(i*173-cm*.35+18*t)%1300-110;y=1120+(i*47)%170;line(c,[(x,y),(x+50+i%4*14,y)],6,(.80,.95,1))
    lin(c,1290,1520,(1,.90,.66),(.98,.82,.52));c.move_to(-10,1330)
    for i in range(28): c.line_to(i*42-10,1322+13*S(i*.8+cm*.004+S(t)*.4))
    c.line_to(W+30,1540);c.line_to(-10,1540);c.close_path();c.fill()
    for i in range(10):
        x=(i*640+60-cm*.8)%6400-300
        if -200<x<W+250:
            if i%2==0: umbrella(c,x,1440,1,[(RED,WHT),(BLU,WHT),(GRN,YEL)][i%3],.12)
            else:
                for dx,w,h in((-55,46,70),(-9,58,120),(49,46,70)): box(c,x+dx,1440-h,w,h,5,(.94,.74,.42));[c.rectangle(x+dx+q*w/3+2,1440-h-12,w/3-5,14) for q in range(3)];c.set_source_rgb(.94,.76,.46);c.fill()
                line(c,[(x+20,1318),(x+20,1260)],6,(.6,.4,.3));c.new_path();c.move_to(x+22,1258);c.line_to(x+62,1272);c.line_to(x+22,1288);c.close_path();c.set_source_rgb(*RED);c.fill()
def road(c,cm,t):
    lin(c,1480,1700,(.56,.60,.72),(.48,.52,.65));c.rectangle(0,1480,W,215);c.fill()
    c.rectangle(0,1466,W,18);c.set_source_rgb(.88,.90,.95);c.fill();c.rectangle(0,1690,W,20);c.set_source_rgb(.88,.90,.95);c.fill()
    for i in range(9): x=(i*170-cm)%1530-200;rr(c,x,1648,92,13,6);c.set_source_rgb(1,.92,.62);c.fill()
    lin(c,1710,1920,(.99,.86,.58),(.95,.76,.46));c.rectangle(0,1710,W,220);c.fill()
    for i in range(12):
        x=(i*263-cm)%1560-200;y=1760+(i*61)%130
        if i%3==0: el(c,x,y,24,17,(1,.72,.70));[line(c,[(x,y+12),(x+q*9,y-10)],3,(.88,.50,.52)) for q in(-1,0,1)]
        else: el(c,x,y,10,5,(.86,.66,.38))
HA,HB=565,4170
def washhall(c,cm,t):
    a,b=HA-cm,HB-cm
    if b<-60 or a>W+60:return
    x0=max(a,-10);x1=min(b,W+10);c.save();c.rectangle(x0,380,x1-x0,1100);c.clip()
    lin(c,400,1480,(.62,.90,.95),(.80,.96,.97));c.paint()
    for i in range(int(cm//120)-1,int(cm//120)+11):
        for j in range(9):
            if (i+j)%2: c.rectangle(i*120-cm,470+j*120,120,120);c.set_source_rgba(1,1,1,.28);c.fill()
    for i in range(8):
        x=HA+230+i*480-cm
        if not -200<x<W+200:continue
        el(c,x,700,128,128,(1,1,1));c.save();c.new_path();c.arc(x,700,108,0,2*PI);c.clip();lin(c,590,810,(.45,.78,1),(.86,.96,1));c.paint();c.rectangle(x-120,735,240,90);c.set_source_rgb(.28,.70,.93);c.fill();cloud(c,x-20+30*S(t*.4+i),670,.5,1);c.restore()
        el(c,x-55,650,26,9,(1,1,1),.7,-.8)
    for k,col in enumerate((PINK,YEL,(.30,.68,.96))): c.rectangle(x0,1300+k*36,x1-x0,36);c.set_source_rgb(*col);c.fill()
    c.restore()
    for x in(a,b):
        rr(c,x-34,430,68,1055,14);c.set_source_rgb(1,1,1);c.fill_preserve();c.save();c.clip()
        for i in range(14): c.new_path();y=400+i*90;c.move_to(x-40,y);c.line_to(x+40,y-50);c.line_to(x+40,y-5);c.line_to(x-40,y+45);c.close_path();c.set_source_rgb(*PINK);c.fill()
        c.restore()
    c.save();c.rectangle(x0-60,380,x1-x0+120,170);c.clip();scallop(c,a-55,b+55,415,[PINK,(1,1,1),(.40,.80,.98),(1,1,1)],90,34);c.restore()
def brush(c,x,t,on=1):                                # spinning wash brush, front of the truck
    box(c,x-150,800,300,56,24,(.98,.76,.20));rr(c,x-16,850,32,790,14);c.set_source_rgb(.75,.78,.88);c.fill()
    n=24;c.new_path();c.move_to(x-60,880)
    for i in range(n+1): c.line_to(x-(100+13*S(i*2.6+t*26)),880+i*30)
    for i in range(n,-1,-1): c.line_to(x+(100+13*S(i*2.6-t*26)),880+i*30)
    c.line_to(x+60,880);c.close_path();c.set_line_join(1);c.set_source_rgb(.30,.62,.98);c.fill_preserve();c.save();c.clip()
    for i in range(-3,14):
        y=880+i*76+(t*330)%76*1;c.new_path();c.move_to(x-130,y+60);c.line_to(x+130,y-10);c.line_to(x+130,y+26);c.line_to(x-130,y+96);c.close_path();c.set_source_rgb(*(PINK if (i-int(t*330/76))%2 else (1,1,1)));c.fill()
    g=C.LinearGradient(x-115,0,x+115,0);g.add_color_stop_rgba(0,.1,.1,.4,.30);g.add_color_stop_rgba(.35,1,1,1,.25);g.add_color_stop_rgba(1,.1,.1,.4,.32);c.set_source(g);c.paint();c.restore()
def bubble(c,x,y,r):
    el(c,x,y,r,r,(.85,.96,1),.35);c.new_path();c.arc(x,y,r,0,2*PI);c.set_line_width(3.5);c.set_source_rgba(1,1,1,.95);c.stroke();el(c,x-r*.35,y-r*.38,r*.22,r*.15,(1,1,1),.95,-.6)
def tub(c,x,t,on):                                   # whale in a tub, waters the truck
    if not -400<x<W+400:return
    c.save();c.translate(x-540,0);whale(c,545,606,.55+.45*sm(on),t,"open" if on>.4 else "smile");c.restore()
    for d in(-1,1): rr(c,x+d*235-14,735,28,760,12);c.set_source_rgb(.80,.84,.92);c.fill()
    c.new_path();c.move_to(x-225,640);c.line_to(x+225,640);c.line_to(x+190,745);c.line_to(x-190,745);c.close_path();c.set_line_join(1);c.set_line_width(24);c.set_source_rgb(1,.98,1);c.stroke_preserve();c.fill()
    el(c,x-120,672,20,9,(.8,.88,.98),.8);rr(c,x-245,622,490,30,15);c.set_source_rgb(*YEL);c.fill()
    for i in range(6): el(c,x-190+76*i,640+4*S(t*4+i),26,20,(1,1,1))
def shower(c,x,t,on):
    if on<=0 or not -300<x<W+300:return
    yb=770+on*840
    for i in range(46):
        xx=x-105+(i*47)%210;ph=(t*2.6+i*.383)%1;y=770+ph*840
        if y<yb: line(c,[(xx+6*S(i),y),(xx+6*S(i),min(yb,y+70+i%3*30))],9+i%4*3,((.55,.82,1),(.75,.92,1),(1,1,1))[i%3])
    c.rectangle(x-112,770,224,yb-770);c.set_source_rgba(.62,.86,1,.38);c.fill()
    if on>.95:
        for i in range(16): u=(t*2+i*.29)%1;s=1 if i%2 else -1;el(c,x+s*(30+230*u*(.4+.6*((i*7)%5)/4)),1615-190*u*(1-u)*(1+i%3*.5),14*(1-u)+4,14*(1-u)+4,(.80,.94,1),.95)
    box(c,x-125,742,250,40,18,(.98,.76,.20))
def horn(c,x,t,on):                                  # dryer, mouth to the left
    c.save();c.translate(x,850+4*S(t*40)*on);c.new_path();c.move_to(0,-125);c.curve_to(70,-70,110,-52,330,-50);c.line_to(330,50);c.curve_to(110,52,70,70,0,125);c.close_path();lin(c,-125,125,lt(ORG,.35),ORG);c.fill()
    el(c,0,0,36,128,dk(ORG,.10));el(c,-4,0,27,106,(.38,.25,.40))
    c.save();c.translate(-4,0);c.scale(.27,1)
    for i in range(4): c.save();c.rotate(t*13*on+i*PI/2);el(c,0,-50,24,46,(.85,.88,.95));c.restore()
    el(c,0,0,22,22,YEL);c.restore();c.restore()
def wind(c,x,t,k):
    if k<=0:return
    for i in range(18):
        u=(t*1.5+i*.171)%1;xx=x-u*1150;y=745+(i*83)%330+18*S(u*7+i);a=k*S(PI*u)
        c.new_path();c.move_to(xx,y);c.curve_to(xx+50,y-16,xx+90,y+16,xx+150+i%3*40,y);c.set_line_cap(1);c.set_line_width(8);c.set_source_rgba(1,1,1,.85*a);c.stroke()
PX_=5010
def puddle(c,x,t):
    if not -500<x<W+500:return
    el(c,x,1604,400,54,dk(MUD,.12));el(c,x,1600,382,45,MUD);el(c,x-120,1588,110,10,lt(MUD,.35),.8);el(c,x+130,1610,80,8,lt(MUD,.3),.7)
    for i in range(3): u=(t*.7+i/3)%1;el(c,x-200+190*i,1598,20*(1-u),9*(1-u),lt(MUD,.45))
CH1=[(rn.uniform(-1,1),rn.uniform(.4,1),rn.uniform(10,30)) for _ in range(26)]
def chunks(c,x,y,d,sx=1,wind=-500,n=26):
    if not 0<=d<1.3:return
    for a,v,r in CH1[:n]:
        px=x+(a*420*sx+wind*d)*d;py=y-v*760*d+1300*d*d;q=1-P(d,.9,1.3);el(c,px,py,r*q,r*q*.9,MUD);el(c,px-r*.3,py-r*.3,r*.3*q,r*.2*q,lt(MUD,.4))
def mudwave(c,t):                                    # covers the screen in mud, then slides away
    a=sm(P(t,T_HIT+.05,T_HIT+.45));b=sm(P(t,T_HIT+.65,T_HIT+1.25))
    if a<=0 or b>=1:return
    top=lerp(2100,-160,a);c.save();c.translate(0,2150*b);c.new_path();c.move_to(-20,2300)
    c.line_to(-20,top)
    for i in range(10): x=i*120-60;c.arc(x+60,top+34*S(i*2.2+t*9),72,PI,2*PI)
    c.line_to(W+80,2300);c.close_path();lin(c,0,H,lt(MUD,.10),dk(MUD,.08));c.fill()
    for i in range(16): el(c,(i*277)%W,top+150+(i*331)%1800,60+i%3*24,24+i%3*8,lt(MUD,.18) if i%2 else dk(MUD,.12),.55)
    c.restore()
def star(c,x,y,r,col,a=1):
    if r<1:return
    c.new_path()
    for i in range(8): q=r if i%2==0 else r*.28;c.line_to(x+q*math.cos(i*PI/4),y+q*S(i*PI/4))
    c.close_path();c.set_source_rgba(*col,a);c.fill()
CF=[(rn.uniform(0,W),rn.uniform(-1000,-20),rn.uniform(380,640),rn.choice(R6),rn.uniform(0,6),rn.uniform(11,18)) for _ in range(70)]
BB=[(rn.uniform(600,4100),rn.uniform(0,1),rn.uniform(12,34)) for _ in range(90)]
STARS=[(-300,-700,.0),(210,-640,.3),(-420,-420,.55),(330,-520,.15),(-20,-860,.4),(430,-330,.7),(-230,-240,.6)]
# ---- the film
def frame(c,t):
    D.shadow=SHD;cm=cam(t);X=TX(t);tx=X-cm;ox=0
    if t<1.05: ox=-520*(1-back(P(t,-.35,1.0)))
    tx+=ox;mov=3.5<t<12 or 19.7<t<22.1;dirty=t<T_HIT+.55;again=t>=T_HIT+.55
    dy=3.5*S(t*24) if mov or t<.8 else 0;tilt=0
    tilt+=.05*math.exp(-3.5*max(0,t-.75))*S(9*(t-.75)) if t>.75 else -.03
    if 19.7<t<20.3: tilt-=.03*S(PI*P(t,19.7,20.3))
    backdrop(c,cm,t);washhall(c,cm,t)
    road(c,cm,t)
    xb,xw,xh=900-cm,2250-cm,3400+430-cm+330*sm(P(t,16.1,16.7))+300*(1-sm(P(t,11.3,12.2)))
    shw=sm(P(t,7.95,8.3))*(1-sm(P(t,10.5,10.8)))
    tub(c,xw,t,shw)
    if T_CONE<t<19.4:                                # sun rays behind the clean truck
        k=sm(P(t,T_CONE,T_CONE+.4))*(1-sm(P(t,18.9,19.4)));c.save();c.rectangle(0,0,W,1466);c.clip();c.translate(540,1230);c.rotate(t*.25)
        for i in range(12): c.rotate(PI/6);c.new_path();c.move_to(0,0);c.line_to(-130,-1000);c.line_to(130,-1000);c.close_path();c.set_source_rgba(1,.95,.55,.38*k);c.fill()
        c.restore()
    puddle(c,PX_-cm,t)
    # truck
    el(c,tx,G+4,420,26,(.12,.12,.28),.28)
    inhatch=17.15<t<18.95
    def driver():
        look,m=(0,0),"smile"
        if t<2.7: look=(-.9,0) if t<2.1 else(.9,0);m="o"
        elif 3.5<t<8: m="open"
        elif t<12: m="joy" if t>8.6 else "open"
        elif t<T_CONE: look=(-.7,-1);m="o" if t>13.7 else "smile"
        elif t<17.2: m="joy"
        elif 20.2<t<T_HIT+1: look=(.6,.6);m="o"
        elif again: m="joy" if t>23.2 else "o"
        if inhatch or 16.95<t<17.15 or 18.95<t<19.1: return
        D.shadow=NONE;at(c,256,-246,.50,lambda:plip(c,0,(8*abs(S(t*6.3)) if m=="joy" else 0),0,SKY,t,0,look,m,.4));D.shadow=SHD
    def hatch():
        D.shadow=NONE
        if 16.9<t<19.15:
            k=back(P(t,16.95,17.35))*(1-sm(P(t,18.85,19.1)));g=P(t,17.7,18.0)*(1-P(t,18.2,18.5))
            at(c,-165,-272+175*(1-k),.60,lambda:plip(c,0,0,0,SKY,t,0,(-.7,.4),"open" if t<18.2 else "joy",.5+1.2*g+.2*S(t*9)))
        if t>19.55: at(c,-120,-268,.72,lambda:berry(c,0,0,10*abs(S(t*6.3)),t,squash(t,19.6,.15),"open",.05*S(t*6)))
        D.shadow=SHD
    def clean(): truckbody(c,t,X,hatch,driver,T_CONE<t<T_HIT+1)
    def coat(col,foam=0): blobs(c,t,col,foam)
    c.save();c.translate(tx,G+dy);c.rotate(tilt)
    bx,wx=xb-tx,xw-tx                                # brush and water in truck coordinates
    if again or bx>500: 
        coat(MUD)
        for x in(-230,235): c.save();c.translate(x,-88);c.rotate(X/88);el(c,0,0,74,74,dk(MUD,.30),.55);el(c,0,0,50,50,lt(MUD,.10));[el(c,34*math.cos(i*1.257),34*S(i*1.257),9,9,dk(MUD,.35)) for i in range(5)];c.restore()
    else:
        c.save();c.rectangle(-700,-1200,700+max(-690,min(700,bx)),1400);c.clip();coat(MUD);c.restore()
        lo=max(-690,min(700,bx));hi=max(-690,min(700,wx)) if t<10.9 else -690
        if t<10.9:
            c.save();c.rectangle(lo,-1200,max(1,hi-lo),1400);c.clip();coat(FOAM,1);c.restore()
            c.save();c.rectangle(hi,-1200,1400,1400);c.clip();clean();c.restore()
        else: clean()
    hole=back(P(t,1.45,1.95)) if not again else back(P(t,22.95,23.4))
    if hole>.02 and (again or bx>150):
        cabwin(c,driver,0,min(1,hole)*.999)
    elif hole>.02 and wx>250 and t<10.9: cabwin(c,driver,1)
    sw=P(t,1.35,2.35) if not again else P(t,22.85,23.6)
    if 0<sw<1 : a=-1.1+1.5*S(PI*2*sw)**2;line(c,[(262,-262),(262+130*S(a*.8),-262-130*math.cos(a*.8))],11,INK)
    # roof
    c.save();c.translate(0,-512)
    pop=lambda T:(not again) and t>=T
    wd=lambda T:P(t,12.5,13.2)*(.35+.65*P(t,T-.6,T)) if not again else 0
    ey=lambda a:back(P(t,a,a+.2))*(1-P(t,a+1.3,a+1.45)) if t<4 else(1 if 12.7<t<16 or again and t>22.75 else(back(P(t,6.2,6.4))*(1-P(t,7.6,7.7))))
    if pop(T_CONE): 
        q=back(P(t,T_CONE,T_CONE+.35));D.shadow=NONE;at(c,-103,-4,.86*max(.05,q),lambda:icecream(c,1,.05*S(t*5)))
        el(c,-103,-4,46,14,PINK)
    else: lump(c,-103,100,285,t,1.7,0,wd(T_CONE))
    D.shadow=NONE
    if pop(T_FROG):
        hop=jump(t,T_FROG,.6,170)+(60*abs(S(PI*t/.5)) if T_CONE<t<19.3 else 0);at(c,-292,-6,.92,lambda:frog(c,0,0,hop,t,squash(t,T_FROG+.6,.2),"open" if T_FROG<t<T_FROG+.8 or t>T_CONE else "smile",.6 if hop>20 else 0))
    else: lump(c,-292,100,165,t,.4,ey(2.35),wd(T_FROG),-.6 if t<4 else .8*S(t*2))
    if pop(T_DUCK):
        hop=jump(t,T_DUCK,.6,150)+(60*abs(S(PI*t/.5+1)) if T_CONE<t<19.3 else 0);qk=max(S(PI*P(t,a,a+.3)) for a in(13.9,14.25,16.5,17,20.4,20.75))
        at(c,92,-6,.88,lambda:duck(c,0,0,hop,t,squash(t,T_DUCK+.6,.2),qk,.05*S(t*6),.6*abs(S(t*14)) if hop>15 else 0))
    else: lump(c,92,105,215,t,2.6,ey(2.6),wd(T_DUCK),.6 if t<4 else .8*S(t*2+1))
    D.shadow=SHD;c.restore()
    if again:                                        # berry peeks out of the mud too
        k=back(P(t,22.7,22.9))*blink(t,1)
        for d in(-1,1): el(c,-125+d*32,-370,24,28*k,(1,1,1));el(c,-125+d*32+5*S(t*2),-366,12,15*k,INK)
    c.restore()
    chunks(c,tx,1180,t-.72,1.2,300);chunks(c,tx+92,980,t-T_DUCK);chunks(c,tx-292,1000,t-T_FROG);chunks(c,tx-103,900,t-T_CONE,1.3,0);chunks(c,tx+260,1270,t-1.6,.5,0,8)
    if 0<P(t,T_HIT-.12,T_HIT+.6)<1:
        for q in range(3): chunks(c,tx+240-q*200,1600,(t-T_HIT+.12-q*.06)*.8,1.5,0)
    # wash stations in front of the truck
    if -300<xb<W+300:
        brush(c,xb,t)
        if -520<bx<520:
            for i in range(22):
                u=(t*1.4+i*.31)%1;s=1 if i%2 else -1;el(c,xb+s*(90+150*u),1600-(i*97)%640-60*u,26*(1-u)+5,26*(1-u)+5,(1,1,1),.95)
    shower(c,xw,t,shw)
    if 11<t<16.8: horn(c,xh,t,P(t,12.2,12.7)*(1-P(t,16,16.5)));wind(c,xh-30,t,P(t,12.4,12.8)*(1-P(t,15.9,16.2)))
    for wx_,ph,r in BB:                             # floating soap bubbles
        x=wx_-cm+25*S(t*1.3+ph*9);u=(t*.16+ph)%1
        if -40<x<W+40 and 4.6<t<19.9: bubble(c,x,1650-u*1150,r*min(1,(t-4.6)*2))
    # berry on the pavement
    def bcone(x,y,k): at(c,x,y,k,lambda:icecream(c,1,.06*S(t*6)))
    if t<4.6:
        bxx=870-cm-540;by=jump(t,.85,.45,120)+jump(t,3.3,.4,90);at(c,bxx+0,1800,1.15,lambda:berry(c,0,0,by,t,squash(t,1.3,.15),"o" if .7<t<3.1 else "open",-.10 if .8<t<1.6 else 0))
    if 16.75<t<19.7:
        k=P(t,16.75,17.5);bxx=lerp(-160,215,sm(k));hop=70*abs(S(PI*k*2.5)) if k<1 else 0;m="open"
        if t>18.35: hop=45*abs(S(PI*(t-18.35)/.5));m="joy"
        if t>19.1: u=P(t,19.1,19.6);hop=jump(t,19.1,.5,330)
        else: u=0
        x=lerp(bxx,420,u);y=lerp(1800,1335,u);s=lerp(1.15,.72,u);at(c,x,y,s,lambda:berry(c,0,0,hop,t,squash(t,17.5,.15),m,0))
        if t>18.3: at(c,x+105*s,y-(hop+70)*s,.42*s/1.15,lambda:icecream(c))
    if 17.75<t<=18.3: u=sm(P(t,17.8,18.3));bcone(lerp(390,336,u),lerp(1330,1720,u)-4*150*u*(1-u),lerp(.34,.42,u))
    # sparkles and confetti
    for i,(x,y,ph) in enumerate(STARS):
        for a,b in((10.6,12.2),(16.1,19.5)):
            if a<t<b: u=((t-a)*.9+ph)%1;star(c,tx+x,G+y,58*S(PI*u),(1,1,1),.95);star(c,tx+x,G+y,30*S(PI*u),YEL)
    if t>T_CONE:
        for x0,y0,v,cc,p,s in CF:
            yy=y0+v*(t-T_CONE)*1.15
            if -30<yy<H and t<T_HIT: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.new_path();c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    mudwave(c,t)
    word(c,"What is under",t,.12,3.4,R6,150,250);word(c,"the MUD?",t,.55,3.4,[(.58,.34,.18)],200,440)
    word(c,"Scrub, scrub!",t,4.75,7.1,[PINK,BLU,PUR],190,330)
    word(c,"SPLASH!",t,8.0,10.6,[BLU,(.10,.70,.85)],210,330)
    word(c,"WHOOSH!",t,12.2,13.6,[ORG,YEL,PINK],205,330)
    word(c,"DUCK!",t,T_DUCK,T_FROG-.05,[(1,.68,.05)],250,340);word(c,"FROG!",t,T_FROG,15.25,[GRN],250,340);word(c,"And...?",t,15.25,15.98,[PUR,PINK],220,340)
    word(c,"ICE CREAM",t,T_CONE+.05,18.25,R6,190,230);word(c,"TRUCK!",t,T_CONE+.35,18.25,[PINK],210,430)
    word(c,"YUM!",t,18.35,19.75,[PINK,PUR,ORG],260,340)
    word(c,"Uh-oh...",t,20.2,T_HIT+.35,[(.58,.34,.18)],220,340)
    word(c,"AGAIN!",t,23.2,25.6,R6,230,340)
if __name__=="__main__": run.main(frame,A)
