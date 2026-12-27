import sys,os,subprocess,random
A=sys.argv[:];sys.argv=["x"]
import draw as D
from draw import *
sys.argv=A;SKY=(.16,.60,1);YM=(1,.74,.10);DARK=(.20,.21,.28);G=1440
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-PI/2,0);c.arc(x+w-r,y+h-r,r,0,PI/2);c.arc(x+r,y+h-r,r,PI/2,PI);c.arc(x+r,y+r,r,PI,1.5*PI);c.close_path()
def box(c,x,y,w,h,r,col):
    rr(c,x,y,w,h,r);lin(c,y,y+h,lt(col,.22),dk(col,.10));c.fill()
def line(c,pts,w,col,cap=1):
    c.set_line_cap(cap);c.set_line_join(1);c.set_line_width(w);c.set_source_rgb(*col);c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.stroke()
def wheel(c,x,y,r,a):
    el(c,x,y,r,r,DARK);el(c,x,y,r*.58,r*.58,(.82,.84,.9))
    for i in range(5): el(c,x+r*.34*math.cos(a+i*1.257),y+r*.34*S(a+i*1.257),r*.09,r*.09,DARK)
def window(c,x,y,w,h,fn):
    rr(c,x,y,w,h,16);c.set_source_rgb(.70,.90,1);c.fill_preserve();c.save();c.clip();fn();c.restore();rr(c,x,y,w,h,16);c.set_line_width(8);c.set_source_rgb(*DARK);c.stroke()
def at(c,x,y,k,fn,rot=0): c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);fn();c.restore()
def helmet(c,sq=0,col=YM,w=92,top=-362,base=-250):
    c.save();c.scale(1+sq,1-sq);c.move_to(-w,base);c.curve_to(-w,top-20,w,top-20,w,base);c.close_path();shade(c,col,0,(top+base)/2,w);c.fill()
    rr(c,-15,top+3,30,base-top-8,14);c.set_source_rgb(*lt(col,.45));c.fill();rr(c,-w-24,base-13,2*w+48,27,13);c.set_source_rgb(*dk(col,.10));c.fill();c.restore()
def hero(c,x,y,h,t,sq,look,m,arms,tilt,k=.9,ham=0):
    def f():
        plip(c,0,0,h,SKY,t,sq,look,m,arms,tilt)
        c.save();c.translate(0,-h-150);c.rotate(tilt);c.translate(0,150);helmet(c,sq)
        if ham: 
            c.translate(150,-150);c.rotate(-.1+1.15*ham);line(c,[(0,20),(0,-120)],20,(.70,.47,.28));box(c,-52,-165,104,54,12,(.55,.60,.70))
        c.restore()
    at(c,x,y,k,f)
def digger(c,x,t,bx,by,ba,load,mv):
    el(c,x,G+4,190,20,(.2,.15,.1),.25)
    rr(c,x-160,G-74,320,74,37);c.set_source_rgb(*DARK);c.fill()
    for i in range(4): wheel(c,x-114+76*i,G-37,27,-mv/27)
    box(c,x-40,G-205,200,135,30,YM);box(c,x+95,G-190,75,105,24,dk(YM,.3));rr(c,x-20,G-120,120,14,7);c.set_source_rgb(*DARK);c.fill()
    box(c,x-105,G-340,150,265,26,YM);window(c,x-88,G-322,116,128,lambda:at(c,x-30,G-190,.56,lambda:(berry(c,0,0,4*abs(S(t*9)),t,0,"open"),c.translate(0,-0),helmet(c,0,(1,.45,.25),74,-232,-160))))
    px,py=x-60,G-150;L1,L2=330,265;dx,dy=bx-px,by-py;d=min(math.hypot(dx,dy),L1+L2-4);a=math.atan2(dy,dx);q=math.acos(max(-1,min(1,(L1*L1+d*d-L2*L2)/(2*L1*d))))
    ex,ey=px+L1*math.cos(a+q),py+L1*S(a+q);bx,by=px+d*math.cos(a),py+d*S(a)
    line(c,[(px,py),(ex,ey)],52,dk(YM,.10));line(c,[(px,py),(ex,ey)],30,lt(YM,.2));line(c,[(ex,ey),(bx,by)],40,dk(YM,.10));line(c,[(ex,ey),(bx,by)],22,lt(YM,.2))
    for p in((px,py),(ex,ey),(bx,by)): el(c,*p,17,17,DARK)
    c.save();c.translate(bx,by);c.rotate(ba)
    if load>0: el(c,-34,16,52*load,34*load,(.50,.33,.20))
    c.move_to(18,-14);c.line_to(-92,2);c.curve_to(-90,75,-20,92,24,52);c.close_path();shade(c,(.52,.56,.66),-30,30,70);c.fill()
    for i in range(3): c.move_to(-92+6*i,0+14*i);c.line_to(-114+6*i,4+16*i);c.line_to(-88+6*i,15+14*i);c.close_path();c.set_source_rgb(.85,.87,.92);c.fill()
    c.restore()
