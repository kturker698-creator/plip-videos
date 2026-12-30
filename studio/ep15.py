# Episode 15: New Year's Eve on a snowy hill. The baby hedgehog is asleep, so the friends make QUIET fireworks: puff, glow, poof!
# Reusable: hedgie() (baby hedgehog, sleep/half/open eyes, eye reflections), cradle() (rocking walnut shell), drum(), pufflower() (giant winter dandelion), jar() (fireflies),
# bloom() (slow silent fireworks: 0 dandelion, 1 firefly heart, 2 snowflake, 3 daisy), snowhill() (night hill above a village), zoom camera in CAM.
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at,key
SKY=(.20,.62,1);INK=(.16,.12,.25);GOLD=(1,.82,.36);PINK=(1,.50,.68);MINT=(.45,.93,.80);ICE=(.62,.86,1);LILA=(.76,.62,1)
R6=[RED,ORG,(.98,.74,.08),GRN,BLU,PUR];DUR=27.0
_el=D.el
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
def glow(c,x,y,r,col,a):
    if a<=0 or r<1:return
    g=C.RadialGradient(x,y,r*.05,x,y,r);g.add_color_stop_rgba(0,*lt(col,.3),a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,2*PI);c.fill()
def eo(x): return 1-(1-cl(x))**3
def tuft(c,x,y,r,col,a,rot=0):                    # soft little star of fluff
    if r<1 or a<=0:return
    c.set_line_cap(1);c.set_line_width(max(1.5,r*.17));c.set_source_rgba(*col,a);c.new_path()
    for i in range(4): q=rot+i*PI/4;c.move_to(x-r*math.cos(q),y-r*S(q));c.line_to(x+r*math.cos(q),y+r*S(q))
    c.stroke();el(c,x,y,r*.34,r*.34,(1,1,1),a)
