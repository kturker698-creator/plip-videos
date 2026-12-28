# Episode 8: Plip meets dinosaurs, big and small. Reusable: jungle(), palm(), fern(), volcano(), egg(), bigd() (long neck Bo), dot() (tiny horned Dot), exhat(), pal8() (any friend with explorer hat), bez().
import sys
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at
from ep7 import iris
SKY=(.16,.60,1);VIO=(.60,.47,.92);CORAL=(1,.56,.36);PINK=(1,.72,.78);TAN=(.93,.78,.50);CREAM=(1,.96,.86);INK=(.16,.12,.25)
R6=[RED,ORG,YEL,GRN,BLU,PUR];SHD=D.shadow;CB=(.42,.24,.78);CS=(.96,.42,.24)
def bez(p0,p1,p2,p3,u): v=1-u;return tuple(v**3*a+3*v*v*u*b+3*v*u*u*d+u**3*e for a,b,d,e in zip(p0,p1,p2,p3))
def tube(c,p,r0,r1,col,n=46,dy=0):
    for i in range(n+1):
        u=i/n;x,y=bez(*p,u);r=lerp(r0,r1,u);c.new_path();c.arc(x,y+dy,r,0,2*PI);c.set_source_rgb(*col);c.fill()
def exhat(c,x,y,s,band=RED,rot=0):                      # y = brim
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    el(c,0,4,128,24,dk(TAN,.24));el(c,0,-2,128,22,TAN)
    c.move_to(-76,-4);c.curve_to(-80,-98,-34,-106,0,-92);c.curve_to(34,-106,80,-98,76,-4);c.curve_to(40,10,-40,10,-76,-4);c.close_path();shade(c,TAN,0,-46,80);c.fill()
    c.move_to(-77,-10);c.curve_to(-40,6,40,6,77,-10);c.line_to(76,-32);c.curve_to(40,-16,-40,-16,-76,-32);c.close_path();c.set_source_rgb(*band);c.fill();c.restore()
HATS=dict(plip=(0,-262,1,RED),duck=(-38,-228,.80,BLU),frog=(0,-173,.80,ORG))
def pal8(c,n,x,y,k,t,h=0,sq=0,m="smile",look=(0,0),arms=.2,hat=True,tilt=0,q=0,flap=0,air=0,rot=0):
    D.shadow=(lambda *a:None) if air else SHD
    def f():
        hh=h/k
        if n=="plip": plip(c,0,0,hh,SKY,t,sq,look,m,arms,tilt)
        elif n=="duck": duck(c,0,0,hh,t,sq,q,0,flap)
        else: frog(c,0,0,hh,t,sq,"open" if m in("open","joy","o") else "smile",0,1 if not air else .999)
        if hat:
            hx,hy,s,b=HATS[n];c.translate(0,-hh)
            if n=="plip": c.translate(0,-150);c.rotate(tilt);c.translate(0,150)
            exhat(c,hx,hy*(1-sq),s,b)
    at(c,x,y,k,f,rot);D.shadow=SHD
def eggpath(c,h):
    w=h*.38;c.move_to(0,-h);c.curve_to(w*.75,-h,w,-h*.52,w,-h*.36);c.curve_to(w,-h*.1,w*.55,0,0,0);c.curve_to(-w*.55,0,-w,-h*.1,-w,-h*.36);c.curve_to(-w,-h*.52,-w*.75,-h,0,-h);c.close_path()
def zig(c,h,k=1,move=True):
    n=9;w=h*.46
    for i in range(n+1):
        X=-w+2*w*i/n
        if X>-w+2*w*k: break
        Y=-h*(.50+(.055 if i%2 else -.055));(c.move_to if i==0 and move else c.line_to)(X,Y)