def truck(c,x,t,tip,load,mv):
    RT=(.93,.28,.26);el(c,x,G+4,260,20,(.2,.15,.1),.25)
    c.save();c.translate(x-190,G-112);c.rotate(-tip)
    if load>0:
        c.save();c.scale(1,load);c.move_to(-20,-120);c.curve_to(60,-230,190,-230,280,-120);c.close_path();shade(c,(.97,.83,.52),130,-140,140);c.fill();c.restore()
    c.move_to(-10,0);c.line_to(262,0);c.line_to(292,-140);c.line_to(-48,-140);c.close_path();lin(c,-140,0,lt(YM,.2),dk(YM,.12));c.fill()
    for i in range(4): line(c,[(30+62*i,-14),(30+62*i,-122)],9,dk(YM,.18))
    c.restore()
    if tip>.05: line(c,[(x-30,G-100),(x-190+190*math.cos(tip),G-112-190*S(tip))],20,(.7,.73,.8))
    box(c,x-205,G-112,425,40,14,DARK);box(c,x+90,G-290,160,215,30,RT);box(c,x+200,G-175,75,100,20,RT);el(c,x+262,G-125,13,15,(1,.95,.6))
    window(c,x+108,G-270,122,108,lambda:at(c,x+178,G-126,.5,lambda:(duck(c,0,0,4*abs(S(t*9)),t,0),c.translate(-38,0),helmet(c,0,(.35,.75,.95),66,-278,-208))))
    for q in(-130,-25,170): wheel(c,x+q,G-46,46,mv/46)
def lattice(c,x0,y0,x1,y1,w,col,n):
    dx,dy=x1-x0,y1-y0;d=math.hypot(dx,dy) or 1;nx,ny=-dy/d*w/2,dx/d*w/2
    for s in(-1,1): line(c,[(x0+s*nx,y0+s*ny),(x1+s*nx,y1+s*ny)],11,col)
    p=[(x0+dx*i/n+(1 if i%2 else -1)*nx,y0+dy*i/n+(1 if i%2 else -1)*ny) for i in range(n+1)];line(c,p,8,col)
def crane(c,x,t,up,out,tx,hy):
    OR=(1,.50,.14);el(c,x-20,G+4,210,18,(.2,.15,.1),.25);box(c,x-190,G-110,380,62,18,OR)
    for q in(-140,-60,60,140): wheel(c,x+q,G-38,38,x/38)
    if up<=0:return
    ty=lerp(G-110,700,up);lattice(c,x+40,G-105,x+40,ty,58,OR,max(2,int(14*up)))
    if out>0:
        jx=lerp(x+40,-60,out);lattice(c,x+80,ty,jx,ty,40,OR,max(2,int(26*out)));line(c,[(x+40,ty-90*out),(lerp(x+40,300,out),ty-16)],6,DARK)
        if tx is not None: box(c,tx-32,ty+16,64,26,8,DARK);line(c,[(tx,ty+36),(tx,hy)],6,DARK);el(c,tx,hy,13,16,(.95,.78,.2))
    box(c,x-28,ty-12,134,140,22,OR);window(c,x-14,ty+4,106,92,lambda:at(c,x+40,ty+106,.55,lambda:frog(c,0,0,0,t,0,"open")))