def _heart(n):                                    # n points with even spacing on a heart
    p=[(16*S(q)**3/16,-(13*math.cos(q)-5*math.cos(2*q)-2*math.cos(3*q)-math.cos(4*q))/16-.08) for q in [2*PI*i/600 for i in range(601)]];L=[0]
    for a,b in zip(p,p[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    o=[];k=0
    for i in range(n):
        while L[k]<L[-1]*i/n:k+=1
        o.append(p[k])
    return o
HEARTS=[(1,_heart(44)),(.74,_heart(32)),(.46,_heart(20)),(.18,_heart(7))]
def bloom(c,x,y,r,age,cols,kind,life=3.4,seed=0):
    if not 0<age<life:return
    a=1-sm(P(age,life-1.1,life));k=eo(age/1.5);dr=46*max(0,age-1.2)**1.5*.5;y+=dr*.5;c1,c2=cols
    glow(c,x,y,r*1.25*k,c1,.38*a)
    if kind==0:
        for j,(n,q) in enumerate(((22,1),(16,.70),(10,.40))):
            rk=r*q*eo(age/(1.5+.15*j))
            for i in range(n):
                an=2*PI*(i+.5*j)/n+.10*S(age*1.3+j);ex,ey=x+rk*math.cos(an),y+rk*S(an)
                if a>.02:
                    c.set_line_cap(1);c.set_line_width(3);c.set_source_rgba(*c1,.45*a);c.move_to(x+rk*.25*math.cos(an),y+rk*.25*S(an));c.line_to(ex,ey);c.stroke()
                tuft(c,ex,ey+dr*(.4+.6*((i*7)%5)/4),(24-3*j)*min(1,k*1.2),c1 if (i+j)%2 else c2,a,age*.6+i)
        el(c,x,y,20*k,20*k,(1,1,1),a)
    elif kind==1:
        for j,(q,pts) in enumerate(HEARTS):
            for i,(hx,hy) in enumerate(pts):
                ex=x+hx*r*q*k+3*S(age*3+i*1.9);ey=y+hy*r*q*k+3*S(age*2.6+i*2.7)+dr*((i*3)%4)/4
                tw=.80+.20*S(age*3.2+i*2.1);col=c1 if j%2==0 else c2;s=r/290;el(c,ex,ey,27*s,27*s,col,.25*a*tw);el(c,ex,ey,14*s+1,14*s+1,lt(col,.12),a*tw);el(c,ex-2,ey-3,5*s,5*s,(1,1,1),a*tw)
    elif kind==2:
        c.save();c.translate(x,y);c.rotate(.16*S(age*.9)+.12*age)
        for i in range(6):
            c.save();c.rotate(i*PI/3);L=r*k;c.set_line_cap(1);c.set_source_rgba(*(c1 if i%2 else c2),a);c.set_line_width(13);c.move_to(0,-L*.16);c.line_to(0,-L*.92);c.stroke()
            for q,w in((.40,.20),(.62,.25),(.80,.14)):
                kk=P(age,.5+q*.5,1.1+q*.6)
                if kk>0:
                    c.set_line_width(10)
                    for d in(-1,1): c.move_to(0,-L*q);c.line_to(d*L*w*kk,-L*(q+w*.75*kk));c.stroke()
            el(c,0,-L*.96,15,15,(1,1,1),a);c.restore()
        c.restore();tuft(c,x,y,r*.15*k,(1,1,1),a,PI/8)
    else:
        for j,(n,q,w) in enumerate(((14,1,.17),(10,.62,.14))):
            for i in range(n):
                an=2*PI*(i+.5*j)/n+.12*age;rk=r*q*eo((age-.12*j)/1.4)
                if rk>2: c.save();c.translate(x+rk*.70*math.cos(an),y+rk*.70*S(an));el(c,0,0,rk*.32,rk*w,(c1 if j==0 else c2),.88*a,an);el(c,0,0,rk*.18,rk*w*.35,(1,1,1),.45*a,an);c.restore()
        el(c,x,y,r*.17*k,r*.17*k,(1,.95,.7),a)
# ---- props
def hedgie(c,t,eye=0,mouth="sleep",refl=0,yawn=0):   # origin = middle of the head; eye 0 shut .. 1 wide open
    c.save();br=1+.018*S(t*2.4);c.scale(br,br)
    for R,n,col,ph in((150,19,(.40,.27,.26),0),(130,17,(.55,.38,.32),.16)):
        c.new_path()
        for i in range(n*2):
            an=PI*.86+(PI*1.28)*i/(n*2-1)+ph*0;q=R if i%2 else R*.80;c.line_to(q*math.cos(an),q*.98*S(an)+8)
        c.line_to(90,90);c.line_to(-90,90);c.close_path();c.set_line_join(1);c.set_line_width(8);c.set_source_rgb(*col);c.stroke_preserve();c.fill()
    for d in(-1,1): ball(c,d*82,-52,27,27,(.62,.43,.36));el(c,d*82,-50,15,15,(1,.70,.68))
    c.new_path();c.move_to(0,-62);c.curve_to(38,-92,104,-52,102,18);c.curve_to(100,78,50,98,0,98);c.curve_to(-50,98,-100,78,-102,18);c.curve_to(-104,-52,-38,-92,0,-62);c.close_path();shade(c,(1,.87,.72),0,0,110);c.fill()
    b=eye*(blink(t,2.4) if eye>.95 else 1)
    for d in(-1,1):
        ex=d*46
        if b<.12: c.new_path();c.set_line_cap(1);c.set_line_width(9);c.set_source_rgb(*INK);c.arc(ex,2,19,PI*.12,PI*.88);c.stroke()
        else:
            el(c,ex,6,25,31*b,INK)
            if b>.5:
                el(c,ex-8,-6,9,10,(1,1,1),1-refl*.4);el(c,ex+9,16,5,5,(1,1,1),.9)
                if refl>0:                          # fireworks mirrored in the eyes
                    for i in range(8): an=i*PI/4+t*.4;q=(7+9*((t*.7)%1));el(c,ex+3+q*math.cos(an),6+q*S(an),3.2,3.2,(GOLD,PINK,MINT,ICE)[i%4],refl*(1-.6*((t*.7)%1)))
        el(c,d*74,38,19,12,(1,.50,.50),.6)
    el(c,0,30,15,11,(.36,.20,.24));el(c,-4,26,5,3.5,(1,1,1),.8)
    if yawn>.05: el(c,0,62,20*yawn+4,25*yawn+3,(.45,.10,.20));el(c,0,62+14*yawn,12*yawn,9*yawn,(1,.45,.5))
    elif mouth=="wow": el(c,0,62,14,17,(.45,.10,.20));el(c,0,70,9,7,(1,.45,.5))
    elif mouth=="joy": c.new_path();c.move_to(-24,52);c.curve_to(-20,90,20,90,24,52);c.close_path();c.set_source_rgb(.45,.10,.20);c.fill()
    else: c.new_path();c.set_line_width(7);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(0,44,14,PI*.15,PI*.85);c.stroke()
    c.restore()
def cradle(c,x,y,t,eye,mouth,refl,yawn,up=0,k=1):
    el(c,x,y+6,190*k,24*k,(.10,.16,.36),.30)
    c.save();c.translate(x,y);c.scale(k,k);c.rotate(.055*S(t*2*PI/3.6))
    c.new_path();c.move_to(-196,-176);c.curve_to(-140,-214,140,-214,196,-176);c.line_to(120,-100);c.line_to(-120,-100);c.close_path();c.set_source_rgb(.36,.22,.20);c.fill()
    el(c,0,-196,150,40,(.97,.95,1));c.save();c.translate(0,-238-16*up);hedgie(c,t,eye,mouth,refl,yawn);c.restore()
    # blanket with paws
    c.new_path();c.move_to(-170,-168);c.curve_to(-110,-206,-40,-150,0,-166);c.curve_to(40,-150,110,-206,170,-168);c.line_to(120,-100);c.line_to(-120,-100);c.close_path();lin(c,-200,-60,(.56,.50,.96),(.38,.34,.80));c.fill()
    for i in range(9): tuft(c,-128+32*i,-122+(26 if i%2 else 0),9,(1,.92,.62),.95)
    for d in(-1,1): ball(c,d*44,-164-14*up,21,17,(1,.85,.70))
    # walnut shell
    c.new_path();c.move_to(-200,-172);c.curve_to(-196,-30,-90,6,0,6);c.curve_to(90,6,196,-30,200,-172);c.curve_to(120,-110,-120,-110,-200,-172);c.close_path();shade(c,(.80,.56,.36),0,-100,190);c.fill()
    for s in(-1,1):
        for q,a in((.18,.9),(.45,.8),(.75,.7)): c.new_path();c.move_to(s*200*q,-126-(26 if q>.5 else 4));c.curve_to(s*(200*q+18),-90,s*(170*q-10),-60,s*140*q*a,-14);c.set_line_width(6);c.set_line_cap(1);c.set_source_rgb(.62,.40,.25);c.stroke()
    c.new_path();c.move_to(-200,-172);c.curve_to(-120,-110,120,-110,200,-172);c.set_line_width(16);c.set_line_cap(1);c.set_source_rgb(.93,.72,.50);c.stroke();c.restore()
def drum(c,x,y,sq,snow):                           # y = foot of the drum, 150 high; coloured snow on its skin
    el(c,x,y+4,140,20,(.10,.16,.36),.30);c.save();c.translate(x,y);c.scale(1+sq*.4,1-sq)
    c.new_path();c.move_to(-122,-140);c.line_to(-112,-10);c.curve_to(-70,18,70,18,112,-10);c.line_to(122,-140);c.close_path();lin(c,-140,10,(1,.42,.46),(.78,.20,.34));c.fill()
    for i in range(6): line(c,[(-114+38*i,-122),(-95+38*i,-8+6*S((i+.5)*PI/6))],7,(1,.93,.80));line(c,[(-95+38*i,-8+6*S((i+.5)*PI/6)),(-76+38*i,-122)],7,(1,.93,.80))
    for yy,h in((-140,24),(-8,20)): el(c,0,yy+h*.5,126 if yy<-50 else 114,24 if yy<-50 else 20,GOLD) if yy<-50 else None
    el(c,0,-142,124,26,(1,.97,.90));el(c,0,-142,104,19,(.93,.88,.86))
    if snow>0:
        c.new_path();c.move_to(-100*snow**.3,-140);c.curve_to(-70,-140-62*snow,-30,-146-86*snow,0,-146-84*snow);c.curve_to(36,-146-80*snow,74,-140-56*snow,100*snow**.3,-140);c.curve_to(60,-122,-60,-122,-100*snow**.3,-140);c.close_path();lin(c,-226,-125,(1,1,1),(.72,.88,1));c.fill()
        for i in range(8): el(c,-60+17*i,-146-24*snow-30*snow*S(i*.45),4,4,(MINT,LILA,ICE)[i%3],snow)
    c.restore()
def stick(c,x,y,a):
    c.save();c.translate(x,y);c.rotate(a);line(c,[(0,0),(0,-105)],14,(.88,.66,.42));ball(c,0,-112,21,21,(1,.95,.86));c.restore()
def pufflower(c,x,y,hh,r,t,full,lean=0,ph=0):       # full 1 = all seeds, 0 = blown empty
    sw=10*S(t*1.4+ph)+lean;hx,hy=x+sw,y-hh
    c.new_path();c.move_to(x,y);c.curve_to(x-6,y-hh*.4,hx,hy+hh*.3,hx,hy);c.set_line_width(max(6,r*.13));c.set_line_cap(1);c.set_source_rgb(.36,.66,.56);c.stroke()
    for d in(-1,1): c.new_path();c.move_to(x,y);c.curve_to(x+d*r*.5,y-r*.7,x+d*r*.9,y-r*.6,x+d*r*1.1,y-r*.25);c.curve_to(x+d*r*.7,y-r*.3,x+d*r*.3,y-r*.1,x,y);c.set_source_rgb(.30,.60,.52);c.fill()
    n=26
    for j,q in enumerate((1,.62)):
        m=n if j==0 else 14
        for i in range(m):
            if (i*7+j*3)%m>=full*m: continue
            a=2*PI*(i+.5*j)/m;ex,ey=hx+r*q*math.cos(a),hy+r*q*S(a);c.set_line_width(2.5);c.set_source_rgba(.92,.96,1,.7);c.move_to(hx,hy);c.line_to(ex,ey);c.stroke();tuft(c,ex,ey,r*.20,(1,1,1),.95,i)
    ball(c,hx,hy,r*.2,r*.2,(.95,.80,.52));return hx,hy
def jar(c,x,y,t,n,lid):
    el(c,x,y+2,58,10,(.10,.16,.36),.3);glow(c,x,y-60,130,(1,.85,.4),.10+.05*n)
    rr(c,x-50,y-116,100,116,26);c.set_source_rgba(.85,.96,1,.32);c.fill_preserve();c.set_line_width(6);c.set_source_rgba(1,1,1,.85);c.stroke()
    for i in range(n): fx=x+30*S(t*1.7+i*2.1);fy=y-56+34*S(t*1.3+i*1.3);el(c,fx,fy,15,15,(1,.85,.4),.3);el(c,fx,fy,7,7,(1,.97,.70))
    line(c,[(x-32,y-92),(x-32,y-52)],7,(1,1,1))
    c.save();c.translate(x+45,y-120);c.rotate(1.9*lid);c.translate(-45,0);box(c,-42,-16,84,22,8,(1,.62,.40));c.restore()
# ---- place
rn=random.Random(15);ST=[(rn.uniform(-60,W+60),rn.uniform(-40,1050),rn.uniform(2,5),rn.uniform(0,6)) for _ in range(110)]
FLK=[(rn.uniform(0,W),rn.uniform(0,H),rn.uniform(3,7),rn.uniform(0,6),rn.uniform(26,52)) for _ in range(46)]
HS=[];_x=-50
while _x<1120: _w=rn.uniform(58,92);HS.append((_x,_w,rn.uniform(38,74),1262+rn.uniform(-8,16),rn.choice([(.36,.42,.72),(.44,.38,.70),(.32,.48,.74)]),rn.random()));_x+=_w+rn.uniform(4,22)
def house(c,x,w,h,y,col,u):
    c.rectangle(x,y-h,w,h+90);c.set_source_rgb(*col);c.fill();c.new_path();c.move_to(x-9,y-h+3);c.line_to(x+w/2,y-h-36);c.line_to(x+w+9,y-h+3);c.close_path();c.set_source_rgb(.88,.93,1);c.fill()
    for i in(0,1): c.rectangle(x+w*(.18+.42*i),y-h+15,w*.22,16);c.set_source_rgb(*((1,.84,.46) if (u*10+i)%2<1.5 else (.55,.60,.86)));c.fill()
BG=None
def snowhill(c,t,lights):
    global BG
    if BG is None:
        BG=C.ImageSurface(C.FORMAT_RGB24,1320,2160);b=C.Context(BG);b.translate(120,120)
        g=C.LinearGradient(0,-100,0,1300)
        for p,col in((0,(.03,.09,.26)),(.5,(.06,.24,.46)),(.85,(.16,.48,.62)),(1,(.42,.70,.74))): g.add_color_stop_rgb(p,*col)
        b.set_source(g);b.paint()
        for pts,a,z in(([1190,1110,1170,1080,1165,1100,1190],(.30,.52,.70),(.40,.62,.76)),([1235,1200,1215,1170,1205,1190,1225],(.22,.38,.62),(.30,.48,.70))):
            lin(b,1080,1320,a,z);b.save();b.translate(-120,0);b.scale(1.23,1);hill(b,pts,0);b.fill();b.restore()
        for q in HS: house(b,*q)
        # clock tower without a face
        b.rectangle(884,1080,70,200);b.set_source_rgb(.40,.40,.70);b.fill();b.new_path();b.move_to(872,1084);b.line_to(919,1000);b.line_to(966,1084);b.close_path();b.set_source_rgb(.90,.95,1);b.fill()
        el(b,919,1126,25,25,(1,.93,.70));line(b,[(919,1126),(919,1108)],5,INK);line(b,[(919,1126),(915,1112)],5,INK)
        def hl(pts,a,z,y): lin(b,y,y+480,a,z);b.save();b.translate(-130,0);b.scale(1.25,1.05);hill(b,pts,0);b.fill();b.restore()
        hl([1340,1270,1235,1228,1240,1262,1330],(.80,.90,1),(.55,.70,.94),1270)
        hl([1560,1490,1470,1500,1475,1482,1540],(.93,.97,1),(.62,.76,.97),1530)
        r=random.Random(4)
        for _ in range(60): x,y=r.uniform(-80,W+80),r.uniform(1660,1990);el(b,x,y,r.uniform(3,6),r.uniform(2,4),(1,1,1),.8)
    c.set_source_surface(BG,-120,-120);c.paint()
    for x,y,r,p in ST: el(c,x,y,r,r,(1,.98,.88),.50+.35*S(t*1.4+p))
    for x,y,r,col,a in lights:                       # soft colour on the snow
        if a>0: c.save();c.rectangle(-120,1290,1320,800);c.clip();c.translate(x,1560);c.scale(1,.55);glow(c,0,0,620,col,.34*a);c.restore()
# ---- show: (start, x, y, radius, colours, kind, life)
SH=[(8.05,540,940,300,((1,1,1),GOLD),0,3.5),(11.55,540,960,290,(PINK,(1,.80,.45)),1,3.6),(15.15,540,950,305,(ICE,LILA),2,3.6),
    (18.0,215,800,175,(GOLD,(1,1,1)),3,4.8),(18.25,850,810,190,(MINT,ICE),0,4.8),(18.6,545,1070,170,(PINK,LILA),3,2.9),
    (20.3,205,1105,150,(PINK,(1,.8,.45)),1,3.9),(20.6,540,935,200,((1,1,1),LILA),2,3.9),(20.9,880,1120,140,(GOLD,ORG),3,3.8),(22.4,190,790,130,(MINT,ICE),0,3.2),(22.6,900,780,130,(LILA,PINK),3,3.0)]
CAM=[(0,(1.10,560,1010)),(1.55,(1.10,560,1010)),(2.05,(1.72,612,1400)),(3.35,(1.72,612,1400)),(3.8,(1,540,960)),(18.75,(1,540,960)),(19.15,(2.05,540,1390)),(20.1,(2.05,540,1390)),(20.55,(1,540,960)),(24,(1,540,960)),(27,(1.09,540,1090))]
CX,CY=540,1776
def lids(t,ph):                                    # at the end the friends fall asleep, only Frog stays awake for one last tiny tap
    if t<24.2: return blink(t,ph)
    if ph==.6: return 1
    if ph==0 and 25.4<t<26.5: return 1
    return max(.1,1-P(t,24.2+.2*ph,24.7+.2*ph))
def frame(c,t):
    D.blink=lids
    D.shadow=lambda c,x,y,r,h:(lambda k:el(c,x,y,r*k,r*.2*k,(.10,.16,.36),.24*k))(1/(1+h/250))
    c.save();z,cx,cy=key(t,CAM);c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy)
    li=[(x,y,r,cs[0],min(1,(t-a)/.8)*(1-P(t,a+lf-1.1,a+lf))) for a,x,y,r,cs,k,lf in SH if a<t<a+lf]
    snowhill(c,t,li)
    for i,(a,x,y,r,cs,k,lf) in enumerate(SH): bloom(c,x,y,r,t-a,cs,k,lf,i)
    for i,(x,y,r,p,v) in enumerate(FLK):
        if i%2: el(c,(x+22*S(t*.9+p))%W,(y+v*t)%H,r,r,(1,1,1),.65)
    party=18.0<t<22.6;sleepy=sm(P(t,23.2,24.4))
    sway=.07*S(t*2*PI/3.6)
    up=(3.9<t<5.2)
    watch=any(a+.2<t<a+2.6 for a,*_ in SH[:3])
    hop=lambda ph=0:(20*abs(S(PI*t/.6+ph)) if party else 0)
    pufflower(c,1010,1470,120,42,t,1,0,2);pufflower(c,70,1440,100,36,t,1,0,1)
    # ---- Berry with the jar of fireflies, Duck
    open_=back(P(t,10.95,11.3))*(1-P(t,13.6,14));bj=jump(t,10.75,.4,46)
    bm="open" if party or 10.7<t<12.6 else("smile")
    at(c,440,1500,.88,lambda:berry(c,0,0,bj+hop(),t,squash(t,11.15,.12),bm,sway*(1 if party or t>22 else .4)+.10*sleepy))
    dq=1 if party and t<19.5 else 0
    at(c,690,1490,.86,lambda:duck(c,0,0,hop(.7),t,0,.6*abs(S(t*6))*dq,-sway*.7-.06*sleepy,.35*abs(S(t*8))*party))
    jar(c,306,1560,t,7 if t<11.0 else (0 if t<25 else 2),max(0,open_))
    # fireflies fly up and form the heart
    if 11.0<t<12.4:
        for i in range(26):
            u=(t-11.0-.018*i)/.75
            if 0<u<1:
                e=sm(u);x=lerp(306,540,e)+70*S(u*PI*1.5+i*1.7)*(1-u*.6);y=lerp(1440,960,e);el(c,x,y,22,22,PINK,.3);el(c,x,y,9,9,(1,.95,.72))
    # ---- Frog and the drum
    fy=1624;fx=905;fh=0;fsq=0;air=0;dsq=0;fm="smile";snow=sm(P(t,8,13.8))*(1 if t<15.02 else 0)
    if t<.42: fm="open"
    if 5.6<t<7.2 or watch: fm="open"
    if 14.0<t<14.4: fsq=.22*sm(P(t,14.0,14.35))
    on=0
    if 14.4<=t<15.0: u=P(t,14.4,15.0);fh=0;fy=lerp(1624,1566,u)-4*330*u*(1-u);air=S(PI*u);fm="open";on=1
    elif 15.0<=t<17.2: fy=1566;fsq=squash(t,15.0,.26);dsq=squash(t,15.0,.20);fy=1566+70*max(0,dsq);fm="open";on=1
    elif 17.2<=t<17.75: u=P(t,17.2,17.75);fy=lerp(1566,1624,u)-4*120*u*(1-u);on=1 if u<.5 else 0
    if party: fm="open";fh=hop(.4)
    tap=t>25.0;dsq+=squash(t,25.32,.05)
    fr=lambda:at(c,fx,fy,1.02,lambda:frog(c,0,0,fh,t,fsq,fm,air,.999),0 if on else sway*.6-(.10*sleepy if t<24.9 else 0))
    if not on: fr()
    if t<14.2 or t>24.7:
        if t<.42: r=.9;l=-.9
        elif t<3.7: r=.95+.05*S(t*30)*(1-P(t,.42,.9));l=-r                 # frozen just before the BOOM
        else: q=sm(P(t,3.7,4.4));r=lerp(.95,2.35,q);l=-r
        a=1
        if t<14.2 and t<13.9 or t>24.7:
            if t<14.2: hy=fy-66;q=.55 if t<3.7 else 1;stick(c,fx-86,hy,l*q);stick(c,fx+86,hy,r*q)
    drum(c,fx,1712,dsq,snow)
    if t>24.7: stick(c,fx+100,1548,lerp(.9,-.15,sm(P(t,24.7,25.05)))-1.66*S(PI*P(t,25.16,25.48)))
    if on: fr()
    if 15.0<t<16.4:                                  # poof: soft snow cloud, flakes rise into the sky
        d=t-15.0
        for i in range(18): an=PI+PI*i/17;q=eo(d/.8)*(110+50*((i*5)%4)/3);el(c,fx+q*1.25*math.cos(an),1560+q*.62*S(an),40*(1-P(d,.3,1.2)),34*(1-P(d,.3,1.2)),(.94,.98,1),.85*(1-P(d,.4,1.3)))
        for i in range(24):
            u=(d-.012*i)/.8
            if 0<u<1: e=sm(u);tuft(c,lerp(fx,540,e)+90*S(i*2.3)*S(PI*u),lerp(1540,950,e),15,(ICE,LILA,(1,1,1))[i%3],1,t*2+i)
    if 25.32<t<26.6:
        d=t-25.32
        for i in range(6): u=P(d,.02*i,.9+.05*i);tuft(c,fx+(i-2.5)*30*(1+u),1556-110*S(u*PI*.6),13,(1,1,1),(1-u))
    # ---- Plip and the giant puff flower
    full=1-sm(P(t,7.55,8.15)) if t<17 else 0
    lean=26*sm(P(t,7.4,7.7))*(1-P(t,8.0,8.5))
    px,py,h,sq,look,m,arms,tl=176,1640,0,0,(.6,0),"smile",.15+.1*S(t*3),0
    HX,HY=772,1806                                    # in front of the drum for SHHH
    if t<.42: u=P(t,0,.40);px=lerp(300,HX,u);py=lerp(1660,HY,u);h=4*190*u*(1-u)+110*(1-u);m="open";arms=1.7;tl=.18*S(PI*u)
    elif t<3.6: px,py=HX,HY;sq=squash(t,.42,.20);look=(.9,-.2);m="o";arms=1.55;tl=.05
    elif t<5.4:
        u=P(t,3.75,4.5);px=lerp(HX,176,sm(u));py=lerp(HY,1640,u);h=4*330*u*(1-u);look=(1,.1) if t<4.6 else (.2,-1);m="smile" if t<4.6 else "o"
    elif t<7.2: h=jump(t,5.4,.5,120);sq=squash(t,5.9,.2);m="open" if t<6.8 else "smile";arms=1.8 if t<6.6 else .4;look=(.7,-.6)
    elif t<8.3:
        if t<7.55: tl=-.13*sm(P(t,7.2,7.5));sq=-.06*P(t,7.2,7.5);m="smile" if t<7.25 else "o"
        else: tl=.15*S(PI*P(t,7.55,8.3));m="o";sq=.08*S(PI*P(t,7.55,8.0))
        look=(1,-.3);arms=-.1
    elif watch or 8.3<t<10: look=(.8,-1);m="open";arms=.8+.2*S(t*4)
    if 14.4<t<15.1: look=(1,-.4);m="o"
    if 22.6>t>17.9: look=(.7,-1);m="joy" if int((t-18)/1.2)%2 else "open";h=hop(.2);arms=1.6+.3*S(t*7)
    if t>=22.6: look=(.8,.3);m="smile";arms=.1;tl=sway*.7+.05*sleepy
    if 25.32<t<26.3: look=(1,0);m="o";arms=1.2
    front=t<3.75
    pf=lambda:at(c,px,py,.92 if t>4.5 else lerp(.80,.92,P(t,3.75,4.5)),lambda:plip(c,0,0,h,SKY,t,sq,look,m,arms,tl))
    flowerat=lambda:pufflower(c,296,1655,300,84,t,full,lean)
    flowerat()
    if not front: pf()
    if 7.5<t<9.2:                                    # seeds sail up
        for i in range(34):
            u=(t-7.55-.012*i)/.95
            if 0<u<1: e=sm(u);tuft(c,lerp(312,540,e)+110*S(i*1.9)*S(PI*u),lerp(1355,940,e)+40*S(i*3.1)*S(PI*u),17,(1,1,1),1,t*2+i)
        if t<8.2:
            for i in range(5): u=((t-7.5)*2.2+i*.2)%1;line(c,[(238+60*u,1475-95*u+(i-2)*13),(262+60*u,1457-95*u+(i-2)*13)],6,(.85,.95,1))
    # ---- baby
    eye=0;bm_="sleep";ya=0;refl=0;upb=0
    if t>18.2: eye=back(P(t,18.35,19.1))*(1-sm(P(t,22.7,23.3)));bm_="wow" if t<20.3 else("joy" if t<22.7 else "sleep");refl=P(t,19,19.3)*(1-P(t,22,22.6));upb=sm(P(t,18.3,18.9))*(1-sm(P(t,23.4,24)))
    if 22.6<t<23.9: ya=S(PI*P(t,22.6,23.9))
    if t<1 : eye=0
    cradle(c,CX,CY,t,max(0,min(1.05,eye)),bm_,refl,ya,upb,.96)
    if front: pf()
    if (.9<t<17.8 or t>24):
        for i in range(3):
            u=(t*.42+i/3)%1;s=20+26*u;x=CX+118+58*u+10*S(t*2+i);y=1500-150*u
            c.save();c.translate(x,y);c.rotate(-.12);c.new_path();c.move_to(-s/2,-s/2);c.line_to(s/2,-s/2);c.line_to(-s/2,s/2);c.line_to(s/2,s/2);c.set_line_join(1);c.set_line_cap(1);c.set_line_width(s*.52);c.set_source_rgba(1,1,1,S(PI*u));c.stroke_preserve();c.set_line_width(s*.22);c.set_source_rgba(.42,.38,.95,S(PI*u));c.stroke();c.restore()
    c.restore()
    for i,(x,y,r,p,v) in enumerate(FLK):
        if not i%2: el(c,(x+30*S(t*.8+p))%W,(y+v*1.5*t)%H,r*1.5,r*1.5,(1,1,1),.55)
    word(c,"SHHH!",t,-.7,1.75,[(.30,.55,.98)],290,480)
    word(c,"Baby is",t,2.0,3.5,[PUR],170,340);word(c,"sleeping.",t,2.2,3.5,[PUR],200,560)
    word(c,"No BOOM?",t,3.85,5.35,[(.98,.36,.42)],220,480)
    word(c,"QUIET",t,5.45,7.2,[BLU],230,350);word(c,"fireworks!",t,5.7,7.2,R6,200,590)
    word(c,"Puff!",t,7.55,9.9,[(.98,.70,.10)],270,480);word(c,"Glow!",t,11.0,13.4,[(.98,.38,.60)],270,480);word(c,"Poof!",t,15.0,17.3,[(.30,.62,.98)],270,480)
    word(c,"Wow!",t,18.95,20.2,[BLU],280,450)
    word(c,"Happy",t,20.6,22.9,R6,190,330);word(c,"New Year!",t,20.85,22.9,R6,215,570)
    word(c,"Good night!",t,23.6,28,[(.40,.42,.95)],200,470)
if __name__=="__main__": run.main(frame,A)
