# Episode 16: pirate ship, a treasure island that giggles, and turns out to be a giant turtle with an itchy spot.
# Reusable: ship() (sailing ship), hat() (pirate hat), turtle() (island cover 0-1, head, moods, kicking flipper; also as baby), palmtree(), spade(), chest(), coin(), sea()/swell(), crew().
import sys,random
import draw as D, run
from draw import *
from ep3 import rr,box,line,at
SKYB=(.16,.60,1);INK=(.16,.12,.25);WOOD=(.72,.44,.26);GOLD=(1,.78,.18);SAND=(.99,.86,.56);NAVY=(.20,.20,.42)
SHELL=(.50,.42,.86);SKIN=(.74,.88,.40);PINK=(1,.55,.68);AQ=(.25,.80,.80)
R6=[RED,ORG,(.95,.72,.05),GRN,BLU,PUR];NONE=lambda *a:None;SHD=D.shadow;DUR=25.0;WL=1400;K=.72
_el=D.el
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
rn=random.Random(16)
# ---- time line
DIG=[7.5,8.0,10.0,10.25,10.5]
T_LAND,T_RISE,T_DIP,T_OPEN,T_BABY=1.0,12.3,17.6,19.0,21.4
HOP={"frog":(4.55,5.15),"plip":(4.75,5.4),"berry":(4.95,5.6),"duck":(5.1,5.85)}
SPOT={"plip":(-82,-205),"berry":(-290,-190),"frog":(215,-205),"duck":(368,-172)}
DECK={"plip":(-225,-196),"berry":(75,-186),"frog":(225,-196),"duck":(-10,-640)}
def shipx(t):
    u=P(t,0,4.9);return lerp(-2950,-850,1-(1-u)**1.7)
def shippose(t):
    y=8*S(t*2.6);r=.025*S(t*2.1+1)
    if t<T_LAND: u=t/T_LAND;y=-250*(1-u*u)+20*u;r=lerp(-.20,.13,sm(u))
    elif t<2.4: y+=60*math.exp(-3.2*(t-1))*math.cos(7*(t-1));r+=.13*math.exp(-3*(t-1))*math.cos(6*(t-1))
    return shipx(t),y,r
def on_ship(t,p):
    x,y,r=shippose(t);return x+p[0]*math.cos(r)-p[1]*S(r),y+p[0]*S(r)+p[1]*math.cos(r)
def cam(t):
    k=sm(P(t,3.0,5.0));cx=lerp(shipx(t)+20,0,k);z=1.10+.06*sm(P(t,6.9,7.4))
    q=sm(P(t,T_RISE-.1,T_RISE+.6));cx=lerp(cx,108,q);z=lerp(z,.735,q)
    cy=0
    return cx,z
def rise(t): return 120*back(P(t,T_RISE,T_RISE+.9))
def quake(t):                                    # how much the island laughs
    q=0
    for a,b,s in((8.15,9.4,.45),(10.6,12.2,1),(12.2,13.0,.7),(15.2,17.5,.22),(21.7,24.9,.16)):
        q=max(q,s*sm(P(t,a,a+.15))*(1-sm(P(t,b-.4,b))))
    return q
# ---- props
def hat(c,x,y,w,col=NAVY,emb=1):                 # pirate hat, (x,y) = middle of the brim
    c.save();c.translate(x,y);c.scale(w/100,w/100);c.new_path();c.move_to(-100,6);c.curve_to(-92,-40,-60,-46,-46,-66);c.curve_to(-26,-104,26,-104,46,-66);c.curve_to(60,-46,92,-40,100,6);c.curve_to(60,-14,-60,-14,-100,6);c.close_path()
    lin(c,-100,10,lt(col,.22),col);c.fill_preserve();c.set_line_width(9);c.set_line_join(1);c.set_source_rgb(*GOLD);c.stroke()
    if emb: c.new_path();c.move_to(0,-78);c.curve_to(4,-62,20,-52,20,-38);c.arc(0,-38,20,0,PI);c.curve_to(-20,-52,-4,-62,0,-78);c.close_path();c.set_source_rgb(.97,.98,1);c.fill();[el(c,d*7,-38,3.6,4.6,INK) for d in(-1,1)]
    c.restore()
def spade(c):                                    # hand at 0,0, blade below
    line(c,[(0,-95),(0,70)],15,(.80,.55,.32));line(c,[(-26,-98),(26,-98)],16,ORG)
    c.new_path();c.move_to(-36,62);c.line_to(36,62);c.curve_to(40,110,20,138,0,150);c.curve_to(-20,138,-40,110,-36,62);c.close_path();lin(c,60,150,(.88,.91,.97),(.62,.68,.80));c.fill();line(c,[(0,74),(0,122)],6,(.97,.98,1))
