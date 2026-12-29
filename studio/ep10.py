# Episode 10: Plip drives a snow plow, the snowball gets huge. Reusable: plow(), beanie(), pal10() (friends with bobble hats), cottage(), pine(), snowball(), snowplip(), chunks(), whiteout().
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,wheel,window,at
SKY=(.16,.60,1);TEAL=(.10,.70,.68);SN=(.96,.98,1);SH=(.76,.85,.97);DARK=(.20,.21,.28);INK=(.16,.12,.25);PINK=(1,.45,.62)
R6=[RED,ORG,(.95,.72,.05),GRN,BLU,PUR];SHD=D.shadow;NONE=lambda *a:None
_el=D.el
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def beanie(c,x,y,w,h,col,t=0):                          # y = lower edge
    c.save();c.translate(x,y);c.move_to(-w,0);c.curve_to(-w,-h*.75,-w*.45,-h,0,-h);c.curve_to(w*.45,-h,w,-h*.75,w,0);c.close_path();shade(c,col,0,-h*.45,w);c.fill_preserve()
    c.save();c.clip();c.rectangle(-w,-h*.62,2*w,h*.15);c.set_source_rgb(1,1,1);c.fill();c.restore();c.new_path()
    rr(c,-w-9,-24,2*w+18,34,16);c.set_source_rgb(*lt(col,.45));c.fill()
    px=6*S(t*9)
    for a in range(7): el(c,px+13*math.cos(a*.9),-h-10+13*S(a*.9),14,14,(1,1,1))
    el(c,px,-h-10,18,18,(.97,.98,1));c.restore()
HB=dict(plip=(0,-262,88,112,RED),duck=(-38,-222,66,66,BLU),frog=(0,-160,72,64,ORG),berry=(0,-172,78,68,(.35,.75,.95)))
def pal10(c,n,x,y,k,t,h=0,sq=0,m="smile",look=(0,0),arms=.2,tilt=0,q=0,flap=0,air=0,rot=0,col=SKY,hat=True):
    D.shadow=NONE if air else SHD
    def f():
        hh=h/k
        if n=="plip": plip(c,0,0,hh,col,t,sq,look,m,arms,tilt)
        elif n=="duck": duck(c,0,0,hh,t,sq,q,0,flap)
        elif n=="berry": berry(c,0,0,hh,t,sq,m)
        else: frog(c,0,0,hh,t,sq,"open" if m in("open","joy","o") else "smile",0,.999 if air else 1)
        if hat:
            hx,hy,w,H_,cc=HB[n];c.translate(0,-hh)
            if n=="plip": c.translate(0,-150);c.rotate(tilt);c.translate(0,150)
            c.scale(1+sq,1-sq);beanie(c,hx,hy,w,H_,cc,t)
    at(c,x,y,k,f,rot);D.shadow=SHD
