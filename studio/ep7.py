# Episode 7: Plip drives a fire truck. Reusable: firetruck(), ladder(), station(), kitten(), tree(), pal() (any friend with fire helmet), iris().
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,wheel,window,at,helmet,key,cone
SKY=(.16,.60,1);R6=[RED,ORG,YEL,GRN,BLU,PUR];FR=(.92,.20,.20);SIL=(.86,.89,.95);DARK=(.20,.21,.28);KIT=(1,.68,.36)
BASE=blink;SHD=D.shadow;SHUT=lambda t,ph:.1
def txt(c,s,x,y,size,col):
    c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)[4];c.move_to(x-w/2,y);c.set_source_rgb(*col);c.show_text(s)
def badge(c,y,s=1):
    c.move_to(-20*s,y-18*s);c.line_to(20*s,y-18*s);c.curve_to(22*s,y+10*s,8*s,y+20*s,0,y+26*s);c.curve_to(-8*s,y+20*s,-22*s,y+10*s,-20*s,y-18*s);c.close_path();c.set_source_rgb(*YEL);c.fill()
def pal(c,n,x,y,k,t,h=0,sq=0,m="smile",look=(0,0),arms=.2,rot=0,asleep=False,hat=True,tilt=0,q=0,flap=0,air=0):
    D.blink=SHUT if asleep else BASE;D.shadow=(lambda *a:None) if air else SHD
    def f():
        hh=h/k
        if n=="plip":
            plip(c,0,0,hh,SKY,t,sq,look,m,arms,tilt)
            if hat: c.translate(0,-hh-150);c.rotate(tilt);c.translate(0,150);helmet(c,sq,FR);c.scale(1+sq,1-sq);badge(c,-300)
        elif n=="berry":
            berry(c,0,0,hh,t,sq,m)
            if hat: c.translate(0,-hh);helmet(c,sq,FR,74,-242,-168);badge(c,-203,.8)
        elif n=="duck":
            duck(c,0,0,hh,t,sq,q,0,flap)
            if hat: c.translate(-38,-hh);helmet(c,sq,FR,68,-284,-212);badge(c,-246,.8)
        else:
            frog(c,0,0,hh,t,sq,m,1 if rot or tilt else 0,1 if abs(k-1)<.3 else .999)
            if hat: c.translate(0,-hh);helmet(c,sq,FR,70,-222,-160);badge(c,-188,.7)
    at(c,x,y,k,f,rot);D.blink=BASE;D.shadow=SHD
def kitten(c,x,y,k,t,h=0,m="smile",look=(0,0),rot=0,sit=0):
    def f():
        w=.35*S(t*4);c.set_line_width(24);c.set_line_cap(1);c.set_source_rgb(*dk(KIT,.10));c.move_to(52,-34);c.curve_to(120,-30,118,-90,100+40*w,-138);c.stroke()
        el(c,100+40*w,-140,14,14,(1,.96,.88))
        c.save();c.translate(0,-52);c.scale(66,54);c.arc(0,0,1,0,2*PI);c.restore();shade(c,KIT,0,-52,66);c.fill();el(c,0,-40,38,34,(1,.95,.86))
        for d in(-1,1): el(c,d*32,-9,24,13,(1,.95,.86))
        for d in(-1,1):
            c.move_to(d*84,-140);c.line_to(d*76,-222);c.line_to(d*18,-184);c.close_path();c.set_line_join(1);c.set_line_width(12);c.set_source_rgb(*KIT);c.stroke_preserve();c.fill()
            c.move_to(d*72,-160);c.line_to(d*68,-205);c.line_to(d*36,-182);c.close_path();c.set_source_rgb(1,.68,.68);c.fill()
        c.save();c.translate(0,-134);c.scale(90,66);c.arc(0,0,1,0,2*PI);c.restore();shade(c,KIT,0,-134,90);c.fill()
        for i in(-1,0,1): line(c,[(i*20,-192+abs(i)*4),(i*17,-172+abs(i)*3)],9,dk(KIT,.22))
        el(c,0,-108,36,24,(1,.95,.86))
        face(c,0,-138,.72,t,1.7,look,m,(1,.5,.45));el(c,0,-121,9,6,(.95,.42,.45))
        for d in(-1,1):
            for j in(-1,1): line(c,[(d*62,-112+j*6),(d*108,-114+j*14)],4,(1,1,1))
    at(c,x,y-h,k,f,rot)