def scope(c): box(c,-70,-15,60,30,6,GOLD);box(c,-125,-20,62,40,6,ORG);el(c,-125,0,8,20,(.7,.9,1))
def crew(c,who,x,y,t,k=K,sq=0,rot=0,mouth="smile",look=(0,0),arms=.2,tool=None,flip=1,air=0,shd=1,qk=0,flap=0):
    D.shadow=SHD if shd else NONE
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k*(1+sq)*flip,k*(1-sq))
    if who=="plip":
        plip(c,0,0,0,SKYB,t,0,look,mouth,arms);hat(c,0,-268,98)
        if tool: c.save();c.translate(142,-96);c.translate(tool[0],tool[1]);c.rotate(tool[2]);spade(c);c.restore();el(c,140+tool[0]*.8,-92+tool[1]*.7,23,21,dk(SKYB,.12))
    elif who=="berry": berry(c,0,0,0,t,0,mouth);hat(c,0,-206,70,RED)
    elif who=="duck":
        duck(c,0,0,0,t,0,qk,0,flap,mouth);hat(c,-38,-228,66,(.12,.50,.52))
        if tool: c.save();c.translate(-78,-186);c.rotate(tool[2]);scope(c);c.restore()
    else: frog(c,0,0,0,t,0,"open" if mouth in("joy","open") else "smile",air);hat(c,0,-160,56,PUR,0)
    c.restore();D.shadow=SHD
def ship(c,t,crewfn):
    c.save();x,y,r=shippose(t);c.translate(x,y);c.rotate(r)
    line(c,[(-10,-150),(-10,-640)],24,(.62,.38,.24))
    for a,b in(((-10,-620),(385,-215)),((-10,-620),(-385,-245))): line(c,[a,b],5,(.55,.40,.35))
    # flag on the stern
    line(c,[(-368,-250),(-368,-560)],14,(.62,.38,.24));c.new_path();c.move_to(-368,-552);n=8
    for i in range(n+1): c.line_to(-368-i*17,-552+9*S(t*9-i*.8)*i/n)
    for i in range(n,-1,-1): c.line_to(-368-i*17,-470+9*S(t*9-i*.8)*i/n)
    c.close_path();c.set_source_rgb(*RED);c.fill();el(c,-438,-511+5*S(t*9-3),18,18,(1,1,1));el(c,-368,-566,13,13,GOLD)
    # sail, striped
    pf=26+8*S(t*2.3);c.new_path();c.move_to(-215,-560);c.line_to(195,-560);c.curve_to(215+pf,-470,215+pf,-370,225,-285);c.curve_to(120,-262+pf*.4,-120,-262+pf*.4,-245,-285);c.curve_to(-215+pf,-370,-215+pf,-470,-215,-560);c.close_path()
    lin(c,-560,-270,(1,1,1),(.90,.94,1));c.fill_preserve();c.save();c.clip()
    for i in range(3): c.rectangle(-300,-520+i*92,620,42);c.set_source_rgb(*lt(AQ,.12));c.fill()
    c.restore()
    c.save();c.translate(0,-412);c.scale(1.7,1.7);c.new_path();c.move_to(0,-52);c.curve_to(6,-24,36,-10,36,16);c.arc(0,16,36,0,PI);c.curve_to(-36,-10,-6,-24,0,-52);c.close_path();c.set_line_width(9);c.set_source_rgb(1,1,1);c.stroke_preserve();shade(c,SKYB,0,10,40);c.fill();c.restore()
    line(c,[(-235,-562),(215,-562)],20,(.62,.38,.24));
    crewfn("nest");box(c,-92,-648,164,66,14,WOOD);rr(c,-102,-656,184,18,9);c.set_source_rgb(*GOLD);c.fill()
    # wheel post, deck crew
    crewfn("deck")
    # hull
    c.new_path();c.move_to(-400,-262);c.line_to(-290,-258);c.curve_to(-285,-190,-200,-186,0,-184);c.curve_to(160,-184,250,-196,300,-232);c.curve_to(340,-262,400,-268,440,-262);c.curve_to(420,-120,370,40,250,120);c.curve_to(120,165,-160,165,-290,120);c.curve_to(-370,30,-395,-120,-400,-262);c.close_path()
    lin(c,-262,60,lt(WOOD,.20),dk(WOOD,.18));c.fill_preserve();c.save();c.clip()
    for i in range(5): c.new_path();c.move_to(-420,-140+i*42);c.curve_to(-200,-118+i*42,200,-118+i*42,440,-150+i*42);c.set_line_width(5);c.set_source_rgba(.35,.18,.12,.35);c.stroke()
    c.new_path();c.move_to(-420,-262);c.line_to(-290,-262);c.curve_to(-285,-192,-200,-188,0,-186);c.curve_to(160,-186,250,-198,300,-234);c.curve_to(340,-264,400,-270,450,-264);c.set_line_width(44);c.set_source_rgb(*GOLD);c.stroke();c.restore()
    for i in range(4):
        px=-215+i*140;el(c,px,-82,34,34,GOLD);el(c,px,-82,25,25,(.36,.70,.95));el(c,px-8,-90,9,6,(1,1,1),.9,-.6)
    line(c,[(425,-258),(530,-325)],18,(.62,.38,.24));el(c,532,-327,13,13,GOLD)
    c.restore()