def plow(c,x,gy,k,t,mv,bob=0,drv=True,m="open",look=(.7,0),lift=0,tilt=0):
    def f():
        el(c,20,6,330,20,(.1,.12,.3),.22)
        c.save();c.translate(0,bob);c.rotate(tilt)
        line(c,[(180,-92),(300,-96-lift)],26,DARK);line(c,[(210,-150),(300,-120-lift)],14,(.6,.65,.75))
        c.move_to(-236,-240);c.curve_to(-190,-330,-60,-330,-20,-240);c.close_path();shade(c,SN,-130,-270,110);c.fill()     # snow in the back
        box(c,-256,-250,250,150,18,ORG)
        for i in range(4): line(c,[(-222+60*i,-226),(-222+60*i,-124)],10,dk(ORG,.16))
        box(c,-262,-118,500,52,16,DARK)
        box(c,6,-345,205,250,30,TEAL);box(c,180,-222,90,128,24,TEAL);rr(c,-4,-356,226,28,14);c.set_source_rgb(*SN);c.fill()
        c.rectangle(8,-172,256,16);c.set_source_rgb(1,1,1);c.fill()
        window(c,44,-318,146,132,lambda:pal10(c,"plip",112,-168,.42,t,5*abs(S(t*9)),0,m,look,1.0,air=1) if drv else None)
        el(c,254,-140,15,19,(1,.96,.62));el(c,-252,-136,8,15,(1,.4,.3))
        g=.5+.5*S(t*4.5);el(c,108,-382,50+10*g,40+8*g,(1,.80,.30),.12+.18*g);rr(c,84,-398,48,42,18);c.set_source_rgb(*mix((1,.62,.15),(1,.88,.45),g));c.fill();rr(c,76,-366,64,14,6);c.set_source_rgb(*DARK);c.fill()
        c.save();c.translate(300,-lift);c.move_to(0,-215);c.curve_to(-46,-150,-46,-60,24,-4);c.line_to(50,-4);c.curve_to(-6,-66,-8,-150,26,-215);c.close_path();lin(c,-215,0,(1,.80,.22),(.96,.60,.10));c.fill()
        for i in range(3): yy=-176+58*i;xx=-10-14*(i==1)+6*(i==2);line(c,[(xx,yy),(xx+16,yy+24)],12,DARK)
        c.restore();c.restore()
        for q in(-168,128):
            c.arc(q,-56,72,PI,2*PI);c.set_source_rgb(*dk(TEAL,.4));c.fill();wheel(c,q,-54,55,mv/55)
    at(c,x,gy,k,f)
def pine(c,x,y,s,rot=0):
    def f():
        rr(c,-15,-50,30,56,6);c.set_source_rgb(.55,.38,.28);c.fill()
        for i,(w,y0,h) in enumerate(((112,-36,128),(90,-118,116),(64,-200,108))):
            c.move_to(-w,y0);c.curve_to(-w*.4,y0+18,w*.4,y0+18,w,y0);c.line_to(0,y0-h);c.close_path();c.set_line_join(1);c.set_line_width(14);c.set_source_rgb(*mix((.10,.52,.46),(.24,.68,.54),i/2));c.stroke_preserve();c.fill()
            c.move_to(-w*.55,y0-h*.45);c.curve_to(-w*.25,y0-h*.22,-w*.12,y0-h*.5,0,y0-h*.30);c.curve_to(w*.14,y0-h*.5,w*.28,y0-h*.22,w*.55,y0-h*.45);c.line_to(0,y0-h-4);c.close_path();c.set_line_width(9);c.set_source_rgb(*SN);c.stroke_preserve();c.fill()
    at(c,x,y,s,f,rot)
CC=[(1,.62,.55),(1,.82,.45),(.55,.80,1),(.78,.68,1),(.62,.88,.72)]
def cottage(c,i,x,y,s=1,rot=0):
    r=random.Random(i*13+3);w=r.randint(230,290);h=r.randint(210,330);col=CC[i%5];d=dk(col,.35)
    def f():
        rr(c,w*.18,-h-150,46,110,6);c.set_source_rgb(*d);c.fill();rr(c,w*.18-8,-h-162,62,26,13);c.set_source_rgb(*SN);c.fill()
        box(c,-w/2,-h,w,h+10,10,col)
        for a in(-1,1): 
            for b in range(1 if h<270 else 2): X=a*w*.25;Y=-h+44+104*b;rr(c,X-34,Y,68,66,10);c.set_source_rgb(1,.95,.70);c.fill();line(c,[(X,Y+3),(X,Y+63)],5,d);line(c,[(X-31,Y+33),(X+31,Y+33)],5,d);rr(c,X-42,Y+60,84,15,7);c.set_source_rgb(*SN);c.fill()
        if h<270: rr(c,-32,-88,64,94,14);c.set_source_rgb(*d);c.fill();el(c,18,-42,6,6,YEL)
        c.move_to(-w/2-34,-h+12);c.line_to(0,-h-128);c.line_to(w/2+34,-h+12);c.close_path();c.set_line_join(1);c.set_line_width(26);c.set_source_rgb(*SN);c.stroke_preserve();c.fill()
        for q in range(6): el(c,-w/2-20+(w+40)*q/5,-h+16,28,15+7*((q*3+i)%3),SN)
    at(c,x,y,s,f,rot)