def tower(c,dx,dy,flag=0,t=0):
    c.save();c.translate(dx,dy)
    for x in(772,908): box(c,x-13,800,26,G-800,10,(.92,.30,.32))
    for i in range(5): line(c,[(912,1020+82*i),(985,1020+82*i)],15,(.98,.80,.25))
    line(c,[(985,985),(985,G)],18,(.30,.62,.95))
    box(c,745,975,190,34,12,(.30,.62,.95))
    for i in range(4): line(c,[(800+27*i,975),(800+27*i,905)],9,(.98,.80,.25))
    line(c,[(785,903),(895,903)],13,(.98,.80,.25))
    c.move_to(715,815);c.curve_to(760,780,810,730,840,690);c.curve_to(870,730,920,780,965,815);c.close_path();shade(c,(.60,.42,.92),840,770,120);c.fill()
    if flag>0:
        line(c,[(840,692),(840,692-105*flag)],9,(.85,.87,.92))
        for i,col in enumerate([RED,YEL,GRN,BLU]):
            y=692-105*flag+15*i;w=6*S(t*7);c.move_to(843,y);c.curve_to(875,y-12+w,900,y+12-w,935*1.0,y+w);c.line_to(935,y+16+w);c.curve_to(900,y+28-w,875,y+4+w,843,y+16);c.close_path();c.set_source_rgb(*col);c.fill()
    c.restore()