def helm(c,x,y,t):
    c.save();c.translate(x,y);line(c,[(0,0),(0,-80)],20,dk(WOOD,.2));c.translate(0,-100);c.rotate(.5*S(t*2.2))
    for i in range(4): c.rotate(PI/4);line(c,[(-66,0),(66,0)],10,dk(WOOD,.1))
    c.new_path();c.arc(0,0,46,0,2*PI);c.set_line_width(13);c.set_source_rgb(*lt(WOOD,.1));c.stroke();el(c,0,0,13,13,GOLD);c.restore()
def palmtree(c,x,y,s,t,sw):
    c.save();c.translate(x,y);c.scale(s,s);tx,ty=30+sw*60,-235
    for i in range(9):
        u=i/8;px=lerp(0,tx,u*u);py=lerp(0,ty,u);el(c,px,py,25-8*u,21,(.80,.56,.34) if i%2 else (.70,.46,.28))
    for i,a in enumerate((-2.95,-2.35,-1.75,-1.1,-.45,.15,-3.4)):
        a+=.06*S(t*2+i)+sw*.35;L=165;ex,ey=tx+L*math.cos(a),ty+L*S(a)*.75+55;mx,my=tx+L*.55*math.cos(a),ty+L*.72*S(a)-42
        c.new_path();c.move_to(tx,ty-14);c.curve_to(mx,my-26,mx,my-26,ex,ey);c.curve_to(mx,my+34,mx,my+34,tx,ty+12);c.close_path();c.set_source_rgb(*((.24,.70,.38),(.34,.80,.42))[i%2]);c.fill()
    for d,e in((-16,6),(14,10),(0,20)): ball(c,tx+d,ty+e,15,15,(.62,.38,.24))
    c.restore()
def dome(c):
    c.new_path();c.move_to(-505,260);c.curve_to(-520,-120,-330,-425,0,-425);c.curve_to(330,-425,520,-120,505,260);c.close_path()
def cross(c,x,y,s,k=1):
    c.save();c.translate(x,y);c.scale(k,k*.82)
    for w,col in((40,(1,1,1)),(26,RED)): line(c,[(-s,-s),(s,s)],w,col);line(c,[(s,-s),(-s,s)],w,col)
    c.restore()