def snowball(c,x,y,r,a,h=0):
    c.arc(x,y,r,0,2*PI);g=C.RadialGradient(x-r*.35,y-r*.45,r*.1,x,y,r*1.15);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(.6,.92,.96,1);g.add_color_stop_rgb(1,.64,.77,.95);c.set_source(g);c.fill()
    c.save();c.arc(x,y,r*.985,0,2*PI);c.clip()
    for i in range(3):
        c.set_line_width(max(5,r*.035));c.set_line_cap(1);c.set_source_rgba(.60,.74,.95,.75)
        b=a+i*2.1;c.new_path();c.arc(x+r*.16*math.cos(b),y+r*.16*S(b),r*(.46+.14*i),b,b+1.5);c.stroke()
    for i in range(9): b=a+i*2.4;q=r*(.25+.62*((i*5)%9)/9);el(c,x+q*math.cos(b),y+q*S(b),r*.055,r*.04,(.70,.81,.97),.9,b)
    c.restore()
def chunks(c,x,y,d,n,s,seed=1,up=900,sp=700,g=1900,life=1.5):
    if not 0<=d<life:return
    r=random.Random(seed)
    for i in range(n):
        vx=r.uniform(-sp,sp);vy=-r.uniform(.25,1)*up;q=s*r.uniform(.35,1.1)*(1-P(d,life*.6,life));X=x+vx*d;Y=y+vy*d+g*d*d/2
        el(c,X,Y+q*.12,q,q,SH);el(c,X-q*.08,Y-q*.08,q*.9,q*.9,(1,1,1))
def whiteout(c,t,t0,a=.4,b=.4):                         # soft snow cloud covers and opens the picture
    d=t-t0
    if not -a<d<b:return
    k=sm(P(d,-a,0)) if d<0 else 1-sm(P(d,0,b));r=random.Random(9)
    for i in range(70):
        X=(i%7)*180+r.uniform(-50,50);Y=(i//7)*215-10+r.uniform(-50,50);q=230*max(0,min(1,k*1.9-r.uniform(0,.55)))
        el(c,X,Y,q,q,mix((1,1,1),SH,r.uniform(0,.35)))
    if k>.93:c.set_source_rgb(.97,.98,1);c.paint()
FLK=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(110,240),rnd.uniform(5,12),rnd.uniform(0,6)) for _ in range(60)]
def flakes(c,t,vx=0):
    for x,y,v,r,p in FLK: el(c,(x-vx*t+26*S(t*1.4+p))%(W+40)-20,(y+v*t)%(H+40)-20,r,r,(1,1,1),.9)
def sky(c,t,dx=0,low=1):
    lin(c,0,1400,(.30,.70,1),(.88,.96,1));c.paint()
    for x,y,s,q in[(170,170,.9,8),(620,250,.6,6),(960,700,.7,10),(330,800,.6,7)]: cloud(c,(x+q*t-dx*.03+200)%(W+400)-200,y,s,.95)
    if low:
        for j,(y0,am,f,cc) in enumerate(((1120,70,.0042,(.80,.88,.99)),(1240,46,.0063,(.87,.93,1)))):
            c.move_to(-20,H)
            for i in range(41): X=-20+28*i;c.line_to(X,y0+am*S((X+dx*(.06+.08*j))*f+j*2))
            c.line_to(W+20,H);c.close_path();c.set_source_rgb(*cc);c.fill()