def egg(c,x,y,h,col,sp,rot=0,crack=0,part="all",sq=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(1+sq,1-sq)
    if part!="all":
        if part=="bot": zig(c,h);c.line_to(h,h);c.line_to(-h,h)
        else: zig(c,h);c.line_to(h,-2*h);c.line_to(-h,-2*h)
        c.close_path();c.clip()
    eggpath(c,h);shade(c,col,0,-h*.45,h*.5);c.fill()
    c.save();eggpath(c,h);c.clip()
    for a,b,r in((-.22,-.70,.09),(.16,-.80,.06),(.20,-.44,.11),(-.15,-.30,.12),(.10,-.12,.08),(-.02,-.60,.05)): el(c,a*h,b*h,r*h,r*h*1.05,sp)
    el(c,-.17*h,-.84*h,.035*h,.07*h,(1,1,1),.7,.5);c.restore()
    if crack>0 and part=="all":
        c.save();eggpath(c,h);c.clip();zig(c,h,crack);c.set_line_width(max(5,h*.022));c.set_line_join(1);c.set_source_rgb(*INK);c.stroke();c.restore()
    c.restore()
E1=(1,.90,.62),(1,.62,.42);E2=(.80,.88,1),(.60,.47,.92)
def nest(c,x,y,w):
    el(c,x,y+6,w,w*.20,(.55,.38,.22))
    for i in range(13): a=i*.9;line(c,[(x+w*.86*math.cos(i*.49)-26,y+8+w*.14*S(i*2.1)),(x+w*.86*math.cos(i*.49)+30,y+2+w*.14*S(i*2.1+1))],9,[(.80,.60,.32),(.69,.49,.27),(.88,.70,.40)][i%3])
def bigd(c,x,y,k,t,hd=(260,-700),body=1,legs=(0,0,0,0),m="smile",look=(0,0),shell=False,sw=0,tip=0,tail=0,mid=None):  # faces right, y = ground
    c.save();c.translate(x,y);c.scale(k,k)
    if body>.05: el(c,0,6,330*body,34*body,(.1,.15,.3),.20)
    bs=max(body,.01);c.save();c.translate(150,0);c.scale(bs,bs);c.translate(-150,-tip)
    if body>.01:
        w=14*S(t*2.2)+tail;tp=((-150,-230),(-290,-250),(-360,-130),(-440,-170+w));tube(c,tp,104,14,dk(VIO,.10));tube(c,tp,96,10,VIO)
        def leg(X,l,col):
            c.save();c.translate(X,-l);rr(c,-46,-190,92,190+tip*.6,40);c.set_source_rgb(*col);c.fill()
            for j in(-1,0,1): el(c,j*25+4,-10+tip*.6,11,9,CREAM)
            c.restore()
        leg(-88,legs[1],dk(VIO,.24));leg(168,legs[3],dk(VIO,.24))
        c.save();c.translate(0,-250);c.scale((1+sw)*232,(1+sw*1.2)*152);c.arc(0,0,1,0,2*PI);c.restore();shade(c,VIO,0,-260,232);c.fill()
        el(c,20,-160,165,58,lt(VIO,.50),.85)
        for a,b,r in((-120,-330,30),(-50,-300,20),(-165,-262,18),(-70,-368,17)): el(c,a,b,r,r*.9,(1,.78,.45))
        leg(-160,legs[0],VIO);leg(92,legs[2],VIO)
    c.restore()
    hx,hy=hd;b0=(150,lerp(-20,-262-tip,body));ln=abs(hy-b0[1])
    n1=(b0[0]+70*body,b0[1]-ln*.35);n2=mid or (hx-60*body,hy+ln*.42);p=(b0,n1,n2,(hx-14,hy+30));r0=lerp(40,98,body);r1=lerp(40,52,body)
    n=max(46,int(ln/9));tube(c,p,r0+6,r1+4,dk(VIO,.10),n);tube(c,p,r0,r1,VIO,n)
    for i in range(1,5): X,Y=bez(*p,.18*i);el(c,X-lerp(48,16,i/5),Y,lerp(17,10,i/5),lerp(17,10,i/5),(1,.78,.45))
    c.translate(hx,hy)
    for d in(-1,1): line(c,[(-30+d*22,-58),(-34+d*30,-92)],15,dk(VIO,.12));el(c,-34+d*30,-98,14,14,(1,.78,.45))
    c.save();c.scale(104,80);c.arc(0,0,1,0,2*PI);c.restore();shade(c,VIO,0,0,104);c.fill()
    c.save();c.translate(62,24);c.scale(82,56);c.arc(0,0,1,0,2*PI);c.restore();shade(c,lt(VIO,.10),62,24,82);c.fill()
    bl=blink(t,1.3)
    for ex in(-8,62):
        if m=="joy": c.set_line_width(10);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(ex,-18,17,PI*1.1,PI*1.9);c.stroke()
        else:
            el(c,ex,-26,19,26*bl,INK)
            if bl==1: el(c,ex-5+7*look[0],-34+8*look[1],7,8,(1,1,1));el(c,ex+6+6*look[0],-17+7*look[1],3.5,3.5,(1,1,1),.8)
    el(c,-34,16,18,12,(1,.5,.6),.6);el(c,104,4,5,6,dk(VIO,.4));el(c,122,8,4,6,dk(VIO,.4))
    if m in("open","joy"):
        c.move_to(28,32);c.curve_to(34,82,96,82,106,34);c.close_path();c.set_source_rgb(.45,.10,.20);c.fill_preserve();c.save();c.clip();el(c,68,72,26,15,(1,.45,.5));c.restore()
    elif m=="o": el(c,82,46,11,13,(.45,.10,.20))
    else: c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(66,18,30,PI*.18,PI*.82);c.stroke()
    if shell: c.save();c.translate(-16,-26);c.rotate(-.12);egg(c,0,0,150,*E2,part="top");c.restore()
    c.restore()
def dot(c,x,y,k,t,h=0,sq=0,m="smile",look=(0,0),roar=0,arms=.3,rot=0,air=0,puff=0):
    if not air: shadow(c,x,y+4,80*k,h)
    def f():
        c.scale(1+sq,1-sq)
        c.save();c.translate(60,-40);c.rotate(.2*S(t*6));c.move_to(0,-26);c.curve_to(50,-26,80,-46,96,-70);c.curve_to(92,-14,50,16,0,16);c.close_path();c.set_source_rgb(*dk(CORAL,.12));c.fill();c.restore()
        for d in(-1,1): el(c,d*34,-10,28,16,dk(CORAL,.16))
        q=1+puff*.35;c.save();c.translate(0,-62);c.scale(74*q,62*q);c.arc(0,0,1,0,2*PI);c.restore();shade(c,CORAL,0,-62,76);c.fill();el(c,0,-50,46*q,40*q,CREAM)
        for d in(-1,1): c.save();c.translate(d*66*q,-74);c.rotate(d*-arms);line(c,[(0,0),(d*22,18)],22,dk(CORAL,.10));c.restore()
        for i in range(9):                                     # frill
            a=PI+PI*(i-.5)/8*1.0+.06;a=PI*1.0+PI*i/8;el(c,112*math.cos(a),-160+104*S(a),25,25,(1,.84,.36))
        c.save();c.translate(0,-160);c.scale(112,104);c.arc(0,0,1,PI*.92,PI*2.08);c.restore();c.close_path();shade(c,PINK,0,-180,112);c.fill()
        for i in range(5): a=PI*1.14+PI*.72*i/4;el(c,88*math.cos(a),-160+82*S(a),9,9,(1,.50,.60))
        c.save();c.translate(0,-146);c.scale(92,72);c.arc(0,0,1,0,2*PI);c.restore();shade(c,CORAL,0,-146,92);c.fill()
        for d in(-1,1): c.move_to(d*30,-208);c.curve_to(d*34,-232,d*46,-246,d*58,-250);c.curve_to(d*62,-232,d*60,-212,d*56,-196);c.close_path();c.set_source_rgb(*CREAM);c.fill()
        face(c,0,-152,.74,t,.4,look,"" if roar>0 else m,(1,.42,.42)) if roar<=0 else face(c,0,-164,.70,t,.4,look,"joy",(1,.42,.42))
        if roar>0:
            c.save();c.translate(0,-112);c.scale(.6+.4*roar,roar);el(c,0,0,58,46,(.45,.10,.20));el(c,0,20,34,20,(1,.45,.5))
            for d in(-1,1): c.move_to(d*16-9,-42);c.line_to(d*16+9,-42);c.line_to(d*16,-24);c.close_path();c.set_source_rgb(1,1,1);c.fill()
            c.restore()
        c.move_to(-12,-130);c.curve_to(-6,-150,6,-150,12,-130);c.close_path();c.set_source_rgb(*CREAM);c.fill()
    at(c,x,y-h,k,f,rot)
# ---- world
def leaf(c,x,y,L,a,col,w=.22):
    c.save();c.translate(x,y);c.rotate(a);c.move_to(0,0);c.curve_to(L*.25,-L*w*1.5,L*.75,-L*w,L,L*.16);c.curve_to(L*.7,L*w*.7,L*.25,L*w*.7,0,0);c.close_path();c.set_source_rgb(*col);c.fill()
    c.move_to(0,0);c.curve_to(L*.3,-L*.08,L*.6,-L*.05,L*.9,L*.10);c.set_line_width(max(3,L*.018));c.set_line_cap(1);c.set_source_rgb(*lt(col,.28));c.stroke();c.restore()
def palm(c,x,y,k,t,i=0):
    c.save();c.translate(x,y);c.scale(k,k);p=((0,0),(16,-160),(-26,-330),(24,-500));tube(c,p,34,20,(.66,.47,.30),40)
    for j in range(1,9): X,Y=bez(*p,j/9);line(c,[(X-20,Y-3),(X,Y+7),(X+20,Y-3)],6,(.54,.37,.23))
    for q,a in enumerate((-2.75,-.40,-2.1,-1.05,-3.35,.2,-1.57)): leaf(c,24,-500,250,a+.04*S(t*1.6+q+i),((.24,.62,.40),(.32,.72,.44),(.42,.79,.44))[q%3])
    for d in(-1,1): el(c,24+d*18,-480,17,17,(.52,.34,.22))
    c.restore()
def fern(c,x,y,k,t,col=(.22,.60,.40)):
    for q in range(7): leaf(c,x,y,k*(150+30*(q%2)),-PI+PI*(q+.5)/7+.05*S(t*1.8+q+x),mix(col,lt(col,.25),q%3/2),.16)
def volcano(c,x,y,k,t):
    c.save();c.translate(x,y);c.scale(k,k)
    for i in range(4):
        u=(t*.16+i/4)%1;r=(34+60*u);a=min(1,u*8)*(1-u)**.7;X=30*S(u*5+i)+60*u;Y=-420-330*u
        for dx,dy,q in((-.6,0,.8),(.6,0,.8),(0,-.4,.9)): c.new_sub_path();c.arc(X+dx*r,Y+dy*r,q*r,0,2*PI)
        c.set_source_rgba(1,1,1,a*.9);c.fill()
    c.move_to(-400,0);c.curve_to(-210,-60,-150,-280,-96,-410);c.curve_to(-50,-388,50,-388,96,-410);c.curve_to(150,-280,210,-60,400,0);c.close_path();lin(c,-420,0,(.74,.52,.62),(.62,.62,.66));c.fill()
    c.move_to(-96,-410);c.curve_to(-50,-388,50,-388,96,-410);c.curve_to(112,-370,120,-345,126,-326);c.curve_to(92,-300,80,-348,46,-330);c.curve_to(20,-260,-14,-268,-24,-330);c.curve_to(-60,-352,-80,-300,-124,-330);c.close_path();c.set_source_rgb(1,.66,.42);c.fill()
    c.restore()
def jungle(c,t,m=0):
    lin(c,0,1300,(.44,.83,.84),(1,.95,.76));c.paint()
    for x,y,s,q in[(170,190,.9,9),(700,120,.7,7),(1000,330,.6,10)]: cloud(c,(x+q*t-m*.05+200)%(W+400)-200,y,s,.9)
    volcano(c,(800-m*.08+400)%1900-400,1180,.95,t)
    c.save();c.translate(-(m*.2)%540-540,0);c.move_to(-20,H)
    for i in range(41): X=-20+60*i;c.line_to(X,1130+30*S(X/540*2*PI)+12*S(X/270*2*PI))
    c.line_to(2400,H);c.close_path();lin(c,1100,1400,(.60,.86,.66),(.44,.75,.55));c.fill();c.restore()
    for i in range(int(m*.5/330)-1,int(m*.5/330)+5):
        X=i*330-m*.5
        if i%3!=2: palm(c,X+20,1330+16*(i%2),.92+.14*((i*7)%3),t,i)
        fern(c,X+190,1345,.8,t)
    lin(c,1310,1920,(.72,.87,.46),(.46,.73,.36));c.rectangle(0,1322,W,700);c.fill()
    for i in range(int(m/170)-1,int(m/170)+8): X=i*170-m;el(c,X,1322,120,24,(.72,.87,.46))
    for i in range(int(m/310)-1,int(m/310)+5): X=i*310-m;Y=1470+((i*131)%330);el(c,X+60,Y,54,11,(.40,.67,.33),.5);el(c,X+230,Y+90,30,8,(.88,.95,.60),.7)
def front(c,t,m=0):
    for i in range(int(m*1.3/980)-1,int(m*1.3/980)+3):
        X=i*980-m*1.3;fern(c,X+0,1960,1.25,t,(.16,.52,.36))
def poof(c,x,y,d,s=1,col=(1,1,1)):
    if 0<=d<.7:
        for i in range(12): a=i*PI/6;r=s*(60+190*sm(d/.7));q=s*(38+22*((i*5)%7)/6)*(1-d/.7);r*=.82+.3*((i*3)%5)/4;el(c,x+r*math.cos(a),y+r*.8*S(a),q,q,col,.95)
def trot(t,sp=9): return 34*abs(S(t*sp))
# ---- scene 1: two eggs
EB=(318,1395);ES=(800,1392);BX,BY=650,1400
HM=dict(frog=(160,1760,.86),plip=(610,1770,.84),duck=(905,1765,.82))
def fly(c,x,y,h,d,cols,vx,vy,part="top"):
    if 0<=d<1.5: egg(c,x+vx*d,y+vy*d+1500*d*d,h,*cols,rot=vx*.006*d,part=part)
def scene1(c,t):
    jungle(c,t);nest(c,EB[0],EB[1],190)
    # big dino behind everything
    big=t>=15.0
    if big:
        n=back(P(t,16.15,16.65));up=sm(P(t,15.0,16.0));hy=lerp(-60,-1560,up);dn=sm(P(t,16.45,17.0));hy=lerp(hy,-625+10*S(t*2),dn);hx=lerp(150,262,dn)
        bigd(c,BX,BY,1,t,(hx,hy),n,m="open" if t>17.3 else "smile",look=(-.7,.9) if t>17.7 else (0,-.5),shell=True,mid=None)
        poof(c,BX,BY-150,t-16.15,1.5)
    nest(c,ES[0],ES[1],95) if t<16.15 else None
    # big egg
    if t<10.5:
        wb=(.05*S(t*24) if 8.4<t<9.0 or 9.3<t<10.5 else 0);s=.07*S(PI*P(t,4.7,5.1))+.05*S(PI*P(t,5.3,5.7))
        egg(c,*EB,380,*E1,wb,P(t,9.2,10.3),sq=-s)
    else:
        egg(c,*EB,380,*E1,part="bot",rot=.02*S(t*20)*(1-P(t,10.5,11.2)));fly(c,*EB,380,t-10.5,E1,-420,-900)
    # small egg
    if t<15.0:
        a=13.1;hop=sum(jump(t,a+.45*i,.42,46+34*i) for i in range(4)) if t>a else 0
        s=.10*S(PI*P(t,6.8,7.2))+.08*S(PI*P(t,7.4,7.8))
        egg(c,ES[0],ES[1]-hop,130,*E2,(.12*S(t*28) if t>a else 0),P(t,13.9,14.9),sq=-s)
    elif t<16.15: egg(c,*ES,130,*E2,part="bot",rot=.05*S(t*30))
    if 15.0<=t<15.6:
        for i in range(8): u=P(t,15,15.6);an=PI+PI*i/7;el(c,ES[0]+190*u*math.cos(an),ES[1]-90+170*u*S(an),12*(1-u),12*(1-u),E2[0])
    poof(c,EB[0],EB[1]-190,t-10.5,1)
    # Dot
    if 10.5<=t<12.7:
        r=back(P(t,10.6,11.1));c.save();c.rectangle(0,0,W,1330);c.clip();dot(c,EB[0],lerp(1400,1262,r),.62,t,18*abs(S(t*7)) if t>11.6 else 0,0,"open" if 11.2<t<12.3 else "smile",(.4,.6),air=1,arms=1.4+.4*S(t*13));c.restore()
        egg(c,*EB,380,*E1,part="bot")
    # friends
    hot=[(3.0,.45),(10.5,.5),(15.0,.4),(16.15,.6)]
    look=(0,-1);m="smile"
    if 4.6<t<6.5: look=(-1,-.8);m="open"
    elif 6.6<t<8.3: look=(1,-.8);m="open"
    elif 8.3<t<10.5: look=(-1,-.8);m="o"
    elif 10.5<t<12.9: look=(-1,-.6);m="open"
    elif 12.9<t<15: look=(1,-.8);m="o"
    elif 15<t<17.7: look=(.3,-1.1);m="o"
    elif t>17.7: look=(.8,-1);m="joy" if t>18.3 else "open"
    for n,(hx,y,k) in HM.items():
        a={"plip":0,"frog":.35,"duck":.6}[n];u=sm(P(t,a,a+1.3));x=lerp(-200 if n!="duck" else 1290,hx,u);h=trot(t) if 0<u<1 else 0;s=0
        for q,d in hot: h+=jump(t,q+a*.15,d,70);s+=squash(t,q+a*.15+d,.12)
        if t>17.8: h+=44*abs(S(PI*(t-17.8)/.5+a*3))
        if 11.3<t<12.6: s+=.03*S(t*20)
        lk=look if t>1.4 else(1,0);mm=m if t>1.4 else "open"
        if n=="plip" and 1.4<t<3: mm="open"
        ar=1.6+.3*S(t*12) if mm in("open","joy") and t>1.3 else .3+.2*S(t*4)
        pal8(c,n,x,y,k,t,h,s,mm,lk,ar,q=1 if n=="duck" and(15.3<t<15.6 or 17.8<t<18.1) else 0,flap=.5*abs(S(t*13)) if mm=="open" else 0)
    if t>=12.7:                                               # Dot hops down to the friends
        u=P(t,12.7,13.3);x,y=lerp(EB[0],360,u),lerp(1262,1790,u);h=4*170*u*(1-u) if u<1 else 0
        if t>17.8: h=40*abs(S(PI*(t-17.8)/.4))
        dot(c,x,y,lerp(.62,.66,u),t,h,squash(t,13.3,.2),"open" if u<1 or t>17.7 else("o" if t>14 else "smile"),(.9,-1) if t>13.3 else(0,0),air=u<1)
    front(c,t)
# ---- scene 2: big steps, small steps
def scene2(c,t):
    B1=t<22.5;q=t-19.0
    # camera moves mostly while a foot swings
    def mv(t):
        a=0
        for i in range(3): a+=230*sm(P(t,19.35+i,19.35+i+.65))
        return a+150*max(0,t-22.6)
    m=mv(t);sh=0
    for i in range(3): d=t-20.0-i;sh+=(14*math.exp(-7*d)*S(d*45) if 0<=d<.6 else 0)
    c.save();c.translate(0,sh);jungle(c,t,m+600);lg=[0]*4;tip=0;tl=0
    if B1:
        for i in range(3):
            l=78*S(PI*P(t,19.35+i,20.0+i))
            if i%2==0: lg[0]+=l;lg[3]+=l
            else: lg[1]+=l;lg[2]+=l
        hy=-690+18*S(PI*(t-19.0));look=(0,0);mm="open"
    else:
        for i in range(4): lg[i]=max(0,26*S(t*15+(0 if i in(0,3) else PI)))
        tip=34;hy=-650+8*S(t*15);look=(.2,.9);mm="smile";tl=-60
    bigd(c,430,1500,.96,t,(262,hy-tip),1,lg,mm,look,shell=True,tip=tip,tail=tl)
    for i in range(3):
        d=t-20.0-i
        if 0<=d<.6:
            for s in(-1,1):
                for j in range(3): el(c,430+s*(230+240*d+50*j),1500-30*S(PI*d/.6)*j,34*(1-d/.6),26*(1-d/.6),(.93,.90,.72),.9)
    row=[("frog",150,1775,.80),("plip",430,1785,.80),("dot",690,1790,.72),("duck",930,1775,.78)]
    for j,(n,x,y,k) in enumerate(row):
        h=0;s=0;mm="open";ar=1.7;lk=(0,0)
        if B1:
            for i in range(3): h+=jump(t,20.0+i+.03*j,.62,150-12*j);s+=squash(t,20.62+i+.03*j,.16)
            lk=(0,-1)
        else: h=15*abs(S(t*15+j));mm="smile" if n!="dot" else "open";ar=.9;x+=0
        if n=="dot": dot(c,x,y,k,t,h,s,mm,lk,arms=ar)
        else: pal8(c,n,x,y,k,t,h,s,mm,lk,ar,tilt=0 if B1 else .06*S(t*15),flap=.6 if h>20 else 0,q=1 if n=="duck" and B1 and h>60 else 0)
    front(c,t,m+300);c.restore()
# ---- scene 3: slide down the long neck
SX,SY,SK=640,1500,1.0;SHX,SHY=262,-740
def path(u):                                                  # head -> neck -> back -> tail
    b0=(150,-262);ln=abs(SHY-b0[1]);p=(b0,(220,b0[1]-ln*.35),(SHX-60,SHY+ln*.42),(SHX-14,SHY+30))
    if u<.42: v=1-u/.42;X,Y=bez(*p,v);r=lerp(98,52,v);X-=r*.92;Y-=r*.30
    elif u<.72: v=(u-.42)/.30;X,Y=bez((60,-295),(40,-400),(-90,-420),(-170,-340),v)
    else: v=(u-.72)/.28;X,Y=bez((-170,-340),(-270,-330),(-330,-215),(-440,-190),v)
    return SX+X*SK,SY+Y*SK
ORD=[("dot",170,1770,.70,26.35),("frog",395,1775,.80,27.4),("duck",655,1770,.78,28.45),("plip",915,1780,.80,29.5)]
def scene3(c,t):
    jungle(c,t+4,1500);on=any(a+.55<t<a+1.7 for *_,a in ORD)
    bigd(c,SX,SY,SK,t,(SHX,SHY),1,m="joy" if on else "smile",look=(-.3,.6),tail=0,shell=True)
    items=[]
    for j,(n,x,y,k,a) in enumerate(ORD):
        d=t-a;X,Y,K,h,rot,air,m,s=x,y,k,0,0,0,"smile",0;kk=.52;z=1
        top=path(0)
        if d<0: h=20*abs(S(t*6+j)) if d>-.8 or t<26.4 else 8*abs(S(t*4+j));m="open"
        elif d<.6: u=d/.6;X,Y,K=lerp(x,top[0],u),lerp(y,top[1],u),lerp(k,kk,sm(u));h=4*90*u*(1-u);air=1;m="open"
        elif d<1.75:
            u=((d-.6)/1.15)**1.25;X,Y=path(u);q=path(min(1,u+.02)) if u<.98 else (X-1,Y);air=1;m="open";K=kk
            rot=max(-.55,-abs(math.atan2(q[1]-Y,-(q[0]-X)))*.45) if u<.98 else 0
        elif d<2.3: u=(d-1.75)/.55;p=path(1);X,Y,K=lerp(p[0],x,u),lerp(p[1],y,u),lerp(kk,k,u);h=4*150*u*(1-u);air=1;m="open"
        else: s=squash(t,a+2.3,.2);h=30*abs(S(PI*(t-a-2.3)/.45));m="joy"
        items.append((1 if air else 0,n,X,Y,K,h,rot,air,m,s))
    for _,n,X,Y,K,h,rot,air,m,s in sorted(items,key=lambda v:v[0]):
        if n=="dot": dot(c,X,Y,K,t,h,s,m,arms=1.8 if m!="smile" else .4,rot=rot,air=air)
        else: pal8(c,n,X,Y,K,t,h,s,m,(0,-.4) if not air else(-.5,.3),1.9 if m!="smile" else .3,air=air,rot=rot,flap=.6 if air else 0)
    front(c,t)
# ---- scene 4: who roars louder?
R0=35.7
LV=[(rnd.uniform(-300,W+300),rnd.uniform(700,1500),rnd.uniform(500,1000),rnd.uniform(0,6),rnd.uniform(28,52)) for _ in range(26)]
def heart(c,x,y,s,col,a=1):
    c.move_to(x,y+s);c.curve_to(x-1.7*s,y-.2*s,x-.8*s,y-1.3*s,x,y-.4*s);c.curve_to(x+.8*s,y-1.3*s,x+1.7*s,y-.2*s,x,y+s);c.close_path();c.set_source_rgba(*col,a);c.fill()
def scene4(c,t):
    jungle(c,t+4,2300);R=R0<t<37.3;env=sm(P(t,R0,R0+.15))*(1-sm(P(t,37.0,37.35)));hug=sm(P(t,39.3,40.0));lol=37.5<t<39.2
    inh=sm(P(t,32.4,33.2))*(1-sm(P(t,33.25,33.4)));hx,hy=262,-690;m="smile";look=(.4,.8);sw=0;mid=None
    if inh>0: hy-=60*inh;hx-=50*inh;sw=.12*inh;look=(0,-.6)
    if 33.3<t<34.3: m="o" if (33.35<t<33.65 or 33.8<t<34.1) else "smile";look=(.3,.2)
    if R: m="o";hx-=90*env+6*S(t*40);hy-=30*env;look=(.5,1)
    if lol: m="joy";hy+=22*abs(S(t*11))
    if hug>0: hx=lerp(hx,455,hug);hy=lerp(hy,-95,hug);m="joy" if t>39.8 else "open";mid=(lerp(202,440,hug),lerp(hy+180,-660,hug))
    if t>39.7:
        for i in range(14):
            u=((t-39.7)*.42+i*.137)%1
            if t-39.7>.3*(i%4): heart(c,90+ (i*211)%920+26*S(t*2+i),1500-820*u,20+12*(i%3),[RED,(1,.55,.70),ORG,PUR][i%4],min(1,6*u)*min(1,3*(1-u)))
    bigd(c,360,1440,.98,t,(hx,hy),1,m=m,look=look,shell=t<R0+.1,sw=sw+(.03*S(t*22) if lol else 0),mid=mid)
    if t<R0+.1: pass
    row=[("plip",190,1755,.84,330),("frog",765,1770,.80,715),("duck",940,1690,.74,925)]
    dx=lerp(505,525,hug);pf=sm(P(t,34.6,35.6))*(1-P(t,R0,R0+.2));dk_=.80*(1+.38*pf+.22*env)
    if R:                                                    # sound rings
        for i in range(4):
            u=((t-R0)*1.3+i/4)%1;c.new_path();c.arc(dx,1640,130+760*u,0,2*PI);c.set_line_width(26*(1-u)+4);c.set_source_rgba(1,.72,.30,.55*(1-u)*env);c.stroke()
        for x0,y0,v,p,s in LV:
            X=(x0+v*(t-R0)*1.2*(1 if x0>dx else -1));leaf(c,X,y0-120*(t-R0)+40*S(t*6+p),s*1.6,t*5+p,(.36,.72,.42),.3)
    for n,x,y,k,hgx in row:
        d=1 if x>dx else -1;X=x+d*(26*env)+4*S(t*45)*env;X=lerp(X,hgx,hug);rot=d*.20*env;mm="smile";lk=(0,0);ar=.3;h=0;s=0
        Y=lerp(y,{"plip":1715,"frog":1735,"duck":1780}[n],hug)
        if t<33.3: lk=(.6,-1);mm="open" if inh>.3 else "smile"
        elif t<34.5: lk=(.4,-.8);mm="o"
        elif t<R0: lk=(1 if d<0 else -1,.3);mm="smile"
        elif R: mm="o";lk=(1 if d<0 else -1,0);ar=1.9
        elif lol: mm="joy";ar=1.2+.4*S(t*15);h=26*abs(S(t*9+x));s=.04*S(t*22)
        elif t>39.2: mm="joy";ar=1.5+.3*S(t*8);h=22*abs(S(PI*(t-39.2)/.5+x))
        pal8(c,n,X,Y,k,t,h,s,mm,lk,ar,hat=t<R0+.12,rot=rot,flap=.6*env+(.4*abs(S(t*9)) if t>39.2 else 0),q=1 if n=="duck" and 38.0<t<38.3 else 0)
        if t>=R0+.12:                                          # hats fly away
            q=t-R0-.12;a_,b_,sc,bd=HATS[n];exhat(c,x+a_*k+d*(260 if n!="frog" else 120)*q,y+b_*k-620*q+60*S(q*4),sc*k,bd,d*3.2*q) if q<2.2 else None
    if 0<=t-R0-.1<2: q=t-R0-.1;egg(c,360+.98*250-100*q,760-500*q,150,*E2,rot=-3*q,part="top")
    h=0;mm="smile";lk=(0,-1);s=0
    if t<33.3: lk=(-.2,-1)
    elif t<34.5: mm="joy";h=14*abs(S(t*12))
    elif t<R0: mm="smile";lk=(0,-.6);s=-.08*pf
    elif lol: mm="joy";h=30*abs(S(t*10));lk=(0,0)
    elif t>39.2: mm="joy"
    dot(c,dx,1800 if t<39.3 else lerp(1800,1790,hug),dk_,t,h,s+squash(t,37.3,.15),mm,lk,roar=env,arms=1.7*max(env,1 if t>37.4 else 0)+.4,puff=pf)
    front(c,t)
def frame(c,t):
    c.new_path();(scene1 if t<19 else scene2 if t<25.9 else scene3 if t<32 else scene4)(c,t);c.new_path()
    iris(c,t,19,540,1250,VIO);iris(c,t,25.9,540,1250,CORAL);iris(c,t,32,540,1250,(.30,.72,.50))
    word(c,"Plip meets",t,.3,2.9,[BLU],150,385);word(c,"DINOSAURS!",t,.7,2.9,R6,190,580)
    word(c,"Two eggs!",t,3.1,4.55,[ORG,CB],170,480)
    word(c,"BIG",t,4.65,6.4,[CB],350,480);word(c,"egg",t,4.9,6.4,[CB],190,650)
    word(c,"small",t,6.6,8.3,[CS],120,500);word(c,"egg",t,6.85,8.3,[CS],90,595)
    word(c,"Crack!",t,9.0,10.45,[ORG],210,500)
    word(c,"small",t,10.9,12.7,[CS],120,500);word(c,"dinosaur!",t,11.1,12.7,[CS],110,615)
    word(c,"Crack!",t,13.6,14.95,[CB],150,500)
    word(c,"BIG",t,16.95,18.85,[CB],330,375);word(c,"dinosaur!",t,17.1,18.85,[CB],165,560)
    word(c,"BIG",t,19.45,22.3,[CB],320,370);word(c,"steps!",t,19.7,22.3,[CB],180,540)
    word(c,"small steps!",t,22.7,25.5,[CS],105,520)
    word(c,"BIG slide!",t,26.3,28.7,[CB],210,470);word(c,"Wheee!",t,29.0,31.6,R6,240,480)
    word(c,"peep!",t,33.35,34.5,[CB],95,560)
    word(c,"ROAR!",t,35.75,37.3,[CS],360,500);word(c,"Ha ha ha!",t,37.6,39.2,R6,200,490)
    word(c,"BIG hug!",t,39.5,43,[RED,(1,.45,.62),ORG],240,480)
if __name__=="__main__": run.main(frame,A)