def ladder(c,x,y,a,L,col=(.70,.74,.83),w=40):
    c.save();c.translate(x,y);c.rotate(a);S0=min(L,470)
    def seg(p,q,ww,cc):
        n=int((q-p)/46)
        for i in range(n+1): X=p+18+46*i;(line(c,[(X,-ww/2),(X,ww/2)],8,dk(cc,.12)) if X<q-6 else None)
        for s in(-1,1): line(c,[(p,s*ww/2),(q,s*ww/2)],11,cc)
    if L>S0: seg(max(0,L-470),L,w-14,(1,.84,.34))
    seg(0,S0,w,col);el(c,0,0,26,26,DARK);el(c,0,0,12,12,SIL);c.restore()
LB=(-262,-352)
def firetruck(c,x,gy,k,t,mv,pas,ang=0,L=470,on=1,bob=0):
    def f():
        el(c,0,6,400,22,(.1,.12,.2),.25);c.translate(0,bob)
        box(c,-372,-262,360,200,22,FR);box(c,-60,-325,435,263,34,FR);rr(c,320,-190,72,128,24);lin(c,-190,-62,lt(FR,.2),dk(FR,.12));c.fill()
        c.rectangle(-372,-166,750,24);c.set_source_rgb(1,1,1);c.fill();c.rectangle(-372,-138,750,9);c.set_source_rgb(*YEL);c.fill()
        for i in range(2):                                    # shutters
            rr(c,-222+0*i,-246,140,72,8) if i==0 else rr(c,-222,-122,60,46,8);c.set_source_rgb(*SIL);c.fill()
        for i in range(4): line(c,[(-214,-234+16*i),(-90,-234+16*i)],4,dk(SIL,.2))
        el(c,-300,-208,46,46,DARK)                            # hose reel
        for r_,cc in((38,(1,.84,.34)),(29,dk(YEL,.18)),(20,(1,.84,.34)),(10,DARK)): el(c,-300,-208,r_,r_,cc)
        for i,(n,mm) in enumerate((("frog","smile"),("berry","open"),("duck","smile"),("plip","open"))):
            wx=-46+105*i;ch=lambda n=n,wx=wx,i=i:(pal(c,n,wx+(48 if n!="duck" else 58),-184+(12 if n=="plip" else 2),.40 if n!="plip" else .36,t,.4*4*abs(S(t*9+i)),0,"open",(.6,0)) if n in pas else None)
            window(c,wx,-306,96,122,ch)
        box(c,346,-88,60,30,12,SIL);el(c,372,-122,15,18,(1,.96,.65));el(c,-364,-110,9,16,(1,.55,.2))
        if on:
            g=.5+.5*S(t*4.2);el(c,300,-346,58+14*g,46+12*g,(.45,.75,1),.12+.22*g)
        rr(c,274,-366,52,44,20);c.set_source_rgb(*mix((.20,.45,.90),(.55,.85,1),(.5+.5*S(t*4.2)) if on else .2));c.fill();rr(c,266,-330,68,12,5);c.set_source_rgb(*DARK);c.fill()
        rr(c,-296,-320,68,62,10);c.set_source_rgb(*dk(SIL,.25));c.fill()
        ladder(c,LB[0],LB[1],ang,L)
        c.translate(0,-bob)
        for q in(-240,232):
            c.arc(q,-62,78,PI,2*PI);c.set_source_rgb(*dk(FR,.35));c.fill();wheel(c,q,-60,60,mv/60)
    at(c,x,gy,k,f)
def wpos(n,x,gy,k): i=["frog","berry","duck","plip"].index(n);return x+(2+105*i)*k,gy-184*k
def tree(c,x,y,t):
    c.move_to(x-44,y);c.curve_to(x-22,y-150,x-26,y-300,x-34,y-480);c.line_to(x+34,y-480);c.curve_to(x+26,y-300,x+22,y-150,x+46,y);c.close_path();c.set_source_rgb(.55,.37,.25);c.fill()
    w=4*S(t*1.5)
    for dx,dy,r in((-115,-520,125),(120,-520,125),(0,-450,150),(-5,-615,160)): el(c,x+dx+w,y+dy+8,r+5,r+5,(.24,.58,.32))
    for dx,dy,r in((-115,-520,125),(120,-520,125),(0,-450,150),(-5,-615,160)): c.arc(x+dx+w,y+dy,r,0,2*PI);shade(c,(.42,.78,.40),x+dx,y+dy,r);c.fill()
    for dx,dy in((-130,-560),(-40,-690),(70,-640),(140,-540),(-60,-480),(60,-450),(10,-570)): c.arc(x+dx+w,y+dy,26,PI*.15,PI*.85);c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(.30,.66,.34);c.stroke()