# ---- physics of the drive, one table for the picture and the sound
T1=13.75;BL=345                                         # end of the drive, blade offset
def _sim():
    X=-690.;bx=None;a=0;out=[];v=0
    for i in range(int(T1*30)+3):
        t=i/30
        v=1500 if t<.30 else lerp(1500,430,sm(P(t,.30,1.4))) if t<3 else lerp(430,520,P(t,3,5)) if t<8.6 else lerp(520,90,sm(P(t,8.6,9.5))) if t<10.2 else lerp(90,1000,P(t,10.2,12))
        r=lerp(0,62,sm(P(t,.5,1.4)));r+=(118-62)*sm(P(t,2.4,4.4))+82*sm(P(t,4.4,6.2))+140*sm(P(t,6.2,8.4))
        X+=v/30;off=r*.93
        if t<10.0: nb=X+BL+off;vb=v
        else: vb=lerp(90,1350,sm(P(t,10.0,11.8)));nb=bx+vb/30
        if bx is not None and r>30:a+=(nb-bx)/r
        bx=nb;out.append((X,bx,r,a))
    return out
SIM=_sim()
def st(t):
    q=max(0,t*30);i=min(int(q),len(SIM)-2);u=min(1,q-i);return [lerp(p,w,u) for p,w in zip(SIM[i],SIM[i+1])]