BZ=((765,985),(650,985),(615,1395),(452,1402))
def bz(u): return tuple(sum(k*p[i] for k,p in zip(((1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3),BZ)) for i in(0,1))
def slide(c,dx,dy):
    c.save();c.translate(dx,dy);line(c,[(600,1300),(600,G)],20,(.92,.30,.32))
    for w,col,o in((62,(.05,.62,.62),0),(40,(.25,.86,.80),0),(10,(.75,1,.95),-10)):
        c.set_line_width(w);c.set_line_cap(1);c.set_source_rgb(*col);c.move_to(BZ[0][0],BZ[0][1]+o);c.curve_to(BZ[1][0],BZ[1][1]+o,BZ[2][0],BZ[2][1]+o,BZ[3][0],BZ[3][1]+o);c.stroke()
    c.restore()
def cone(c,x,y,k=1):
    def f():
        c.move_to(-38,-10);c.line_to(-9,-104);c.line_to(9,-104);c.line_to(38,-10);c.close_path();c.set_source_rgb(1,.48,.12);c.fill();c.move_to(-28,-42);c.line_to(-19,-70);c.line_to(19,-70);c.line_to(28,-42);c.close_path();c.set_source_rgb(1,1,1);c.fill();rr(c,-52,-14,104,18,8);c.set_source_rgb(.9,.38,.08);c.fill()
    at(c,x,y,k,f)
rnd=random.Random(9);PEB=[(rnd.uniform(0,W),rnd.uniform(1480,1910),rnd.uniform(4,12)) for _ in range(60)]
CF=[(rnd.uniform(0,W),rnd.uniform(-1300,0),rnd.uniform(270,420),rnd.choice([RED,YEL,GRN,BLU,ORG,PUR]),rnd.uniform(0,6),rnd.uniform(11,18)) for _ in range(80)]
DIG=[6.6,8.2,9.8];SL=[("frog",27.3),("duck",29.1),("berry",30.9),("plip",32.7)]
HOME=dict(frog=(175,1690),duck=(915,1700),berry=(385,1735),plip=(640,1700))
def key(t,ks):
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b: u=sm(P(t,a,b));return [lerp(m,n,u) for m,n in zip(p,q)]
    return list(ks[-1][1])
def frame(c,t):
    D.blink=blink
    g=C.LinearGradient(0,0,0,1250);g.add_color_stop_rgb(0,.36,.72,1);g.add_color_stop_rgb(.6,.74,.92,1);g.add_color_stop_rgb(1,1,.95,.82);c.set_source(g);c.paint()
    c.save();c.translate(170,235);c.rotate(t*.3)
    for i in range(10): c.rotate(PI/5);line(c,[(0,-112),(0,-140-7*S(t*4+i))],18,YEL)
    c.restore();c.save();c.translate(170,235);c.arc(0,0,94,0,2*PI);shade(c,YEL,0,0,94);c.fill();face(c,0,-8,.58,t,1);c.restore()
    for x,y,s,v in[(560,190,1,9),(980,330,.8,7),(330,700,.8,8),(800,640,.6,11)]: cloud(c,(x+v*t+200)%(W+400)-200,y,s,1)
    lin(c,1010,1400,(.66,.86,.62),(.50,.76,.50));hill(c,[1120,1040,1130,1050,1110],0);c.fill()
    for i,(x,w,h) in enumerate([(30,120,190),(160,95,130),(330,130,230),(480,95,150),(640,120,180),(1000,110,200)]):
        col=[(1,.72,.66),(1,.86,.62),(.70,.84,1),(.86,.76,1),(1,.80,.72),(.72,.92,.82)][i];y=1270-h;box(c,x,y,w,h+60,6,col);c.move_to(x-12,y+4);c.line_to(x+w/2,y-62);c.line_to(x+w+12,y+4);c.close_path();c.set_source_rgb(*dk(col,.28));c.fill()
        for a in(0,1):
            for b in range(h//75): rr(c,x+w*(.2+.4*a),y+24+68*b,w*.2,34,5);c.set_source_rgb(1,.97,.80);c.fill()
    lin(c,1230,1920,(.93,.76,.52),(.80,.58,.36));hill(c,[1262,1246,1258,1244,1262],0);c.fill()
    for i in range(7): x=40+165*i;line(c,[(x,1250),(x,1345)],14,(.96,.96,1));
    for i in range(14): c.rectangle(-20+82*i,1270,82,34);c.set_source_rgb(*((.95,.32,.28) if i%2 else (1,1,1)));c.fill()
    for x,y,r in PEB: el(c,x,y,r*1.3,r*.6,(.68,.48,.30),.55)
    # pit, sand box, dirt mound
    dk_=sum(P(t,a+.35,a+.7) for a in DIG)/3;sand=sm(P(t,14.2,16.1));frm=back(P(t,16.2,16.8))
    if dk_>0:
        el(c,330,1468,205*dk_,52*dk_,(.42,.27,.16));el(c,330,1474,188*dk_,42*dk_,(.30,.19,.12))
        if sand>0: el(c,330,1476-16*sand,200*sand,48*sand,(.97,.83,.52));el(c,300,1462-16*sand,110*sand,20*sand,(1,.91,.66))
        if frm>0:
            c.save();c.translate(330,1462);c.scale(1,.26);c.arc(0,0,212*frm,0,2*PI);c.restore();c.set_line_width(24);c.set_source_rgb(.74,.48,.27);c.stroke()
    md=sum(P(t,a+1.0,a+1.3) for a in DIG)/3
    if md>0:
        gk=P(t,26.4,27.2);c.move_to(-90,1450);c.curve_to(-30,1450-190*md,90,1450-190*md,165,1450);c.close_path();shade(c,mix((.52,.34,.21),(.45,.78,.42),gk),30,1390,130);c.fill()
        if gk>0:
            for i,(x,y) in enumerate([(20,1370),(75,1395),(-5+130,1432)]): flower(c,x,y+10,gk,t+20,i)
    # crane
    if 16.8<t<26.6:
        cx=lerp(1400,955,sm(P(t,16.8,18)))+lerp(0,520,sm(P(t,25.2,26.5)));up=sm(P(t,18,18.8))*(1-sm(P(t,24.2,25)));ou=sm(P(t,18.5,19.2))*(1-sm(P(t,23.8,24.4)))
        tx=hy=None;sw=0
        if t<21.3: dxT,dyT=key(t,[(19.1,(-1000,-190)),(20.2,(0,-190)),(21,(0,0)),(21.3,(0,0))]);tx,hy=840+dxT,692+dyT
        elif t<23.5: dxS,dyS=key(t,[(21.3,(-900,-190)),(22.4,(0,-190)),(23.2,(0,0)),(23.5,(0,0))]);tx,hy=600+dxS,985+dyS-20
        else: tx,hy=600,lerp(965,800,P(t,23.4,24))
        if t<19.1: tx=None
        crane(c,cx,t,up,ou,tx,hy)
        if 19.1<t<21.3: tower(c,dxT,dyT)
        if 21.3<=t<23.5: tower(c,0,0);line(c,[(600+dxS,960+dyS),(735+dxS,975+dyS)],5,DARK);line(c,[(600+dxS,960+dyS),(560+dxS,1300+dyS)],5,DARK);slide(c,dxS,dyS)
    if t>=23.5: tower(c,0,0,back(P(t,26.2,26.8)),t);slide(c,0,0)
    # digger
    if 4.6<t<13:
        x=lerp(1500,690,sm(P(t,4.8,6.4)))+lerp(0,900,sm(P(t,11.4,12.7)));R=(x-290,1190,.2);b=R;ld=0
        for a in DIG:
            if a-.2<=t<a+1.6: b=key(t,[(a-.2,R),(a+.3,(395,1395,-.5)),(a+.62,(330,1410,.5)),(a+.95,(210,1200,.45)),(a+1.25,(150,1240,-1.1)),(a+1.6,R)]);ld=P(t,a+.35,a+.6)*(1-P(t,a+1.05,a+1.3))
        digger(c,x,t,b[0],b[1],b[2],ld,x)
        for a in DIG:
            for i in range(12):
                u=(t-a-1.05-.02*i)/.45
                if 0<u<1: el(c,85+8*(i%7)-20,lerp(1290,1410,u*u),9+i%4,9+i%4,(.50,.33,.20))
    # dump truck, reversing in
    if 11.8<t<17.4:
        x=lerp(1500,735,sm(P(t,11.9,13.5)))+lerp(0,900,sm(P(t,16.2,17.3)));tip=.72*sm(P(t,13.7,14.7))*(1-sm(P(t,15.7,16.3)));truck(c,x,t,tip,1-P(t,14.2,15.7),x)
        for i in range(90):
            u=(t-14.15-.0165*i)/.5
            if 0<u<1: r=10+8*S(i*3.1)**2;el(c,lerp(525,330+110*S(i*1.9),u),lerp(1300,1460,u*u),r,r,mix((.97,.83,.52),(.86,.68,.38),(i%4)/4))
    cone(c,1010,1545,1);cone(c,60,1575,1.1)
    # confetti behind characters
    if t>26.4:
        for x0,y0,v,cc,p,s in CF:
            yy=y0+v*(t-26.4)*1.2
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    # sliders
    order=[]
    for n,T0 in SL:
        hx,hy=HOME[n];k=1 if n!="plip" else .9;air=0;rot=0;m="open";x=y=None;h=0;sq=0
        if n=="plip" and t<T0-.75: continue
        if t<T0-.75: continue
        s0=(1200,1300,.7) if n!="plip" else (640,1700,.9)
        if t<T0-.15: u=P(t,T0-.75,T0-.15);x,y=lerp(s0[0],780,u),lerp(s0[1],985,u);h=4*170*u*(1-u);k=lerp(s0[2],.58,u)
        elif t<T0: x,y,k=780,985,.58
        elif t<T0+.95: u=P(t,T0,T0+.95)**1.35;x,y=bz(u);x2,y2=bz(min(1,u+.03));y-=14;k=.58;rot=-.35*S(PI*u)
        elif t<T0+1.2: u=P(t,T0+.95,T0+1.2);x,y=lerp(452,335,u),lerp(1390,1470,u);h=4*45*u*(1-u);k=.58
        elif t<T0+1.35: x,y,k=335,1470,.58;sq=.18
        elif t<T0+1.95: u=P(t,T0+1.35,T0+1.95);x,y,k=lerp(335,hx,u),lerp(1470,hy,u),lerp(.58,1 if n!="plip" else .9,u);h=4*200*u*(1-u)
        else: x,y,k=hx,hy,(1 if n!="plip" else .9);sq=squash(t,T0+1.95,.18);h=42*abs(S(PI*t/.6+HOME[n][0]));m="open"
        order.append((1 if t<T0+1.35 else 2,y,n,x,k,h/k,rot,sq,m))
    fin=t>=34.65
    if t<31.95:                                     # Plip as the builder in front
        x,y=640,1700;h=0;sq=0;look=(0,0);m="smile";arms=.2*S(t*4);tilt=0;ham=0
        if t<.9: x=lerp(-200,640,sm(P(t,0,.9)));h=70*abs(S(t*10));m="open"
        elif t<2.2: m="open";arms=1.7+.3*S(t*13)
        elif t<4.7: look=(.6,-1)
        elif t<6.5: look=(1,-.6);m="o" if t<5.6 else "open"
        elif t<11.4:
            look=(-1,-.5)
            for a in DIG: h+=jump(t,a+1.2,.45,70);sq+=squash(t,a+1.65,.1)
            m="open" if any(a+1<t<a+1.7 for a in DIG) else "smile"
        elif t<16.2: look=(.8,-.6) if t<14 else(-1,-.3);m="open";arms=1.6+.35*S(t*8) if t<13.6 else .3
        elif t<18.8: h=jump(t,16.4,.6,110);m="joy" if t<17.2 else "open";look=(.8,-.8);arms=1.5
        elif t<24: look=(-.4 if t<19.8 or 21.3<t<22 else .5,-1);m="o" if t<21 or 21.4<t<23.2 else "open";arms=1.3
        elif t<26.3:
            x=lerp(640,560,sm(P(t,24,24.3)));ham=max(S(PI*P(t,a-.25,a+.12))**2 if a-.25<t<a+.12 else 0 for a in(24.6,25.2,25.8))+.001;m="smile";look=(.8,.2)
        else: x=lerp(560,640,sm(P(t,26.3,26.7)));arms=1.8+.3*S(t*11);m="open";look=(-.5,-.7);h=45*abs(S(PI*t/.6))
        order.append((2,y,"hero",x,.9,h,0,sq,m))
    for _,y,n,x,k,h,rot,sq,m in sorted(order):
        if n=="hero": hero(c,x,y,h,t,sq,look,m,arms,tilt,k,ham)
        elif n=="plip": hero(c,x,y,h,t,sq,(0,0),"joy" if 32.7<t<34.2 or t>37 else "open",1.8+.3*S(t*11),rot,k)
        else: at(c,x,y,k,lambda:{"frog":lambda:frog(c,0,0,h,t,sq,m,0,1 if k==1 else .999),"duck":lambda:duck(c,0,0,h,t,sq,.5 if t<31 else 0,0,.5*abs(S(t*12))),"berry":lambda:berry(c,0,0,h,t,sq,m)}[n](),rot)
    for a in(24.6,25.2,25.8):                       # hammer sparks
        d=t-a
        if 0<=d<.35:
            for i in range(8): r=30+230*d;el(c,805+r*math.cos(i*PI/4),1480+r*S(i*PI/4),13*(1-d/.35),13*(1-d/.35),YEL)
    for _,T0 in SL:
        d=t-T0-1.2
        if 0<=d<.6:
            for i in range(18): aa=PI+PI*(i+.5)/18;el(c,335+330*math.cos(aa)*d,1465+420*S(aa)*d+900*d*d,11*(1-d/.6)+2,11*(1-d/.6)+2,(.97,.83,.52))
    if 2.3<t<4.8:                                   # the plan
        k=back(P(t,2.3,2.65))*(1-sm(P(t,4.5,4.8)))
        if k>0:
            el(c,715,1290,15*k,15*k,(1,1,1));el(c,740,1235,26*k,26*k,(1,1,1));c.save();c.translate(700,990);c.scale(k,k);el(c,0,0,290,200,(1,1,1))
            c.scale(.36,.36);c.translate(-705,-1090);tower(c,0,0,1,t);slide(c,0,0);el(c,330,1462,200,50,(.97,.83,.52));c.restore()
    R6=[RED,ORG,YEL,GRN,BLU,PUR]
    word(c,"Plip builds",t,.4,4.6,[SKY],150,400);word(c,"a PLAYGROUND!",t,.9,4.6,R6,160,570)
    word(c,"DIGGER",t,6.0,9.6,[ORG],220,520);word(c,"DUMP TRUCK",t,13.2,16.4,[RED],190,520);word(c,"CRANE",t,18.4,21.2,[ORG],240,500)
    for a in(24.6,25.2,25.8): word(c,"TAP!",t,a,a+.56,[BLU],230,520)
    word(c,"WHEEE!",t,27.4,33.9,R6,220,480);word(c,"Great job!",t,34.8,39,R6,190,480)
if __name__=="__main__":
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    if A[1]=="still":
        for v in A[2:]: frame(c,float(v));s.write_to_png(f"n_{float(v):05.1f}.png")
    else:
        a,b,out=float(A[1]),float(A[2]),A[3]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","tmp_"+out],stdin=subprocess.PIPE)
        for i in range(round(a*30),round(b*30)): frame(c,i/30);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();assert p.wait()==0;os.rename("tmp_"+out,out)