HC=[(1,.74,.66),(1,.88,.62),(.68,.86,1),(.86,.78,1),(.74,.93,.82),(1,.82,.74)]
def house(c,i,x,base):
    r=random.Random(i*7+1);w=r.randint(190,250);h=r.randint(230,400);col=HC[i%6];y=base-h;box(c,x,y,w,h,8,col)
    if i%2: c.move_to(x-20,y+5);c.line_to(x+w/2,y-105);c.line_to(x+w+20,y+5);c.close_path();c.set_source_rgb(*dk(col,.30));c.fill()
    else: rr(c,x-14,y-18,w+28,30,10);c.set_source_rgb(*dk(col,.30));c.fill()
    for a in range(2):
        for b in range((h-120)//90): rr(c,x+w*(.17+.40*a),y+36+90*b,w*.26,54,8);c.set_source_rgb(1,.98,.84);c.fill();line(c,[(x+w*(.30+.40*a),y+38+90*b),(x+w*(.30+.40*a),y+88+90*b)],4,dk(col,.22))
    rr(c,x+w/2-26,base-86,52,90,12);c.set_source_rgb(*dk(col,.42));c.fill();el(c,x+w/2+13,base-42,5,5,YEL)
def sky(c,t,sun=(890,220),v=0):
    lin(c,0,1300,(.40,.76,1),(.90,.97,1));c.paint();sx,sy=sun
    for x,y,s,q in[(180,210,1,9),(640,150,.7,7),(380,690,.8,8),(1000,620,.7,11)]: cloud(c,(x+q*t-v*.05+200)%(W+400)-200,y,s,1)
    c.save();c.translate(sx,sy);c.rotate(t*.3)
    for i in range(10): c.rotate(PI/5);line(c,[(0,-108),(0,-136-7*S(t*4+i))],18,YEL)
    c.restore();c.save();c.translate(sx,sy);c.arc(0,0,90,0,2*PI);shade(c,YEL,0,0,90);c.fill();face(c,0,-8,.55,t,1);c.restore()
# ------------------------------------------------------------ scene A: the fire station
SL=[("frog",5.35),("berry",5.95),("duck",6.55)];BED=dict(frog=(430,.72),berry=(590,.72),duck=(755,.70))
def station(c,t):
    sky(c,t,(925,140));lin(c,1200,1500,(.62,.86,.56),(.44,.74,.44));hill(c,[1200,1160,1210,1170,1200],0);c.fill()
    box(c,30,690,1020,800,20,(.98,.88,.72));rr(c,10,668,1060,46,16);c.set_source_rgb(*FR);c.fill()
    for i in range(9):
        for j in range(3): rr(c,(48 if j%2 else 80)+112*i,1006+0*j,0,0,0);c.new_path()
    rr(c,90,740,200,750,24);c.set_source_rgb(.36,.30,.42);c.fill()                          # pole shaft
    rr(c,320,740,570,250,24);lin(c,740,990,(.45,.42,.66),(.60,.55,.78));c.fill()             # sleeping room
    c.save();rr(c,320,740,570,250,24);c.clip();c.rectangle(320,962,570,30);c.set_source_rgb(.70,.50,.36);c.fill();el(c,390,800,24,24,(1,.94,.70));el(c,400,794,21,21,(.48,.45,.68));c.restore()
    c.rectangle(250,960,90,30);c.set_source_rgb(.70,.50,.36);c.fill()
    for i,(n,_) in enumerate(SL): pass
    dr=sm(P(t,5.3,6.4));rr(c,325,1062,715,430,16);c.set_source_rgb(.30,.29,.38);c.fill()
    for i in range(3): el(c,470+215*i,1090,40,12,(1,.95,.70),.9)
    line(c,[(190,745),(190,1478)],22,(.95,.78,.30));line(c,[(185,745),(185,1478)],6,(1,.93,.62))
    c.rectangle(330,1003,700,50);c.set_source_rgb(*FR);c.fill();txt(c,"FIRE STATION",680,1042,40,(1,1,1))
    return dr
def bell_(c,t):
    r=.32*S(t*26)*(1 if 3.95<t<5.4 else 0);c.save();c.translate(965,775);line(c,[(0,-20),(0,10)],14,DARK);c.rotate(r)
    c.move_to(-60,100);c.curve_to(-44,80,-52,8,0,4);c.curve_to(52,8,44,80,60,100);c.close_path();shade(c,(1,.76,.18),0,50,60);c.fill();rr(c,-68,94,136,18,9);c.set_source_rgb(.88,.60,.10);c.fill();el(c,0,120,15,15,(.88,.60,.10));c.restore()
    if 3.95<t<5.4:
        for d in(-1,1):
            for q in(0,1):
                c.set_line_width(8);c.set_line_cap(1);c.arc(965,830,84+22*q+6*S(t*20),(-.35 if d>0 else PI-.35),(.35 if d>0 else PI+.35));c.set_source_rgba(1,.62,.1,.9);c.stroke()
def sceneA(c,t):
    dr=station(c,t);lin(c,1480,1920,(.74,.77,.84),(.58,.61,.70));c.rectangle(0,1488,W,500);c.fill();c.rectangle(0,1488,W,12);c.set_source_rgb(.88,.90,.94);c.fill()
    pas=[n for n,a in SL if t>a+1.45]
    if t>8.0: pas.append("plip")
    g=sm(P(t,8.05,8.5));tx=685+1400*P(t,8.45,9.3)**2;k=lerp(.84,.98,g);gy=lerp(1484,1590,g)
    def door():
        c.save();c.rectangle(325,1062,715,430);c.clip();y=1062-430*dr;box(c,325,y,715,430,10,(.93,.36,.30))
        for i in range(6): line(c,[(330,y+66*i+40),(1035,y+66*i+40)],7,(.78,.24,.22))
        for i in range(4): rr(c,365+168*i,y+190,130,66,12);c.set_source_rgb(.72,.90,1);c.fill()
        c.restore()
    if g<=0: firetruck(c,685,1484,.84,t,0,pas,on=t>6.4,bob=0)
    door();bell_(c,t)
    late=[]
    for i,(n,a) in enumerate(SL):
        bx,bk=BED[n];wx,wy=wpos(n,685,1484,.84)
        if t<a:
            aw=t>4.25;h=jump(t,4.25+.08*i,.45,45)+(26*abs(S(t*9+i)) if t>4.8 else 0)
            pal(c,n,bx,966,bk*(1 if aw else 1),t,h,0 if aw else .05*S(t*2.2+i)+.06,"open" if aw else "smile",(0,0),asleep=not aw,hat=True)
            if not aw:
                for q in range(2): u=(t*.45+q*.5+i*.23)%1;c.save();c.translate(bx+35+26*u,800-70*u+20);c.scale(.6+.6*u,.6+.6*u);c.rotate(.2*S(t*2+q));txt(c,"Z",0,0,46,mix((1,1,1),(.7,.75,1),u)) if .05<u<.8 else None;c.restore()
        elif t<a+.25: u=P(t,a,a+.25);pal(c,n,lerp(bx,190,u),966,bk,t,4*20*u*(1-u),0,"open",air=1)
        elif t<a+.8: u=P(t,a+.25,a+.8);pal(c,n,190,lerp(966,1484,u*u*.5+u*.5),bk,t,0,-.06,"open",flap=.6,q=.6,air=1)
        elif t<a+1.45: late.append((n,a,bk,wx,wy))
    for n,a,bk,wx,wy in late:
        if t<a+.95: pal(c,n,190,1484,bk,t,0,squash(t,a+.8,.2),"open")
        else: u=P(t,a+.95,a+1.45);pal(c,n,lerp(190,wx,u),lerp(1484,wy,u),lerp(bk,.36,u),t,4*150*u*(1-u),0,"open",air=1)
    if t<8.0:
        x,y,kk=640,1735,.9;h=0;m="smile";arms=.2*S(t*4);look=(0,0);sq=0
        if t<1: x=lerp(-160,640,sm(P(t,0,1)));h=60*abs(S(t*10));m="open"
        elif t<3: m="open";arms=1.7+.3*S(t*12)
        elif t<3.95: look=(0,-1)
        elif t<5.2: m="o";look=(.8,-1);arms=1.5;h=jump(t,4.0,.5,130);sq=squash(t,4.5,.15)
        elif t<7.35: m="open";look=(-.8,-.6);arms=1.5+.35*S(t*11);h=26*abs(S(t*7))
        else: u=P(t,7.4,8.0);wx,wy=wpos("plip",685,1484,.84);x,y,kk=lerp(640,wx,u),lerp(1735,wy,u),lerp(.9,.32,u);h=4*260*u*(1-u);m="joy";arms=1.9
        pal(c,"plip",x,y,kk,t,h,sq,m,look,arms,air=t>7.4)
    if g>0: firetruck(c,tx,gy,k,t,tx,["frog","berry","duck","plip"],bob=3*S(t*30))
# ------------------------------------------------------------ scene B: the drive
def cam(t):
    v=820
    a=v*min(t-9,3.4)
    if t>12.4: u=min(t-12.4,1.);a+=v*(u-u*u/2)
    if t>16.7: u=min(t-16.7,.8);a+=v*u*u/1.6
    if t>17.5: a+=v*(t-17.5)
    return a
XC=cam(14)+925
def light(c,x,y,red):
    line(c,[(x,y),(x,y-560)],18,(.36,.38,.46));box(c,x-48,y-760,96,215,28,(.25,.26,.34))
    for q,(col,onn) in enumerate(((RED,red),(GRN,not red))):
        yy=y-705+106*q
        if onn: el(c,x,yy,58,58,col,.28)
        el(c,x,yy,37,37,lt(col,.15) if onn else (.38,.38,.44))
def sceneB(c,t):
    m=cam(t);sky(c,t,(150,150),m);lin(c,1100,1400,(.66,.88,.62),(.52,.80,.50))
    c.save();c.translate(-(m*.12)%540-540,0);
    c.move_to(-20,H)
    for i in range(41): X=-20+60*i;c.line_to(X,1120+34*S(X/540*2*PI))
    c.line_to(2400,H);c.close_path();c.fill();c.restore()
    for i in range(int(m*.55/275)-1,int(m*.55/275)+6): house(c,i%23,i*275-m*.55,1320)
    c.rectangle(0,1316,W,70);c.set_source_rgb(.55,.82,.50);c.fill()
    for i in range(int(m*.8/360)-1,int(m*.8/360)+5):
        X=i*360-m*.8;line(c,[(X,1385),(X,1300)],18,(.55,.38,.26));el(c,X,1235,72,82,(.36,.72,.40));el(c,X-18,1215,40,44,(.48,.80,.46))
    c.rectangle(0,1384,W,60);c.set_source_rgb(.86,.86,.88);c.fill();c.rectangle(0,1440,W,14);c.set_source_rgb(.70,.71,.76);c.fill()
    lin(c,1454,1760,(.42,.44,.53),(.36,.38,.47));c.rectangle(0,1454,W,306);c.fill()
    for i in range(-1,7): X=i*220-m%220;rr(c,X,1652,120,16,8);c.set_source_rgb(1,1,1);c.fill()
    X=XC-m
    if -300<X<1500:
        c.rectangle(X-150,1454,290,306);c.set_source_rgb(.40,.42,.51);c.fill()
        for j in range(6): rr(c,X-135+0*j,1464+50*j,260,26,6);c.set_source_rgb(1,1,1);c.fill()
    c.rectangle(0,1760,W,170);c.set_source_rgb(.86,.86,.88);c.fill();c.rectangle(0,1754,W,14);c.set_source_rgb(.70,.71,.76);c.fill();c.rectangle(0,1830,W,120);c.set_source_rgb(.55,.82,.50);c.fill()
    for i in range(int(m/200)-1,int(m/200)+7): flower(c,i*200-m+60,1890+14*(i%2),1,t+20,i)
    if -200<X<1400: light(c,X+92,1420,12.0<t<16.4)
    tx=lerp(-460,400,sm(P(t,9.0,10.0)));st=13.4<t<16.7
    firetruck(c,tx,1625,.92,t,m,["frog","berry","duck","plip"],bob=(1.2*S(t*18) if st else 5*abs(S(t*11))),on=1)
    if 12.6<t<13.6:
        for i in range(8): u=(t*1.7+i/8)%1;el(c,tx-240-120*u,1620-40*u,10+26*u,9+20*u,(1,1,1),.6*(1-u)*S(PI*P(t,12.6,13.6)))
    for i in range(3):                                         # ducklings cross the road
        a=13.35+.42*i;u=P(t,a,a+2.0)
        if t>a-.5 or -200<X<1400:
            hop=22*abs(S(t*11+i)) if 0<u<1 else 6*abs(S(t*5+i));yy=lerp(1428,1800,u);xx=X-55+74*i-10*u;kk=lerp(.40,.50,u)
            q=1 if (i==2 and 15.0<t<15.35) else 0
            at(c,xx,yy,kk,lambda:duck(c,0,0,hop,t,0,q,.08*S(t*11+i) if 0<u<1 else 0,.3*abs(S(t*11)) if 0<u<1 else 0))
# ------------------------------------------------------------ scene C: the rescue
TX,GY,TK=375,1500,.85;KP=(800,742);TIP=(672,800)
B0=(TX+LB[0]*TK,GY+LB[1]*TK);ANG=math.atan2(TIP[1]-B0[1],TIP[0]-B0[0]);LL=math.hypot(TIP[0]-B0[0],TIP[1]-B0[1])/TK
N0=(445,1524);Q1=(560,520);FP=(800,752)
def arc(u): return tuple((1-u)**2*a+2*u*(1-u)*b+u*u*d for a,b,d in zip(N0,Q1,FP))
def drops(c,x,y,d,n=22,r0=15,sp=1,col=BLU):
    if 0<=d<1:
        for i in range(n): a=PI+PI*(i+.5)/n;v=(300+190*((i*37)%7)/7)*sp;el(c,x+v*math.cos(a)*d,y+v*1.35*S(a)*d+950*d*d*sp,r0*(1-d)+1,r0*(1-d)+1,mix(col,(.75,.93,1),(i%4)/4))
def sceneC(c,t):
    sky(c,t,(150,150))
    rk=sm(P(t,36.2,37.3))
    if rk>0:
        for i,col in enumerate(R6): c.set_line_width(34);c.set_line_cap(0);c.set_source_rgba(*col,.92);c.arc(540,1290,560-33*i,PI,PI+PI*rk);c.stroke()
    lin(c,1200,1500,(.66,.88,.62),(.50,.78,.48));hill(c,[1220,1170,1230,1180,1215],0);c.fill()
    for i,x in enumerate((20,250,480)): house(c,[2,5,3][i],x,1345)
    lin(c,1330,1920,(.60,.87,.50),(.36,.71,.38));hill(c,[1345,1330,1342,1326,1340],0);c.fill()
    c.move_to(-20,1455);c.line_to(1100,1455);c.line_to(1100,1530);c.line_to(-20,1530);c.close_path();c.set_source_rgb(.62,.64,.72);c.fill()
    for x,y in[(50,1600),(1030,1610),(960,1850),(120,1860),(560,1880),(640,1590)]: flower(c,x,y+30,1,t+20,x)
    tree(c,810,1470,t)
    tx=lerp(-700,TX,1-(1-P(t,18.0,19.4))**2.2)
    pas=["frog","berry","duck","plip"]
    if t>21.0: pas.remove("plip")
    outs={"berry":29.0,"duck":29.35,"frog":29.7}
    for n,a in outs.items():
        if t>a: pas.remove(n)
    up=sm(P(t,22.0,22.9));ex=sm(P(t,22.9,24.3));dn=0
    ang=ANG*up;L=lerp(470,LL,ex)
    firetruck(c,tx,GY,TK,t,tx,pas,ang,L,on=t<30,bob=0 if t>19.3 else 3*abs(S(t*12)))
    bx=tx+LB[0]*TK;pt=lambda u:(bx+LL*TK*u*math.cos(ANG),B0[1]+LL*TK*u*S(ANG))
    # kitten waiting on the tree
    kk=.62
    if t<27.4:
        m="sad" if t<24.6 else("o" if t<26.6 else "smile")
        if 19.5<t<19.9 or 20.3<t<20.7: m="open"
        kitten(c,KP[0]+(2*S(t*22) if t<21 else 0),KP[1],kk,t,jump(t,26.6,.35,30),m,(-.7,.7) if t>19 else (-.8,.3))
    # Plip
    x,y,k=None,None,None;h=0;rot=0;m="open";look=(.4,-.8);arms=.4;sq=0;head=False
    if 21.0<=t<21.75:
        u=P(t,21.0,21.75);w=wpos("plip",TX,GY,TK);p=pt(.10);x,y,k=lerp(w[0],p[0],u),lerp(w[1],B0[1]-14,u),lerp(.34,.5,u);h=4*190*u*(1-u);m="joy";arms=1.9
    elif 21.75<=t<24.6: x,y,k=pt(.10)[0],lerp(B0[1]-14,pt(.10)[1]-10,up),.5;look=(.8,-.9);sq=squash(t,21.75,.2);arms=1.6+.3*S(t*8) if t<24 else .5
    elif 24.6<=t<26.4:
        q=(t-24.6)/.6;i=min(2,int(q));u=(i+sm(min(1,(q-i)*1.35)))/3;u=lerp(.10,.93,u);x,y=pt(u);y-=10;k=.5;h=16*abs(S(PI*q*3));arms=1.4+.5*S(t*21);look=(.7,-1)
    elif 26.4<=t<28.5: x,y=pt(.93);y-=10;k=.5;look=(1,-.3) if t<27.9 else (0,-1);arms=1.7+(.25*S(t*14) if t<27.3 else 0);head=t>=27.95;m="open" if t<27.9 else "joy";sq=squash(t,27.95,.2)
    elif 28.5<=t<29.5: u=1-P(t,28.5,29.5)**1.5;x,y=pt(lerp(.10,.93,u));y-=10;k=.5;m="joy";arms=1.9;head=True;rot=.12
    elif 29.5<=t<30.15: u=P(t,29.5,30.15);p=pt(.10);x,y,k=lerp(p[0],255,u),lerp(p[1]-10,1735,u),lerp(.5,.84,u);h=4*120*u*(1-u);m="joy";arms=1.9;head=True
    elif t>=30.15:
        x,y,k=255,1735,.84;head=True;sq=squash(t,30.15,.18);arms=1.6+.3*S(t*10);look=(0,0)
        if 31.5<t<33.0: look=(1,-1);m="o";arms=.5
        elif 33.0<=t<36.1: look=(1,-.7);m="open";arms=.9
        elif t>36.4: h=60*abs(S(PI*(t-36)/.5));m="joy" if t<38.4 else "open";arms=1.8+.35*S(t*11)
    def catch():
        if head:
            top=(-352*(1-sq))*k;kitten(c,x+(rot*180 if rot else 0),y-h+top+12,lerp(.5,.6,P(t,29.5,30.15)),t,6*abs(S(t*6)) if t<36.4 else 14*abs(S(t*8)),"open" if 28.4<t<31.4 or t>36.2 else("o" if 31.5<t<33 else "smile"),(.8,-.6) if 31.5<t<36 else (0,0))
        elif 27.4<=t<27.95:
            u=P(t,27.4,27.95);kitten(c,lerp(KP[0],x,u),lerp(KP[1],y-352*k+12,u),lerp(kk,.5,u),t,4*75*u*(1-u),"open")
    # frog on top of the tree
    FH=(715,1700)
    ride=P(t,34.5,35.75)
    if 31.95<=t<34.5: pal(c,"frog",FP[0],FP[1],.72,t,jump(t,32.35,.4,40)+jump(t,33.0,.4,40),squash(t,31.95,.25),"open" if t<33.4 else "smile",air=1)
    if x and t<30.15: pal(c,"plip",x,y,k,t,h,sq,m,look,arms,rot,air=1);catch()
    # hose, water jet
    if 32.6<t<36.35:
        rl=(TX-300*TK,GY-208*TK);hk=sm(P(t,32.6,33.0))*(1-sm(P(t,36.05,36.35)))
        c.set_line_width(26*hk);c.set_line_cap(1);c.set_source_rgb(*dk(YEL,.10));c.move_to(*rl);c.curve_to(30,1560,60,1830,250,1700);c.curve_to(310,1680,360,1640,386,1600);c.stroke()
    w1=P(t,33.3,33.95);w2=P(t,35.75,36.15)
    if w1>0 and w2<1:
        pts=[arc(lerp(w2,w1,i/40)) for i in range(41)]
        for w,cc,al in((66,(.34,.68,.98),.85),(42,(.60,.86,1),.95),(12,(1,1,1),.9)):
            c.set_line_width(w+5*S(t*20));c.set_line_cap(1);c.set_line_join(1);c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.set_source_rgba(*cc,al);c.stroke()
        for i in range(34):
            u=(t*1.1+i/34)%1
            if w2<u<w1: p=arc(u);r=8+7*S(i*2.3)**2;el(c,p[0]+34*S(i*4.1),p[1]+34*S(i*2.7+1),r,r,(.80,.95,1),.95)
        if w1>=1 and w2<=0:
            for i in range(12): u=(t*2+i/12)%1;a=i*2.4;el(c,FP[0]+130*u*math.cos(a),FP[1]+20-90*u*abs(S(a))+150*u*u,12*(1-u)+2,12*(1-u)+2,(.62,.87,1),.9)
    if 34.5<=t<35.75:
        u=1-ride**1.25*.90;p=arc(u);q=arc(max(0,u-.03));pal(c,"frog",p[0],p[1]-6,.76,t,0,0,"open",rot=.28*S(PI*ride)*-1,air=1)
    # puddle
    if t>36.12: pk=back(P(t,36.1,36.5));el(c,FH[0],FH[1]+8,165*pk,34*pk,(.35,.70,.97));el(c,FH[0],FH[1]+3,140*pk,25*pk,(.60,.86,1))
    items=[]
    if t>=30.15: items.append((1735,"p"))
    HM=dict(berry=(505,1805),duck=(950,1800),frog=FH)
    for n,a in outs.items():
        if t>a: items.append((HM[n][1],n))
    for _,n in sorted(items):
        if n=="p":
            pal(c,"plip",x,y,k,t,h,sq,m,look,arms);catch()
            if 32.6<t<36.3:
                nk=max(.01,back(P(t,32.6,32.95))*(1-P(t,36.1,36.3)));at(c,392,1592,nk,lambda:(box(c,-22,-70,44,96,12,FR),box(c,-32,-88,64,24,8,YEL),line(c,[(-24,34),(-4,4)],32,dk(SKY,.12))),.68);
            continue
        a=outs[n];hx,hy=HM[n];wx,wy=wpos(n,TX,GY,TK);k0=.92;u=P(t,a,a+.65);hp=0;mm="open";lk=(0,0);fl=0;q=0;s=0
        if u<1: X_,Y_,K_=lerp(wx,hx,u),lerp(wy,hy,u),lerp(.34,k0,u);hp=4*170*u*(1-u)
        else:
            X_,Y_,K_=hx,hy,k0;s=squash(t,a+.65,.16)
            if t<31.2 or t>36.4: hp=48*abs(S(PI*(t-36)/.5+(n=="duck")*1.2+(n=="berry")*.6));fl=.5*abs(S(t*12)) if n=="duck" else 0
            else: mm="smile"
        if n=="frog":
            if 31.2<=t<31.95: u=P(t,31.2,31.95);X_,Y_,K_=lerp(hx,FP[0],u),lerp(hy,FP[1],u),lerp(k0,.72,u);hp=4*180*u*(1-u);mm="open"
            elif 31.95<=t<35.75: continue
            elif 35.75<=t<36.1: p=arc(.10);u=P(t,35.75,36.1);X_,Y_,K_=lerp(p[0],hx,u),lerp(p[1],hy,u),lerp(.76,k0,u);hp=4*120*u*(1-u);mm="open"
            elif t>=36.1: s=squash(t,36.1,.25)
        if n=="duck": q=1 if 32.1<t<32.4 or 37<t<37.3 or 38<t<38.3 else 0
        pal(c,n,X_,Y_,K_,t,hp,s,mm,lk,flap=fl,q=q,air=u<1 or(n=='frog' and 31.2<t<36.1))
    drops(c,FH[0],FH[1],t-36.1,26,22,1.5)
    if t>36.6:
        for x0,y0,v,cc,p,s in CONF[:70]:
            yy=y0+v*(t-36.6)*1.6
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*2+p);c.scale(1,abs(S(t*3+p))+.15);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
def iris(c,t,t0,x,y,col):
    d=abs(t-t0)
    if d>=.4:return
    r=1500*sm(d/.4);c.rectangle(0,0,W,H);c.new_sub_path()
    if r>1:c.arc_negative(x,y,r,2*PI,0)
    c.set_source_rgb(*col);c.fill()