PICK=[("frog",4.05,.0,.62),("berry",5.75,.42,.62),("duck",7.45,-.42,.60)]   # name, moment of contact, place on the ball, size
def scene1(c,t):
    X,bx,r,a=st(t);tl=.20*sm(P(t,10.0,11.3));z=lerp(1.12,.96,sm(P(t,.6,3)));z=lerp(z,.80,sm(P(t,4,8.6)));dn=sm(P(t,10.0,11.4))
    z=lerp(z,.80,dn);cx=lerp((X-270+190*sm(P(t,4.5,8.4))+max(bx+r,X+520))/2,bx-120,dn)
    if t<1.2: cx=lerp(0,cx,sm(P(t,.35,1.2)))
    GY=lerp(1500,1540,dn);strain=1 if 8.7<t<10.0 else 0
    sky(c,t,cx);c.save();c.translate(540+(4*S(t*50) if 0<t<.7 else 0),GY);c.scale(z,z);c.rotate(tl);c.translate(-cx,0);x0,x1=cx-900,cx+900
    for i in range(int(x0//330)-1,int(x1//330)+2):              # far row: village, then forest on the slope
        x=i*330
        if i<11 and i%3!=2: cottage(c,i,x,-34,1.0,-tl)
        else: pine(c,x-60,-30,1.25,-tl);pine(c,x+90,-24,.95,-tl)
    lin(c,-46,60,(1,1,1),(.86,.92,1));c.rectangle(x0-300,-46,x1-x0+600,130);c.fill()
    for i in range(int(x0//150)-1,int(x1//150)+2): el(c,i*150,-44,100,20+6*(i%3),(1,1,1))
    xb=min(X+BL,bx+60) if t<10 else bx
    c.rectangle(x0-300,0,xb-x0+300,150);c.set_source_rgb(.52,.58,.70);c.fill();c.rectangle(x0-300,0,xb-x0+300,12);c.set_source_rgb(.43,.49,.62);c.fill()
    for i in range(int(x0//190)-1,int(xb//190)+1):
        if i*190+95<xb-20: line(c,[(i*190,78),(i*190+90,78)],13,(1,.92,.60))
    # snow that still lies on the road
    c.rectangle(xb,-22,x1-xb+500,180);c.set_source_rgb(*SN);c.fill()
    for i in range(int(xb//110),int(x1//110)+4):
        if i*110>xb+40: el(c,i*110,-20,74,20+8*(i%2),SN)
    def rider(n,tc,off,k):
        d=t-tc;cx_,cr=st(tc)[1],st(tc)[2];gx=cx_+cr+40
        bob=0
        if d<0:
            sh=3*S(t*30) if d>-1 else 0
            pal10(c,n,gx+sh,34,.80,t,air=1,m="o" if d>-1.1 else "smile",q=1 if n=="duck" and -1<d<-.7 else 0);
            for e in range(5): el(c,gx-110+55*e,-8+4*(e%2),52,46,SN)
            return
        u=P(d,0,.65);px,py=bx+r*S(off),-r-r*math.cos(off)+8
        if u<1: pal10(c,n,lerp(gx,px,u),lerp(0,py,u)-4*190*u*(1-u),lerp(.8,k,u),t,0,0,"open",air=1,rot=2*PI*sm(u)*(-1),flap=.6);return
        fast=t>10.2;h=(20+16*(fast))*abs(S(t*(11+7*fast)+off*4));wob=.10*S(t*(11+7*fast)+off*4)
        mm="open" if t<8.8 else("o" if t<11.4 else "open")
        pal10(c,n,px,py,k,t,h,squash(t,tc+.65,.18),mm,(0,1) if 8.8<t<10.6 else(0,0),flap=.6*abs(S(t*14)),air=1,rot=off*.55+wob,q=1 if n=="duck" and(8.2<t<8.4 or 11.0<t<11.3) else 0)
    # big snow wall at the start
    if t<.34:
        for dx,dy,q in((-190,-60,130),(-80,-170,165),(60,-250,170),(190,-150,160),(280,-50,120),(20,-60,190),(-30,-330,95)): el(c,dx+5*S(t*60+dx),dy+6,q,q,SH);el(c,dx+5*S(t*60+dx)-6,dy-6,q*.95,q*.95,(1,1,1))
    lf=170*sm(P(bx,st(13.62)[1]-420,st(13.62)[1]+80));c.save();c.translate(0,-lf)
    # ball, truck
    for p in PICK:
        if t<p[1]: rider(*p)
    if r>8: el(c,bx,6,r*.9,16,(.1,.15,.35),.20);snowball(c,bx+(5*S(t*40) if strain else 0),-r+4,r,a)
    if r>8 and t<10:
        for i in range(5): q=26+9*(i%3)+r*.05;el(c,X+BL+20+i*(r*.36),-8-6*(i%2),q,q*.8,SN)
    bob=4*S(t*26)+(5*S(t*47) if strain else 0);lost=t>10.3
    plow(c,X-(18*S(t*20) if strain else 0),2,1,t,X,bob,m="o" if t>9.4 else "open",tilt=-.05*strain,look=(.8,0))
    if t<3 or strain:
        for i in range(5): u=(t*1.6+i/5)%1;el(c,X-280-150*u,-60-70*u,14+34*u,14+34*u,(1,1,1),.8*(1-u))
    if 1.2<t<10:                                             # spray at the blade
        for i in range(12): u=(t*2.2+i*.37)%1;e=(i*7%5)/5;el(c,X+BL+10+(60+120*e)*u,-20-(150+90*e)*u+260*u*u,(9+9*e)*(1-u)+3,(9+9*e)*(1-u)+3,(1,1,1))
    for p in PICK:
        if t>=p[1]: rider(*p)
    c.restore()
    for i,(n,tc,off,k) in enumerate(PICK): s=st(tc);chunks(c,s[1]+s[2],-20,t-tc,18,26,i+3,700,380)
    chunks(c,40,-160,t-.3,60,62,2,1100,900,2100,1.6)
    if t>12.9:                                               # jump ramp comes in
        rx=st(13.62)[1]
        c.move_to(rx-620,20);c.curve_to(rx-250,20,rx-60,-60,rx+90,-210);c.line_to(rx+120,160);c.line_to(rx-620,160);c.close_path();lin(c,-200,170,(1,1,1),(.78,.87,.99));c.fill()
    # front snow bank
    c.rectangle(x0-300,150,x1-x0+600,1200);lin(c,150,560,(1,1,1),(.80,.88,.99));c.fill()
    for i in range(int(x0//210)-1,int(x1//210)+2): el(c,i*210,156,140,30+9*(i%3),(1,1,1))
    for i in range(int(x0//620)-1,int(x1//620)+2): pine(c,i*620+130*(i%2),420+50*(i%2),1.35 if i%2 else 1.1,-tl)
    if t>11:
        for i in range(12): u=(t*3+i*.29)%1;yy=-900+75*i;line(c,[(bx+900-2000*u,yy),(bx+1080-2000*u,yy)],7,(1,1,1))
    c.restore()
def scene2(c,t):                                             # high in the sky
    d=t-T1;lin(c,0,H,(.22,.60,1),(.72,.90,1));c.paint();up=P(t,T1,16.0)
    for i in range(9): x,y=(i*397)%1200-60,((i*431)+900*d*(1-.25*d))%2300-200;cloud(c,x,y,1.0+.5*(i%3),.95)
    r=225;x=540+30*S(t*2);y=1290-90*S(PI*up)+10*S(t*3);snowball(c,x,y,r,t*2.2)
    for i,(n,X,Y,k,ph) in enumerate((("frog",250,960,.86,0),("berry",540,850,.86,1.7),("duck",850,970,.84,3.1))):
        b=26*S(t*3.2+ph);pal10(c,n,X,Y+b-20*S(PI*up),k,t,0,.05*S(t*9+ph),"open",(0,-.4),air=1,flap=.7*abs(S(t*13)),rot=.28*S(t*2.6+ph),q=1 if n=="duck" and 14.6<t<14.9 else 0)
    for i in range(16): u=(t*1.3+i*.619)%1;X=(i*211)%1080;line(c,[(X,-150+2300*u),(X,-30+2300*u)],7,(1,1,1))
    for i in range(20): b=i*1.9;q=(t*1.1+i*.31)%1;el(c,x+(r+10+260*q)*math.cos(b),y+(r+10+260*q)*S(b),18*(1-q)+3,18*(1-q)+3,(1,1,1))
GX,GYF,GK=612,1590,2.42
def snowplip(c,x,y,k,t,sq=0,m=1,arm=0,lump=True):
    c.save();c.translate(x,y);c.scale(k*(1+sq),k*(1-sq));el(c,0,-2,150,22,(.35,.48,.75),.25)
    for d in(-1,1):                                          # stick arms
        e=(d*(186 if d<0 else 152),-222 if d<0 else -205);w=arm*S(t*9)*8
        line(c,[(d*100,-120),(e[0],e[1]+w)],13,(.50,.34,.25))
        if d>0:
            for g in((26,-24),(34,4)): line(c,[e if False else (e[0],e[1]+w),(e[0]+d*g[0],e[1]+g[1]+w)],9,(.50,.34,.25))
        elif not lump:
            for g in((26,-24),(34,4)): line(c,[(e[0],e[1]+w),(e[0]+d*g[0]*.7,e[1]+g[1]+w)],9,(.50,.34,.25))
    c.move_to(0,-345);c.curve_to(16,-275,130,-215,130,-125);c.curve_to(130,-45,72,-12,0,-12);c.curve_to(-72,-12,-130,-45,-130,-125);c.curve_to(-130,-215,-30,-265,0,-345);c.close_path()
    g=C.RadialGradient(-50,-210,15,0,-140,205);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(.6,.92,.96,1);g.add_color_stop_rgb(1,.64,.77,.95);c.set_source(g);c.fill_preserve();c.set_line_width(3.5);c.set_line_join(1);c.set_source_rgb(.58,.72,.93);c.stroke()
    for i in range(7): el(c,-126+42*i,-14+4*(i%2),32,17,SN)
    for d in(-1,1): el(c,d*50,-172,15,18,INK);el(c,d*50-5,-179,5,6,(1,1,1));el(c,d*84,-138,17,10,(1,.62,.70),.7)
    for i in range(7): b=PI*(.16+.68*i/6);el(c,66*math.cos(b),-136+40*S(b),6.5,6.5,INK)
    c.move_to(-112,-70);c.curve_to(-60,-44,60,-44,112,-70);c.line_to(118,-94);c.curve_to(60,-66,-60,-66,-118,-94);c.close_path();c.set_source_rgb(*RED);c.fill()
    c.save();c.translate(52,-62);c.rotate(-.12+.08*S(t*3));rr(c,-17,-6,36,58,8);c.set_source_rgb(*dk(RED,.08));c.fill();c.rectangle(-17,30,36,9);c.set_source_rgb(1,1,1);c.fill();c.restore()
    c.restore()
LX,LY0=GX-186*GK,GYF-222*GK
def lumpd(c,x,y,s,sx=1,sy=1):
    c.save();c.translate(x,y);c.scale(s*sx,s*sy)
    for dx,dy,q in((-46,8,44),(46,8,44),(0,-22,58),(0,14,56)): el(c,dx,dy+5,q,q,SH)
    for dx,dy,q in((-46,4,42),(46,4,42),(0,-28,55),(0,8,54)): el(c,dx,dy,q,q,(1,1,1))
    c.restore()
LND=16.55;FALL=22.45;HIT=22.85
def scene3(c,t):
    sh=22*math.exp(-6*(t-LND))*S((t-LND)*50) if LND<t<LND+.8 else 0;c.save();c.translate(0,sh);sky(c,t,900)
    for i,(x,s) in enumerate(((110,1.05),(420,.95),(720,1.05),(1010,.95))): cottage(c,(5,2,3,1)[i],x,1420,s)
    pine(c,270,1440,1.0);pine(c,900,1445,1.15)
    lin(c,1390,1920,(1,1,1),(.80,.89,1));hill(c,[1425,1395,1430,1400,1425],0);c.fill();c.rectangle(0,1800,W,200);c.fill()
    for i in range(6): el(c,80+190*i,1500+70*((i*5)%4),60,9,(.80,.88,.98),.8)
    if t<LND:
        u=P(t,15.95,LND);y=lerp(-500,1330,u*u);snowball(c,560,y,235,t*2)
        for n,x,dy,ph in(("frog",330,-330,0),("berry",560,-420,2),("duck",790,-320,3)): pal10(c,n,x,y+dy,.8,t,0,-.08,"open",(0,1),air=1,rot=.2*S(t*9+ph),flap=.7)
        el(c,560,1590,260*u,30*u,(.3,.4,.65),.25)
        c.restore();return
    # truck arrives
    tx=lerp(-420,45,1-(1-P(t,18.0,19.2))**2);drv=t<19.55
    if t>18.0: plow(c,tx,1545,.72,t,(tx+420)/.72,3*S(t*26) if t<19.2 else 1.5*S(t*30),drv=drv,look=(.8,-.6))
    sq=squash(t,17.05,.10);beat=t>20.2 and t<22.3
    sq+=(.018*abs(S(PI*(t-20.2)/.4)) if beat else 0)+(.012*S(t*19) if 23.4<t<25.6 else 0)
    lw=t<FALL;snowplip(c,GX,GYF,GK,t,sq,arm=.9 if beat else .15,lump=lw)
    hs=1-sq;ax=(.9 if beat else .15)*S(t*9)*8*GK
    if lw: wb=.10*S(t*30) if t>21.6 else 0;lumpd(c,LX+(7*S(t*30) if t>21.6 else 0),LY0+ax-12,1.05,1+wb,1-wb)
    joy="open" if t<19.6 else "joy"
    # friends decorate the snow Plip: hat, nose, and the bird on the arm
    s3=.03*S(t*22) if 23.3<t<25.7 else 0;m3="joy" if t>23.2 else("o" if 22.3<t<23.2 else("open" if t>17.4 else "o"))
    hop=26*abs(S(PI*(t-20.2)/.4)) if beat else 0
    pal10(c,"frog",GX,GYF-326*GK*hs,.92,t,hop,s3+squash(t,17.1,.2),m3,(-.4,1),air=1)
    c.save();c.translate(GX,GYF-150*GK*hs);c.rotate(.10*S(t*6));pal10(c,"berry",0,72,.74,t,0,s3+squash(t,17.2,.2),m3,(-.6,.6),air=1,hat=False);c.restore()
    dx,dy=GX+146*GK,GYF-200*GK+ax;pal10(c,"duck",dx-20,dy+6,.70,t,hop*.8,s3+squash(t,17.15,.2),m3,air=1,flap=.6*abs(S(t*13)) if beat or t<18 else 0,q=1 if 18.5<t<18.75 or 23.6<t<23.85 or 24.4<t<24.65 else 0)
    # Plip
    if t>=19.55:
        x,y,k=200,1780,1.06;u=P(t,19.55,20.15)
        if u<1: pal10(c,"plip",lerp(125,x,u),lerp(1425,y,u),lerp(.32,k,u),t,4*110*u*(1-u),0,"open",(0,0),1.8,air=1)
        elif t<HIT:
            h=52*abs(S(PI*(t-20.2)/.4)) if beat else 0
            lk=(.6,-1) if t<21.7 else (0,-1);pal10(c,"plip",x,y,k,t,h,squash(t,20.15,.2)+(.10*P(t,22.6,HIT)),"joy" if beat and t>20.9 and t<21.7 else("open" if t<22.0 else "o"),lk,1.9+.3*S(t*13) if beat else .3)
        else:
            d=t-HIT;sq=squash(t,HIT,.38);shk=.05*S(t*26) if 23.5<t<25.7 else 0
            m="o" if t<23.45 else "joy";pal10(c,"plip",x,y,k,t,0,sq+shk*.5,m,(.5,-.5) if t<23.4 else(0,0),.3 if t<23.4 else 1.5+.4*S(t*14),tilt=shk,col=(.95,.975,1),hat=False)
            c.save();c.translate(x,y);c.scale(k*(1+sq),k*(1-sq));c.translate(0,-150);c.rotate(shk);c.translate(0,150);lumpd(c,14*S(t*5),-330,.62);line(c,[(-88,-46),(-30,-28),(30,-28),(88,-46)],26,RED);c.restore()
    if FALL<=t<HIT: u=P(t,FALL,HIT);lumpd(c,lerp(LX,200,u),lerp(LY0,1400,u*u),lerp(1.05,1.5,u),.92,1.12)
    chunks(c,200,1430,t-HIT,30,32,8,620,430,1900,1.2)
    chunks(c,560,1500,t-17.0,46,46,6,1000,700,1700,1.4)
    c.restore()
def frame(c,t):
    c.new_path();(scene1 if t<T1 else scene2 if t<15.95 else scene3)(c,t);c.new_path();flakes(c,t,120 if t<T1 else 0)
    whiteout(c,t,T1,.22,.35);whiteout(c,t,15.95,.22,.18);whiteout(c,t,LND+.02,.22,.75)
    word(c,"SNOW PLOW,",t,.45,2.75,[TEAL,BLU],170,380);word(c,"GO!",t,.95,2.75,[ORG,RED],280,650)
    word(c,"Push!",t,3.0,4.6,[BLU],240,500);word(c,"BIGGER!",t,5.0,6.8,[PUR],230,480);word(c,"HUGE!",t,7.3,9.0,[RED],330,440)
    word(c,"Uh-oh!",t,9.35,11.0,[ORG],250,440);word(c,"Roll, roll, roll!",t,11.3,13.4,R6,150,420)
    word(c,"Wheee!",t,14.05,15.75,[(1,1,.35),ORG,PINK],270,480)
    word(c,"Snow Plip!",t,17.4,19.8,[SKY,TEAL],190,300);word(c,"HOORAY!",t,20.2,21.9,R6,220,310)
    word(c,"TWO",t,23.4,26.2,[RED],210,290);word(c,"snow Plips!",t,23.7,26.2,[SKY,TEAL],165,485)
if __name__=="__main__": run.main(frame,A)