def turtle(c,t,cov,head,mood="smile",look=(-.6,-.2),kick=0,xk=1,sw=0,baby=0,headdraw=None):
    # origin: middle of the shell at the water line. cov 0 island .. 1 turtle; head 0 under water .. 1 up
    hx,hy=655,-105+(1-head)*360+6*S(t*2.4)
    if head>0:                                   # tail, neck and head
        c.new_path();c.move_to(-470,40);c.curve_to(-560,0,-590,-10,-620,-45);c.curve_to(-600,20,-560,70,-470,100);c.close_path();c.set_source_rgb(*dk(SKIN,.10));c.fill()
        c.new_path();c.move_to(400,130);c.curve_to(520,130,560,60,hx-30,hy+40);c.set_line_cap(1);c.set_line_width(150);c.set_source_rgb(*dk(SKIN,.10));c.stroke()
        c.save();c.translate(hx,hy);c.rotate(.05*S(t*3)+(.05*S(t*22) if mood=="joy" else 0));ball(c,0,0,168,146,SKIN)
        for a,b,r in((95,-88,19),(125,-52,13),(60,-112,12)): el(c,a,b,r,r*.8,dk(SKIN,.16),.7)
        if mood=="bliss":
            for d in(-1,1): c.new_path();c.set_line_width(14);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(-22+d*60,-26,28,PI*.12,PI*.88);c.stroke();el(c,-22+d*108,26,28,17,(1,.5,.55),.6)
            c.new_path();c.move_to(-64,28);c.curve_to(-56,92,12,92,20,28);c.close_path();c.set_source_rgb(.45,.10,.20);c.fill_preserve();c.save();c.clip();el(c,-10,82,34,24,(1,.45,.5));c.restore()
        else: face(c,-22,-14,1.42,t,.9,look,mood)
        c.restore()
        if headdraw: c.save();c.translate(hx,hy-128);headdraw();c.restore()
    # shell
    dome(c);lin(c,-425,120,lt(SHELL,.22),dk(SHELL,.12));c.fill()
    c.save();dome(c);c.clip()
    for r in range(3):
        for i in range(-4,5):
            x=i*176+(88 if r%2 else 0);y=-52-r*142;c.new_path()
            for q in range(6): a=q*PI/3+PI/6;c.line_to(x+82*math.cos(a),y+78*S(a))
            c.close_path();c.set_line_join(1);c.set_line_width(16);c.set_source_rgb(*lt(SHELL,.34));c.fill_preserve();c.stroke();el(c,x-22,y-24,24,14,(1,1,1),.35,-.5)
    c.rectangle(-560,52,1120,56);c.set_source_rgb(*lt(SHELL,.60));c.fill()
    for i in range(12): el(c,-505+i*92,80,20,13,dk(SHELL,.0),.8)
    # island cover: sand, grass
    cy=lerp(300,-128,cov);c.new_path();c.move_to(-560,-480);c.line_to(560,-480);n=14
    q=[(560-i*80,cy+26*S(i*2.3)+13*S(i*1.1)) for i in range(n+1)];c.line_to(*q[0])
    for (x0,y0),(x1,y1) in zip(q,q[1:]): c.curve_to(x0-40,y0,x1+40,y1,x1,y1)
    c.close_path();c.save();c.clip();dome(c);lin(c,-425,120,(1,.94,.72),(.96,.78,.46));c.fill()
    for i in range(44): el(c,-480+(i*197)%960,-380+(i*131)%470,7+i%3*2,4,(.88,.68,.40),.75)
    for x,y in((-395,-60),(330,-40),(-150,-55),(140,-85)): el(c,x,y,20,14,PINK);[line(c,[(x,y+10),(x+q*8,y-8)],3,(.9,.42,.5)) for q in(-1,0,1)]
    c.restore();c.restore()
    if not baby:
        for x,y in((-395,-268),(-330,-318),(128,-408),(300,-346),(418,-232)):
            for q in range(-2,3): line(c,[(x+q*9,y+8),(x+q*15+4*S(t*3+x)+sw*14,y-32+abs(q)*7)],8,((.30,.74,.38),(.42,.82,.40))[q%2])
    palmtree(c,-212 if not baby else -190,-362,1 if not baby else .95,t,sw)
    cross(c,48,-232,56 if not baby else 92,xk)
    if head>0:                                   # front flipper
        c.save();c.translate(330,95);c.rotate(-.25-.75*kick*(.5+.5*S(t*26))-.10*S(t*2.4));c.new_path();c.move_to(-60,-30);c.curve_to(30,-95,190,-80,250,-10);c.curve_to(190,40,40,60,-60,40);c.close_path();shade(c,SKIN,80,-10,150);c.fill()
        for a,b,r in((110,-30,17),(160,-22,12),(66,-20,12)): el(c,a,b,r,r*.7,dk(SKIN,.16),.7)
        c.restore()
def coin(c,x,y,r,a):
    w=abs(math.cos(a))*.85+.15;el(c,x,y,r*w,r,dk(GOLD,.18));el(c,x-1,y-1,r*w*.80,r*.80,(1,.88,.35));el(c,x-r*w*.2,y-r*.25,r*w*.22,r*.3,(1,1,.85),.9)
def chest(c,op):                                 # bottom middle at 0,0
    if op>.02:
        c.save();c.translate(0,-88);c.rotate(-.0);h=70+50*op;c.new_path();c.move_to(-105,0);c.line_to(-105,-h*.55);c.curve_to(-100,-h*1.2,100,-h*1.2,105,-h*.55);c.line_to(105,0);c.close_path();lin(c,-h,0,dk(WOOD,.05),dk(WOOD,.35));c.fill_preserve();c.set_line_width(12);c.set_source_rgb(*GOLD);c.stroke();c.restore()
        for i in range(9): coin(c,-80+i*20,-96-14*S(i*1.7+1)*op-8*op,20,.3+i*.5)
    box(c,-110,-90,220,92,12,WOOD)
    for x in(-96,72): rr(c,x,-90,24,92,4);c.set_source_rgb(*GOLD);c.fill()
    if op<=.02:
        c.new_path();c.move_to(-112,-84);c.line_to(-112,-108);c.curve_to(-105,-168,105,-168,112,-108);c.line_to(112,-84);c.close_path();lin(c,-160,-84,lt(WOOD,.28),WOOD);c.fill_preserve();c.set_line_width(11);c.set_source_rgb(*GOLD);c.stroke()
    rr(c,-114,-96,228,16,8);c.set_source_rgb(*GOLD);c.fill();box(c,-22,-104,44,46,10,(1,.88,.40));el(c,0,-84,7,8,INK)