def frame(c,t):
    c.new_path();(sceneA if t<9.1 else sceneB if t<18.1 else sceneC)(c,t);c.new_path()
    iris(c,t,9.1,540,1250,FR);iris(c,t,18.1,540,1250,YEL)
    word(c,"Plip drives a",t,.3,3.7,[BLU],140,385);word(c,"FIRE TRUCK!",t,.8,3.7,[RED,ORG],185,580)
    word(c,"DING! DING!",t,3.95,5.3,[(1,.66,.08)],190,480);word(c,"SLIDE!",t,5.5,7.5,R6,240,500)
    word(c,"WEE-OO!",t,10.0,11.0,[RED],230,500);word(c,"WEE-OO!",t,11.1,12.2,[BLU],230,500)
    word(c,"STOP!",t,12.8,14.9,[RED],280,520);word(c,"Quack!",t,15.0,16.2,[(1,.62,.08)],210,500);word(c,"GO!",t,16.4,17.9,[(.25,.70,.30)],330,540)
    word(c,"Meow!",t,19.5,21.2,[(1,.52,.20)],240,480);word(c,"LADDER",t,22.0,24.4,[RED],220,480)
    for i in range(3): word(c,"UP!",t,24.6+.6*i,25.18+.6*i+(.2 if i==2 else 0),[[BLU,GRN,ORG][i]],270,500)
    word(c,"HOP!",t,27.3,28.5,[PUR],240,420);word(c,"SAFE!",t,29.6,31.3,[(.25,.70,.30)],270,500)
    word(c,"Ribbit?",t,32.0,33.2,[(.25,.70,.30)],220,480);word(c,"WATER!",t,33.4,35.9,[BLU],230,480)
    word(c,"HOORAY!",t,36.3,38.5,R6,220,470);word(c,"Well done,",t,38.6,42,[RED,ORG],160,400);word(c,"team!",t,38.9,42,R6,200,590)
if __name__=="__main__": run.main(frame,A)