# ---- sea
def swell(c,y,amp,ph,a,b,cm,foam=1):
    c.new_path();c.move_to(-20,H+20);pts=[]
    for i in range(94):
        x=-20+i*12;u=(x+cm);yy=y-amp*(.5+.5*S(u*.021+2*ph))**1.25*1.7+amp*.5*S(u*.004+ph*.6);pts.append((x,yy));c.line_to(x,yy)
    c.line_to(W+20,H+20);c.close_path();lin(c,y-amp,y+330,a,b);c.fill()
    if foam:
        c.new_path();[c.line_to(px,py+5) for px,py in pts];c.set_line_width(9);c.set_line_join(1);c.set_source_rgba(1,1,1,.75);c.stroke()
def sky(c,cm,t):
    lin(c,0,1260,(.22,.66,.98),(.84,.97,1));c.paint()
    c.save();c.translate(905,215);c.rotate(t*.3)
    for i in range(10): c.rotate(PI/5);line(c,[(0,-108),(0,-135-7*S(t*4+i))],18,YEL)
    c.restore();ball(c,905,215,88,88,YEL)
    for x,y,s,v in[(150,190,1,12),(470,690,.7,15),(1010,560,.8,10),(1290,900,.9,12),(760,980,.6,9)]: cloud(c,(x+v*t-cm*.10)%(W+400)-200,y,s,.95)
    for i in range(3):
        x=(300+i*330+60*t-cm*.12)%1400-150;y=760+i*70+18*S(t*1.5+i);f=16*S(t*7+i);c.new_path();c.move_to(x-34,y-f);c.curve_to(x-20,y-12,x-8,y-8,x,y);c.curve_to(x+8,y-8,x+20,y-12,x+34,y-f);c.set_line_width(7);c.set_line_cap(1);c.set_source_rgb(1,1,1);c.stroke()
def spray(c,x,y,d,n=30,s=1):
    if not 0<=d<1.3:return
    for i in range(n):
        a=-PI*(.12+.76*((i*.618)%1));v=s*(420+(i*157)%520);r=s*(11+(i*7)%15)*(1-d/1.3);px=x+v*1.1*math.cos(a)*d;py=y+v*S(a)*d+950*s*d*d
        el(c,px,py,r,r,((1,1,1),(.72,.93,1),(.45,.82,.98))[i%3],.95)
CO=[(rn.uniform(-1,1),rn.uniform(.55,1),rn.uniform(0,.8),rn.uniform(0,6),rn.uniform(20,31)) for _ in range(46)]
CF=[(rn.uniform(0,W),rn.uniform(-900,-20),rn.uniform(380,620),rn.choice(R6),rn.uniform(0,6),rn.uniform(11,18)) for _ in range(60)]
def star(c,x,y,r,col,a=1):
    if r<1:return
    c.new_path()
    for i in range(8): q=r if i%2==0 else r*.28;c.line_to(x+q*math.cos(i*PI/4),y+q*S(i*PI/4))
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def sandbits(c,x,y,d,n=16):
    if not 0<=d<.7:return
    for i in range(n):
        a=-PI*(.15+.7*((i*.618)%1));v=260+(i*97)%260;r=(8+i%4*3)*(1-d/.7);el(c,x+v*math.cos(a)*d,y+v*S(a)*d+900*d*d,r,r*.85,((.93,.74,.42),(1,.92,.66))[i%2])
# ---- the film
def frame(c,t):
    cx,z=cam(t);qk=quake(t);cm=cx*z
    shy=9*qk*S(t*47) if t<13.2 else 0
    sky(c,cm,t)
    # far sea
    lin(c,1230,1440,(.16,.60,.90),(.30,.78,.92));c.rectangle(0,1235,W,300);c.fill()
    for i in range(18): x=(i*173-cm*.35+18*t)%1300-110;y=1256+(i*47)%120;line(c,[(x,y),(x+46+i%4*14,y)],5,(.78,.95,1))
    if T_OPEN<t<21.4:                            # rays behind the treasure
        k=sm(P(t,T_OPEN,T_OPEN+.35))*(1-sm(P(t,20.9,21.4)));c.save();c.rectangle(0,0,W,1236);c.clip();c.translate(540+(655-cx)*z,WL-420*z);c.rotate(t*.3)
        for i in range(12): c.rotate(PI/6);c.new_path();c.move_to(0,0);c.line_to(-150,-1300);c.line_to(150,-1300);c.close_path();c.set_source_rgba(1,.93,.45,.42*k);c.fill()
        c.restore()
    def world(): c.translate(540-cx*z,WL+shy);c.scale(z,z)
    jumpers=[]
    def acting(who):                             # pose of each friend on the island
        m,look,arms,sq,h,rot,tool,extra="smile",(0,0),.25,0,0,0,None,{}
        ph={"plip":0,"berry":.3,"frog":.55,"duck":.8}[who]
        sq+=squash(t,HOP[who][1],.22)
        if who=="plip": tool=[0,-10,0];look=(1,.5)
        if 5.9<t<7.0: m="open";h=30*abs(S(PI*(t/.5+ph)))
        if who=="plip":
            for d in DIG:
                if d-.24<t<d+.26:
                    u=P(t,d-.24,d-.09);v=P(t,d-.09,d);w=P(t,d+.05,d+.26);tool=[0,lerp(lerp(-10,-85,sm(u)),62,v*v)-72*sm(w),lerp(.10*u,0,v)];arms=lerp(.2,1.3,u*(1-v))
                    sq+=.10*v*(1-w)
        if 8.25<t<9.85: m="o";look=(-1 if t<8.75 else 1 if t<9.3 else 0,0 if t<9.3 else 1);h=0;sq+=squash(t,8.2,.12)
        elif 9.85<t<10.6: m="open"
        elif 10.6<t<12.3: m="o";h=70*abs(S(PI*((t-10.6)/.4+ph)));rot=.13*S(t*13+ph*5)
        elif T_RISE<=t<13.1: m="o";h=jump(t,12.35+ph*.12,.6,120);arms=1.6
        elif 13.1<=t<15.1: m="joy" if t>13.9 else "o";look=(1,-.7);h=26*abs(S(PI*(t/.5+ph))) if t>13.9 else 0;arms=1.7+.3*S(t*12)
        elif 15.1<=t<17.6:                       # scratching together
            m="open";s=S(t*21+ph*4)
            if who=="plip": tool=[16+26*s,38,.30*s]
            else: rot=.10*s;h=9*abs(s)
        elif 17.6<=t<T_OPEN: look=(1,-.4);m="o" if t>17.7 else "smile"
        elif T_OPEN<=t<21.4: m="joy";h=52*abs(S(PI*(t/.5+ph)));arms=1.9+.3*S(t*13)
        elif t>=21.4: look=(-.6,1);m="o" if t<22.2 else "joy";h=0 if t<22.6 else 24*abs(S(PI*(t/.5+ph)))
        return m,look,arms,sq,h,rot,tool
    # ship
    c.save();world()
    def shipcrew(where):
        if where=="nest":
            if t<HOP["duck"][0]: ho=2.95<t<4.7;crew(c,"duck",-10,-600,t,K,squash(t,1,.15),0,"smile",tool=(0,0,.10*S(t*2) if not ho else .05),flip=-1,shd=0,qk=max(S(PI*P(t,a,a+.28)) for a in(3.0,3.4)),flap=.6*abs(S(t*11)) if ho else 0)
        else:
            helm(c,-125,-190,t)
            for w,p in DECK.items():
                if w!="duck" and t<HOP[w][0]:
                    up=130*S(PI*P(t,.35,1.15)) if t<1.15 else 0;b=(22*abs(S(PI*t/.5+p[0])) if t>1.6 else 0)
                    crew(c,w,p[0],p[1]-up-b,t,K,squash(t,1.12,.2),0,"open" if t<1.2 or t>3.1 else "smile",(1,-.2),1.5 if t<1.2 or t>3 else .5,shd=0,air=.6 if up>20 else 0)
    if cx-shipx(t)<1500: ship(c,t,shipcrew)
    c.restore()
    # island = turtle
    rz=rise(t);cov=sm(P(t,T_RISE+.05,T_RISE+1.0));hd=back(P(t,T_RISE+.45,T_RISE+1.15)) if t>T_RISE+.45 else 0
    hd*=1-sm(P(t,T_DIP,T_DIP+.35))*(1-back(P(t,18.15,18.65)))
    mood="open"
    if t>13.9: mood="smile"
    if 15.2<t<17.7: mood="bliss"
    elif T_OPEN<t<21.4: mood="joy"
    elif t>21.4: mood="joy" if t>22.4 else "o"
    opn=back(P(t,T_OPEN,T_OPEN+.35))
    sw=(.9*qk*S(t*21) if qk else 0)+.05*S(t*1.7)
    if t>2.6:
        c.save();world();c.translate(0,-rz+5*S(t*1.9)*cov);c.rotate(.018*qk*S(t*31))
        xk=1+(.16*abs(S(PI*(t-5.4)/.5)) if 5.4<t<7.0 else 0)+(.05*S(t*20) if 15.2<t<17.5 else 0)
        hdr=(lambda:(c.scale(1.12,1.12),chest(c,opn))) if t>18.15 else None
        turtle(c,t,cov,hd,mood,(-.8,-.3) if t<21.4 else (-1,1),1.0 if 15.2<t<17.5 else 0,xk,sw,headdraw=hdr)
        for w in("berry","duck","frog","plip"):
            if t<HOP[w][1] or(w=="plip" and t>22.1):continue
            m,look,arms,sq,h,rot,tool=acting(w);x,y=SPOT[w]
            if 15.1<t<17.6: x=lerp(x,{"plip":-78,"berry":-262,"frog":188,"duck":338}[w],sm(P(t,15.1,15.4)))
            face_r=-1 if w=="duck" and 12.8<t<15.1 or w=="duck" and 17.6<t<21.4 else 1
            if h>2: SHDk=0
            else: SHDk=1
            crew(c,w,x,y-h,t,K,sq,rot,m,look,arms,tool,face_r,.5 if h>25 else 0,SHDk,qk=1 if m in("open","joy") and (t*3)%1<.4 else 0,flap=.5*abs(S(t*12)) if h>5 else 0)
        for d in DIG: sandbits(c,48,-215,t-d)
        if 15.2<t<17.6:
            for i in range(4): sandbits(c,48,-215,(t-15.2-i*.17)%.68,6)
            for i,d in enumerate((-1,0,1)):
                q=(t*3+i*.33)%1;line(c,[(48+d*110,-318-20*q),(48+d*132,-350-26*q)],9,(1,1,1))
        if 12.3<t<13.9:                          # sand slides off the shell
            for i in range(60):
                d=(t-12.4)-(i*.013);x=-480+(i*211)%960
                if 0<d<.9: el(c,x,-150+(i*37)%80+60*d+800*d*d,(9+i%5*3)*(1-d*.5),9+i%4*2,((.96,.80,.50),(1,.92,.68))[i%2])
        c.restore()
    # friends jumping from the ship to the island
    c.save();world()
    for w,(a,b) in HOP.items():
        if a<=t<b:
            u=P(t,a,b);p=(DECK[w][0],DECK[w][1]+(40 if w=="duck" else 0));x0,y0=on_ship(a,p);x1,y1=SPOT[w]
            crew(c,w,lerp(x0,x1,u),lerp(y0,y1,u)-4*(230 if w!="duck" else 90)*u*(1-u),t,K,-.06,(.35*S(2*PI*u) if w!="duck" else 0),"open",(1,.3),1.9,flip=-1 if w=="duck" else 1,air=1,shd=0,flap=1.2*abs(S(t*22)) if w=="duck" else 0)
    c.restore()
    # near sea
    rock=26 if t<1.0 else 0
    swell(c,WL+10,18+rock+8*qk,t*1.7,(.30,.80,.95),(.16,.62,.90),cm)
    if t<2.2: x=540+(shipx(t)-cx)*z;spray(c,x+230,WL-10,t-T_LAND,44,1.35);spray(c,x-250,WL-10,t-T_LAND-.03,34,1.1)
    if 1.6<t<4.6:                                # bow wave
        x=540+(shipx(t)+330-cx)*z;sp=1-P(t,4.0,4.6)
        for i in range(12): q=(t*2.2+i*.083)%1;el(c,x-150*q+30,WL+4-70*q*(1-q)*2.4*sp-6,15*(1-q)*sp,13*(1-q)*sp,(1,1,1),.95)
    hx=540+(655-cx)*z
    for a in(T_RISE+.55,T_DIP+.15,18.2): spray(c,hx,WL-10,t-a,34,.95)
    if T_RISE<t<14.2: spray(c,540+(-460-cx)*z,WL,t-T_RISE-.1,26,.8);spray(c,540+(330-cx)*z,WL,t-T_RISE-.2,26,.8)
    if 15.3<t<17.6:
        for i in range(3): spray(c,540+(480-cx)*z,WL-6,(t-15.3-i*.2)%.6,8,.6)
    swell(c,WL+110,20,t*1.4+2,(.20,.70,.93),(.11,.52,.86),cm*1.2)
    for i in range(2):                           # jumping fish
        a=(1.7,6.1)[i];u=(t-a)/.9
        if 0<u<1:
            x=(700,330)[i]+(230*u if i==0 else -210*u);y=WL+130-4*170*u*(1-u);dr=(1,-1)[i];c.save();c.translate(x,y);c.scale(dr,1);c.rotate(-.9+1.8*u);el(c,0,0,46,27,(ORG,PINK)[i]);c.new_path();c.move_to(-36,0);c.line_to(-74,-26);c.line_to(-74,26);c.close_path();c.set_source_rgb(*dk((ORG,PINK)[i],.08));c.fill();el(c,20,-6,7,9,INK);el(c,18,-9,3,3,(1,1,1));c.restore()
        spray(c,(700,330)[i],WL+120,t-a,10,.4);spray(c,(930,120)[i],WL+120,t-a-.88,10,.4)
    # baby turtle
    bx,by=365,1650
    if t>T_BABY:
        q=back(P(t,T_BABY,T_BABY+.5));hb=back(P(t,T_BABY+.35,T_BABY+.8));gig=sm(P(t,23.0,23.15))
        c.save();c.rectangle(0,0,W,by+16);c.clip();c.translate(bx,by+260*(1-q));c.scale(.40,.40);c.rotate(.03*gig*S(t*33));c.translate(0,-90)
        turtle(c,t+.7,1,hb,"joy" if gig else "open",(-.6,-1),gig,1+.12*abs(S(t*6)),.5*gig*S(t*21),1);c.restore()
    if t>22.1:                                   # Plip hops over to the little one
        a,b=22.15,22.75;u=P(t,a,b);x0=540+(SPOT["plip"][0]-cx)*z;y0=WL+(SPOT["plip"][1]-120)*z;x1,y1=bx-58,by-122
        s=S(t*21);tl=[0,-10,0] if t<b+.15 else [10+20*s,26,.26*s]
        crew(c,"plip",lerp(x0,x1,u),lerp(y0,y1,u)-4*170*u*(1-u),t,K*z,squash(t,b,.2),.3*S(2*PI*u),"joy" if t>b else "open",(.8,.6),1.6*(1-u)+.2,tl,shd=0)
    swell(c,by+8,16,t*1.9+4,(.15,.60,.90),(.08,.42,.80),cm*1.5)
    spray(c,bx,by,t-T_BABY-.05,30,.75);spray(c,bx+250,by,t-T_BABY-.4,18,.55)
    # treasure
    if T_OPEN<t<22:
        ox,oy=hx,WL-(rz+105+128+100)*z
        for vx,vy,dl,p,r in CO:
            d=t-T_OPEN-.05-dl
            if 0<d<1.7: x=ox-120*d+vx*330*d;y=oy-1050*vy*d+1150*d*d;coin(c,x,y,r*min(1,d*6),t*8+p)
        for i in range(9): star(c,ox+260*math.cos(i*.7+.3),oy-30+230*S(i*.7+.3),30*abs(S(t*4+i)),(1,1,.82))
        for x0,y0,v,cc,p,s in CF:
            yy=y0+v*(t-T_OPEN)*1.5
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    # words
    G5=[(.35,.68,.12),(.20,.62,.30)]
    word(c,"Where is the",t,-.25,2.75,R6,140,240);word(c,"TREASURE?",t,.1,2.75,[(.93,.62,.05),ORG],180,415)
    word(c,"LAND HO!",t,3.0,4.75,[RED,ORG],205,385)
    word(c,"X marks",t,5.3,7.2,[RED]+[SKYB]*6,190,330);word(c,"the spot!",t,5.65,7.2,[SKYB],180,520)
    word(c,"Hee hee!",t,8.15,9.8,G5,205,440)
    word(c,"HA HA HA!",t,10.6,12.25,[PINK,PUR,ORG],205,440)
    word(c,"It's a",t,13.0,15.0,[SKYB],170,330);word(c,"TURTLE!",t,13.25,15.0,G5,225,540)
    word(c,"Scratch,",t,15.15,17.5,[ORG],180,330);word(c,"scratch!",t,15.65,17.5,[PUR],180,520)
    word(c,"TREASURE!",t,19.05,21.2,[(.93,.62,.05),ORG,RED],205,440)
    word(c,"Me too!",t,21.85,24.9,G5+[PINK],225,460)
if __name__=="__main__": run.main(frame,sys.argv)
