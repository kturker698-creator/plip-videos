# Episode 11: hide and seek on the farm, guess the animal by its tail. Reusable: pig(), cow(), rooster(), elephant(), bale(), fence(), barn(), tractor(), ghost() (Plip under a sheet), wheat field.
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,wheel,at,key
SKY=(.16,.60,1);PINK=(1,.62,.70);INK=(.16,.12,.25);GREY=(.60,.67,.80);BRN=(.62,.40,.26);HAY=(.97,.78,.34);BARN=(.86,.27,.25);CRM=(1,.97,.90)
R6=[RED,ORG,(.95,.72,.05),GRN,BLU,PUR];SHD=D.shadow;NONE=lambda *a:None
_el=D.el
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col):
    c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
def eyes(c,d,y,s,t,ph,joy=False):
    b=blink(t,ph)
    for q in(-1,1):
        if joy: c.set_line_width(9*s);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(q*d,y+7*s,16*s,PI*1.1,PI*1.9);c.stroke()
        else:
            el(c,q*d,y,16*s,21*s*b,INK)
            if b==1: el(c,q*d-5*s,y-8*s,6*s,7*s,(1,1,1));el(c,q*d+5*s,y+7*s,3*s,3*s,(1,1,1),.8)
def mouth_(c,y,s,op):
    if op: c.move_to(-24*s,y);c.curve_to(-20*s,y+36*s,20*s,y+36*s,24*s,y);c.close_path();c.set_source_rgb(.45,.10,.20);c.fill()
    else: c.set_line_width(7*s);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path();c.arc(0,y-10*s,18*s,PI*.2,PI*.8);c.stroke()
def curly(c,x,y,k,t,st=0):                             # pig tail, points left; st 1 = pulled straight
    pts=[]
    for i in range(41): u=i/40;r=26*(1-.35*u)*(1-st);pts.append((-u*(105+95*st)+r*S(u*4*PI),r*(math.cos(u*4*PI)-1)-8*S(t*9+u*4)*u))
    c.save();c.translate(x,y);c.scale(k,k);line(c,pts,27,dk(PINK,.22));line(c,pts,18,PINK);c.restore()
def pig(c,x,y,k,t,op=0,sq=0,joy=False,wave=0,rot=0):
    def f():
        c.scale(1+sq,1-sq)
        for d in(-1,1): rr(c,d*50-24,-40,48,42,14);c.set_source_rgb(*dk(PINK,.16));c.fill();rr(c,d*50-24,-12,48,14,6);c.set_source_rgb(*dk(PINK,.45));c.fill()
        for d in(-1,1): c.save();c.translate(d*88,-110);c.rotate(-d*(.5+wave*(1+.4*S(t*12))));rr(c,-17,-6,34,62,16);c.set_source_rgb(*dk(PINK,.12));c.fill();c.restore()
        ball(c,0,-92,108,82,PINK);el(c,0,-74,64,52,lt(PINK,.45),.8);ball(c,0,-206,112,96,PINK)
        for d in(-1,1):
            c.save();c.translate(d*72,-278);c.rotate(d*(.35+.06*S(t*7)));c.move_to(-34,18);c.curve_to(-30,-30,-6,-54,8*d,-56);c.curve_to(26,-40,36,-10,34,18);c.close_path();c.set_source_rgb(*dk(PINK,.12));c.fill();el(c,0,-6,15,20,lt((1,.45,.55),.1),.6);c.restore()
        eyes(c,54,-222,1,t,.4,joy);[el(c,d*84,-184,18,11,(1,.38,.48),.45) for d in(-1,1)]
        ball(c,0,-188,42,30,lt((1,.50,.60),.12));[el(c,d*15,-188,7,11,(.70,.25,.36)) for d in(-1,1)];mouth_(c,-150,.9,op)
    at(c,x,y,k,f,rot)
def cow(c,x,y,k,t,op=0,sq=0,joy=False,rot=0,legs=1):
    def f():
        c.scale(1+sq,1-sq)
        for d in(-1,1): rr(c,d*58-26,-84,52,86,14);c.set_source_rgb(.93,.92,.95);c.fill();rr(c,d*58-27,-24,54,26,9);c.set_source_rgb(*dk(BRN,.4));c.fill()
        ball(c,0,-128,116,88,(.98,.97,.97));c.save();c.new_path();c.save();c.translate(0,-128);c.scale(116,88);c.arc(0,0,1,0,2*PI);c.restore();c.clip();el(c,-92,-150,56,48,BRN,1,.4);el(c,88,-92,50,40,BRN,1,-.3);c.restore()
        for d in(-1,1):
            c.save();c.translate(d*102,-268);c.rotate(d*(.25+.08*S(t*6)));el(c,d*22,0,46,25,BRN if d<0 else (.95,.94,.95));el(c,d*24,3,27,13,PINK,.8);c.restore()
            c.move_to(d*36,-318);c.curve_to(d*46,-344,d*62,-352,d*66,-376);c.curve_to(d*88,-346,d*82,-318,d*70,-302);c.close_path();c.set_source_rgb(.98,.88,.66);c.fill()
        ball(c,0,-248,104,88,(.99,.98,.98));c.save();c.new_path();c.save();c.translate(0,-248);c.scale(104,88);c.arc(0,0,1,0,2*PI);c.restore();c.clip();el(c,-66,-282,58,56,BRN);c.restore()
        c.save();c.new_path();c.arc(-48,-262,28,0,2*PI);c.set_source_rgb(1,1,1);c.fill();c.restore()
        eyes(c,48,-260,1,t,1.3,joy);ball(c,0,-196,82,46,(1,.72,.76));[el(c,d*30,-206,8,11,(.70,.30,.40)) for d in(-1,1)];mouth_(c,-184,.8,op)
        line(c,[(-60,-152),(-26,-136),(26,-136),(60,-152)],15,RED);ball(c,0,-122,23,24,YEL);el(c,0,-108,7,7,dk(YEL,.5))
        for q in range(5): el(c,70+15*math.cos(q*1.257),-326+15*S(q*1.257),11,11,(1,.50,.68))
        el(c,70,-326,9,9,YEL)
    at(c,x,y,k,f,rot)
def cowtail(c,x,y,t,a):
    pts=[(x-190*u*math.cos(a*u*.5),y+150*S(a)*u-40*S(u*PI)) for u in [i/14 for i in range(15)]]
    line(c,pts,24,dk((.93,.92,.95),.16));line(c,pts,17,(.96,.95,.97));ex,ey=pts[-1]
    for q in range(5): el(c,ex-22-5*abs(q-2)*-1,ey+(q-2)*11,31,13,BRN if q%2 else dk(BRN,.15),1,(q-2)*-.22+a*.3)
FC=[RED,ORG,(.16,.66,.62),BLU,PUR]
def rooster(c,x,y,k,t,op=0,sq=0,joy=False,fan=0,rot=0,flap=0):
    def f():
        c.scale(1+sq,1-sq)
        for i in range(5):
            a=(i-2)*.30+.05*S(t*(5+6*fan)+i);c.save();c.translate((i-2)*14,-120);c.rotate(a);c.move_to(-16,0);c.curve_to(-52,-130,-46,-250,6,-306);c.curve_to(56,-240,40,-110,16,0);c.close_path();lin(c,-306,0,lt(FC[i],.18),dk(FC[i],.15));c.fill();line(c,[(0,-20),(2,-250)],5,lt(FC[i],.45));c.restore()
        for d in(-1,1): line(c,[(d*30,-40),(d*30,-4)],12,ORG);line(c,[(d*30-20,0),(d*30,-6),(d*30+20,0)],11,ORG)
        ball(c,0,-104,92,80,(1,.90,.70));el(c,0,-90,54,48,(1,.97,.88),.9)
        for d in(-1,1): c.save();c.translate(d*78,-128);c.rotate(-d*(.15+1.5*flap*(.7+.3*S(t*24))));el(c,d*6,32,28,50,(.90,.48,.20));c.restore()
        for q,h in((-30,-306),(0,-322),(30,-306)): ball(c,q,h,25,31,RED)
        ball(c,0,-222,80,82,(1,.92,.74));eyes(c,38,-238,.95,t,2.1,joy);[el(c,d*58,-206,14,9,(1,.5,.45),.5) for d in(-1,1)]
        ball(c,-13,-168,13,22,RED);ball(c,13,-168,13,22,RED)
        if op: c.move_to(-24,-206);c.line_to(24,-206);c.line_to(0,-164);c.close_path();c.set_source_rgb(*dk(ORG,.35));c.fill();c.move_to(-27,-208);c.line_to(0,-240);c.line_to(27,-208);c.close_path();c.set_source_rgb(*ORG);c.fill()
        else: c.move_to(-25,-214);c.line_to(25,-214);c.line_to(0,-182);c.close_path();c.set_line_join(1);c.set_source_rgb(*ORG);c.set_line_width(6);c.stroke_preserve();c.fill()
    at(c,x,y,k,f,rot)
def tinytail(c,x,y,k,t,w=1):
    pts=[(26*S(t*7*w+u*2.2)*u,95*u) for u in [i/12 for i in range(13)]];c.save();c.translate(x,y);c.scale(k,k)
    line(c,pts,20,dk(GREY,.25));line(c,pts,13,GREY);ex,ey=pts[-1]
    for q in(-1,0,1): el(c,ex+q*8,ey+15,8,19,dk(GREY,.5),1,-q*.3)
    c.restore()
def elebum(c,x,y,k,t,sx=1):
    def f():
        c.scale(sx,1)
        for d in(-1,1): rr(c,d*92-52,-150,104,152,34);c.set_source_rgb(*dk(GREY,.13));c.fill()
        for d in(-1,1): el(c,d*168,-330,60,96,dk(GREY,.12),1,d*-.15)
        ball(c,0,-262,196,186,GREY);line(c,[(0,-190),(0,-96)],7,dk(GREY,.22));tinytail(c,0,-330,1.05,t,1.6)
    at(c,x,y,k,f)
def bez(p,u): a,b,q,d=p;v=1-u;return tuple(v**3*a[i]+3*v*v*u*b[i]+3*v*u*u*q[i]+u**3*d[i] for i in(0,1))
def trunkp(up): return [(0,-300),(lerp(-4,-20,up),lerp(-190,-150,up)),(lerp(-30,-250,up),lerp(-120,-110,up)),(lerp(-88,-262,up),lerp(-140,-318,up))]
def elephant(c,x,y,k,t,up=0,joy=False,sx=1,sq=0,trunk=True,body=True):
    def f():
        c.scale(sx*(1+sq),1-sq)
        if body:
            for d in(-1,1):
                rr(c,d*92-52,-150,104,152,34);c.set_source_rgb(*dk(GREY,.13));c.fill()
                for q in(-1,0,1): el(c,d*92+q*28,-8,12,9,(.95,.93,.92))
            ball(c,0,-190,186,136,GREY);el(c,0,-150,110,84,lt(GREY,.35),.6)
            for d in(-1,1):
                c.save();c.translate(d*120,-372);c.rotate(d*(.10+.12*S(t*6)));ball(c,d*88,6,112,132,dk(GREY,.06));el(c,d*92,16,74,94,PINK,.75);c.restore()
            ball(c,0,-366,160,146,GREY)
            for q in(-1,0,1): line(c,[(q*12,-505),(q*24+4*S(t*5),-540)],8,dk(GREY,.4))
            eyes(c,74,-376,1.35,t,.9,joy);[el(c,d*112,-322,26,16,(1,.5,.6),.5) for d in(-1,1)]
            c.save();c.translate(52,-268);c.scale(1.2,1.2);mouth_(c,0,.9,1 if joy else 0);c.restore()
        if trunk:
            p=trunkp(up);n=46
            for col,e in((dk(GREY,.22),5),(lt(GREY,.06),0)):
                for i in range(n+1): u=i/n;X,Y=bez(p,u);r=lerp(46,29,u)+e;el(c,X,Y,r,r,col)
            for i in range(3,9): X,Y=bez(p,i/10);X2,Y2=bez(p,i/10+.02);a=math.atan2(Y2-Y,X2-X);r=lerp(46,29,i/10)*.62;line(c,[(X-r*S(a),Y+r*math.cos(a)),(X+r*S(a),Y-r*math.cos(a))],5,dk(GREY,.16))
    at(c,x,y,k,f)
def bale(c,x,y,r,a=0):
    ball(c,x,y,r,r,HAY)
    c.save();c.arc(x,y,r-3,0,2*PI);c.clip();c.new_path()
    for i in range(260): u=i/260;q=r*u;b=a+u*7*2*PI;c.line_to(x+q*math.cos(b),y+q*S(b))
    c.set_line_width(9);c.set_source_rgba(.80,.55,.16,.55);c.stroke();R=random.Random(3)
    for i in range(70): b=R.uniform(0,6.28);q=r*R.uniform(.1,.97);X,Y=x+q*math.cos(b),y+q*S(b);line(c,[(X,Y),(X+22*S(b),Y-22*math.cos(b))],5,mix(HAY,(1,.95,.65),R.random()))
    c.restore()
def ghost(c,x,y,k,t,sq=0):
    def f():
        c.scale(1+sq,1-sq);[el(c,d*48,-8,36,20,dk(SKY,.18)) for d in(-1,1)]
        c.move_to(0,-352);c.curve_to(60,-340,150,-230,158,-60)
        for i in range(5): x0=158-63*i;c.curve_to(x0-10,-20-14*S(t*8+i),x0-50,-20+14*S(t*8+i),x0-63,-48)
        c.curve_to(-150,-230,-60,-340,0,-352);c.close_path();lin(c,-350,-20,(1,1,1),(.84,.90,1));c.fill_preserve();c.save();c.clip();dots(c,-170,-360,340,360);c.restore();c.new_path()
        for d in(-1,1): el(c,d*42,-170,17,22,INK)
        el(c,0,-118,13,17,INK)
    at(c,x,y,k,f)
def dots(c,x,y,w,h):
    for j in range(int(h//80)+2):
        for i in range(int(w//84)+2): el(c,x+i*84+(j%2)*42,y+j*80,15,15,(.45,.75,1),.75)
def tractor(c,x,y,k):
    def f():
        box(c,-40,-150,190,86,20,GRN);box(c,-150,-250,120,186,18,GRN);rr(c,-136,-234,92,82,12);c.set_source_rgb(.80,.94,1);c.fill();rr(c,-166,-268,152,24,12);c.set_source_rgb(*dk(GRN,.25));c.fill()
        line(c,[(96,-150),(96,-212)],14,(.35,.36,.42));el(c,146,-122,11,13,(1,.95,.6));wheel(c,-96,-62,64,.3);wheel(c,106,-42,44,.7)
    at(c,x,y,k,f)
CAM=[(5.15,(0,)),(6.0,(1080,)),(10.7,(1080,)),(11.5,(2160,)),(16.0,(2160,)),(16.85,(3240,))]
FEND=dict()
def sky(c,t,cx):
    g=C.LinearGradient(0,0,0,1250);g.add_color_stop_rgb(0,.30,.72,1);g.add_color_stop_rgb(.55,.70,.92,1);g.add_color_stop_rgb(1,1,.98,.88);c.set_source(g);c.paint()
    c.save();c.translate(905-cx*.02,250);c.rotate(t*.3)
    for i in range(12): c.rotate(PI/6);line(c,[(0,-104),(0,-130-7*S(t*4+i))],16,YEL)
    c.restore();ball(c,905-cx*.02,250,88,88,YEL)
    for x,y,s,v in[(170,190,.9,8),(560,130,.7,11),(330,740,.7,7),(820,690,.8,9)]: cloud(c,(x+v*t-cx*.05+400)%(W+400)-200,y,s,.95)
    for y0,am,fr,par,a,b in((1090,46,.0052,.15,(.70,.86,.55),(.55,.76,.46)),(1175,34,.0071,.3,(.98,.86,.46),(.92,.72,.30))):
        c.move_to(-20,H)
        for i in range(41): X=-20+28*i;c.line_to(X,y0+am*S((X+cx*par)*fr+par*9))
        c.line_to(W+20,H);c.close_path();lin(c,y0-40,y0+300,a,b);c.fill()
    c.set_line_width(5);c.set_source_rgba(.80,.58,.18,.55)       # wheat ears on the yellow hill
    for i in range(int(cx*.3//36)-1,int((cx*.3+W)//36)+2):
        for j in range(3): X=i*36+18*(j%2)-cx*.3;Y=1200+44*j+34*S((X+cx*.3)*.0071+2.7);c.move_to(X,Y+22);c.line_to(X+4*S(t*2+i),Y-10)
    c.stroke()
def stand(c,t,n,wx,y,k,**a): D.shadow=SHD;n(c,wx,y,k,t,**a)
def pal(c,n,x,y,k,t,h=0,sq=0,q=0,flap=0):
    D.shadow=NONE
    at(c,x,y,k,{"berry":lambda:berry(c,0,0,h,t,sq,"open"),"frog":lambda:frog(c,0,0,h,t,sq,"open",0,.999),"duck":lambda:duck(c,0,0,h,t,sq,q,0,flap)}[n]);D.shadow=SHD
def straw(c,x,y,d,n,seed,up=900,sp=600,life=1.6):
    if not 0<=d<life:return
    R=random.Random(seed)
    for i in range(n):
        X=x+R.uniform(-sp,sp)*d;Y=y-R.uniform(.3,1)*up*d+700*d*d;a=R.uniform(0,6)+d*R.uniform(-7,7);L=R.uniform(14,30)*(1-P(d,life*.6,life));line(c,[(X,Y),(X+L*math.cos(a),Y+L*S(a))],7,mix(HAY,(1,.93,.6),R.random()))
def sheet(c,x,y,w,h,t,rot=0,wv=12):
    c.save();c.translate(x,y);c.rotate(rot);c.move_to(-w/2,-h/2);c.line_to(w/2,-h/2);c.curve_to(w/2+wv*S(t*3),-h/6,w/2-wv*S(t*3),h/6,w/2,h/2)
    for i in range(4): x0=w/2-w/4*i;c.curve_to(x0-w/12,h/2+wv*S(t*4+i),x0-w/6,h/2-wv*S(t*4+i),x0-w/4,h/2)
    c.curve_to(-w/2-wv*S(t*3),h/6,-w/2+wv*S(t*3),-h/6,-w/2,-h/2);c.close_path();lin(c,-h/2,h/2,(1,1,1),(.86,.92,1));c.fill_preserve();c.save();c.clip();dots(c,-w/2,-h/2+30,w,h);c.restore();c.new_path();c.restore()
def pop(t,t0,lo,hi,over,d=.55):                        # jump up from lo to hi with an arc
    u=P(t,t0,t0+d);return lerp(lo,hi,u)-4*over*u*(1-u)
R1,R2,R3,R4=3.6,9.0,14.4,19.8;TURN=21.05;PARTY=23.85
def beat(t,a=60): return a*abs(S(PI*t/.45))
def frame(c,t):
    D.blink=lambda q,ph:blink(q+.5,ph);c.new_path();cx=key(t,CAM)[0];sky(c,t,cx)
    lin(c,1290,1920,(.62,.86,.42),(.32,.66,.32));c.rectangle(0,1290,W,H);c.fill()
    for i in range(int(cx//170)-1,int((cx+W)//170)+2): el(c,i*170-cx,1294,110,18,(.62,.86,.42))
    c.save();c.translate(-cx,0)
    tractor(c,985,1325,.9)
    for i in range(int(cx//210)-1,int((cx+W)//210)+2):
        flower(c,i*210+40,1785+80*(i%2),1,t+20,i)
        for g in range(3): line(c,[(i*210+130+14*g,1850-60*(i%3)),(i*210+124+20*g+4*S(t*2+i),1815-60*(i%3)-8*(g==1))],8,(.28,.60,.30))
    # ---------- path
    c.rectangle(-200,1530,4800,110);c.set_source_rgb(.93,.80,.55);c.fill()
    for i in range(int(cx//95)-1,int((cx+W)//95)+2): el(c,i*95,1530+4*(i%2),62,13,(.93,.80,.55));el(c,i*95+40,1640,62,13,(.93,.80,.55));el(c,i*95+30,1575+22*(i%3-1),12,6,(.82,.67,.42))
    # ---------- A: pig behind the bale
    if cx<1080:
        up=pop(t,R1,1590,1158,130);sq=squash(t,R1+.55,.22);h=0
        if t>4.3: h=beat(t-R1,28)
        el(c,640,1602,215,26,(.1,.15,.3),.18)
        if t>R1-.4: pig(c,650,up-h,1.2,t,1 if R1<t<R1+1.2 else 0,sq,t>R1+.9,wave=1.6 if t>R1 else 0)
        st=S(PI*P(t,2.0,2.45));w=1 if t<R1 else 1-P(t,R1,R1+.12)
        if w>0: curly(c,452+(1-w)*120,1350,1.5,t*1.5,st*.9)
        bale(c,650,1370,232,.05*S(t*2)*(t<R1))
        straw(c,640,1180,t-R1,30,2)
    # ---------- B: cow behind the sheet
    if 0<cx<2160:
        X=1080
        for q in(395,1010): box(c,X+q-11,900,22,680,8,BRN);el(c,X+q,900,18,18,dk(BRN,.1))
        c.set_line_width(7);c.set_source_rgb(.45,.40,.42);c.move_to(X+395,925);c.curve_to(X+560,950,X+850,950,X+1010,925);c.stroke()
        op=1 if 7.5<t<8.1 or R2<t<R2+1 else 0
        el(c,X+700,1592,190,24,(.1,.15,.3),.18)
        if t>R2+.15: cowtail(c,X+560,1390,t,.5*S(t*7))
        cow(c,X+700,1590-(beat(t-R2,24) if t>R2+.5 else 0)-3*abs(S(t*5)),1.50,t,op,squash(t,R2+.05,.12),t>R2+.8)
        if t<R2+.15: cowtail(c,X+470,1335,t,.75*S(t*6.98))
        if t<R2:
            sh=8*S(t*40) if 7.5<t<8.0 else 0;sheet(c,X+702+sh,1182,560,490,t)
            for q in(450,700,950): rr(c,X+q-9,918,18,46,7);c.set_source_rgb(*ORG);c.fill()
        for q,y,i in((60,1480,1),(1040,1480,4)): flower(c,X+q,y,1,t+20,i)
    # ---------- C: rooster behind the fence
    if 1080<cx<3240:
        X=2160;up=pop(t,R3,1765,1300,150,.4);sq=squash(t,R3+.4,.2);crow=R3+.05<t<R3+1.25
        fw=.07*S(t*9) if 13.2<t<R3 else 0
        if crow:
            for i in range(4):
                u=((t-R3)*2.2+i/4)%1;c.set_line_width(13*(1-u)+2);c.set_source_rgba(1,1,1,.9*(1-u));c.new_path();c.arc(X+640,985,150+330*u,PI*.80,PI*1.20);c.stroke()
        c.save();c.rectangle(X-200,0,2000,1560);c.clip();rooster(c,X+650,up-(4*S(t*60) if crow else 0),1.45,t,1 if crow else 0,sq-(.06 if crow else 0),not crow and t>R3,fan=1 if t>13.1 else 0,rot=fw,flap=1 if t>R3 else 0);c.restore();c.new_path()
        for i in range(9): ball(c,X+345+98*i,1395-30*S(i*1.9)**2,92,100,mix((.30,.66,.34),(.42,.76,.38),(i%3)/2))
        c.rectangle(X+300,1400,840,185);c.set_source_rgb(.27,.58,.32);c.fill()
        for i in range(-1,13):
            x=X+300+i*76
            if x>X+1130: break
            if i<0: continue
            c.move_to(x,1590);c.line_to(x,1312);c.line_to(x+27,1278);c.line_to(x+54,1312);c.line_to(x+54,1590);c.close_path();lin(c,1280,1590,(1,1,1),(.86,.88,.95));c.fill()
        for y in(1370,1490): rr(c,X+286,y,860,34,10);c.set_source_rgb(.93,.94,.99);c.fill();rr(c,X+286,y+27,860,8,4);c.set_source_rgb(.78,.81,.90);c.fill()
        for q,i,s in((350,3,1.0),(425,5,1.2),(880,2,1.15),(965,6,1.0),(1040,8,1.2)):
            c.save();c.translate(X+q,1285);c.scale(1.5*s,1.5*s);flower(c,0,0,1,t+20,i);c.restore()
    # ---------- D: the big red barn
    if cx>2160:
        X=3240;k=sm(P(t,R4,R4+.35));shk=6*S(t*55) if 19.1<t<R4 else 0;c.save();c.translate(shk,0)
        c.move_to(X+40,1560);c.line_to(X+40,960);c.line_to(X+170,770);c.line_to(X+560,640);c.line_to(X+950,770);c.line_to(X+1080,960);c.line_to(X+1080,1560);c.close_path();lin(c,640,1560,lt(BARN,.10),dk(BARN,.12));c.fill()
        for i in range(1,13): line(c,[(X+40+80*i,980 if i in(1,12) else 900),(X+40+80*i,1555)],4,dk(BARN,.22))
        line(c,[(X+10,985),(X+160,762),(X+560,628),(X+960,762),(X+1110,985)],36,CRM)
        el(c,X+560,828,112,96,CRM);el(c,X+560,828,94,79,(.36,.18,.22))
        fu=sm(P(t,22.6,23.0))
        if fu>0:
            c.save();c.new_path();c.rectangle(X+400,600,320,300);c.clip();c.arc(X+560,828,94,0,2*PI);c.clip() if False else c.new_path();
            for n,dx,q in(("berry",-46,0),("frog",48,.2)): pal(c,n,X+560+dx,lerp(1060,912,fu)-beat(t+q,16),.52,t)
            c.restore()
        rr(c,X+226,926,668,640,14);c.set_source_rgb(*CRM);c.fill();c.rectangle(X+250,950,620,612);lin(c,950,1562,(.30,.15,.20),(.46,.26,.24));c.fill()
        c.save();c.rectangle(X+250,950,620,650);c.clip()
        for q in range(9): el(c,X+270+75*q,1560,62,30+8*(q%3),HAY)
        if R4<=t<TURN+.25: elebum(c,X+560,1580-6*abs(S(t*6)),1.22+.03*S(t*9),t,1 if t<TURN else max(.03,math.cos(PI/2*P(t,TURN,TURN+.25))))
        c.restore()
        for d in(-1,1):                                       # doors swing open
            c.save();c.translate(X+560+d*310,950);c.scale(d*lerp(1,-.40,k) if True else 1,1);c.transform(C.Matrix(1,0.10*S(PI*k)+.05*k,0,1,0,0))
            c.rectangle(-310,0,310,612);lin(c,0,612,lt(BARN,.03) if k<.6 else dk(BARN,.12),dk(BARN,.18));c.fill()
            c.set_line_join(0);c.rectangle(-297,13,284,586);c.set_line_width(24);c.set_source_rgb(*CRM);c.stroke();line(c,[(-290,22),(-20,590)],22,CRM);line(c,[(-20,22),(-290,590)],22,CRM);c.restore()
        c.restore()
        if t<R4: rr(c,X+546,1330,28,30,8);c.set_source_rgb(.25,.12,.16);c.fill();tinytail(c,X+560,1335,1.25,t,1.3 if t<18.9 else 3)
        straw(c,X+560,1500,t-R4,40,5,1300,1000,1.2)
        if t>=TURN+.25:
            sx=max(.03,S(PI/2*P(t,TURN+.25,TURN+.5)));k=lerp(1.12,1.20,back(P(t,22.0,22.6)));up=sm(P(t,23.0,23.8));dy=beat(t-PARTY,14) if t>PARTY else 0
            ex,ey=X+600,lerp(1580,1625,P(t,22,22.6));toot=S(PI*P(t,21.7,22.5));el(c,ex,ey+4,270,28,(.1,.15,.3),.2)
            tr=max(up,.75*toot);elephant(c,ex,ey-dy,k,t,tr,t>21.6,sx,squash(t,22.55,.06))
            if t>22.7: pal(c,"duck",ex+112,pop(t,22.7,ey-200,ey-470*k,170,.5)-dy,.60,t,0,squash(t,23.2,.2),1 if 23.2<t<23.45 or 24.7<t<24.95 else 0,.6*abs(S(t*13)))if t>22.95 else None
            FEND.update(p=(ex,ey-dy,k,tr))
            for n,x0,x1,y,kk,d0 in((pig,X-330,X+165,1745,.95,22.7),(cow,X+1450,X+925,1750,.92,22.8)):
                if t>d0: u=1-(1-P(t,d0,d0+1.0))**2;n(c,lerp(x0,x1,u),y-(26*abs(S(t*11)) if u<1 else beat(t+.22,36)),kk,t,1,0,t>24,**(dict(wave=1.6) if n is pig else {}))
    # ---------- Plip
    x,y=key(t,[(0,(170,1610)),(.8,(170,1610)),(1.6,(225,1610)),(5.1,(225,1610)),(6.1,(1290,1610)),(10.65,(1290,1610)),(11.6,(2335,1610)),(12.0,(2335,1610)),(12.5,(2380,1600)),(16.0,(2300,1610)),(17.0,(3410,1680)),(17.6,(3410,1680)),(18.0,(3440,1680)),(23.0,(3440,1680))])
    h=0;sq=0;look=(.9,-.1);m="smile";arms=.2;tilt=0;k=.95;rot=0
    for a,b in((5.1,6.1),(10.65,11.6),(16.05,17.0)):
        if a<t<b: h=62*abs(S((t-a)/(b-a)*3*PI));tilt=.12;m="open"
    if .8<t<1.6: h=22*abs(S((t-.8)*PI/.267));m="o";tilt=.08
    if t<.8: look=(1,-.2);m="o"
    if 1.6<t<2.45: arms=1.0;look=(1,.2)
    if 2.45<t<R1: m="o";arms=.9;look=(.9,-.6)
    if R1<t<5.1: m="joy" if t>4.0 else "open";arms=1.9+.3*S(t*13);look=(.6,-.9);h=beat(t-R1,55) if t>4.05 else 0;sq=squash(t,R1,.2)
    if 6.1<t<R2:                                             # the cow tail tickles
        look=(.9,-.2);z=max(0,S(t*6.98));sq=.05*z;tilt=-.10*z;m="open" if t<7.5 else "o";arms=.3+.5*z
    if R2+.45<t<10.65: m="joy";arms=1.8+.3*S(t*13);h=beat(t-R2,45) if t>10.1 else 0
    if 11.6<t<R3:
        look=(.9,-.8)
        if t<12.9: q=abs(S((t-11.6)*PI/.65*2/2));tilt=.10+.06*q;sq=-.05*q;m="smile"
        else: tilt=.05;m="o" if t>13.3 else "open";arms=.8
    if R3<t<16.0:
        u=P(t,R3+.1,R3+.95);m="o" if t<15.3 else "joy";arms=1.9;h=4*150*u*(1-u);x=lerp(2380,2300,u);rot=-2*PI*sm(u);sq=squash(t,R3+.95,.25)
        if t>15.35: arms=1.6+.3*S(t*13)
    if 17.0<t<R4: look=(1,-.2);m="smile" if t<18.3 else "o";arms=.3;tilt=.07 if t<18 else 0
    if 19.1<t<R4: x+=4*S(t*50);look=(1,-.4)
    if R4<t<TURN: m="o";arms=2.0;look=(.9,-.9);h=jump(t,R4,.5,170);sq=squash(t,R4+.5,.2)
    if TURN<t<23.0: m="open";look=(.7,-1);arms=1.9+.3*S(t*13);h=beat(t-R4,40) if t>21.6 else 0
    ex=FEND.get("p");lift=t>23.0 and ex
    D.shadow=SHD
    if lift:                                                  # rides on the trunk
        X0,Y0,K,tr=ex;tx,ty=bez(trunkp(tr),1);qx,qy=X0+tx*K,Y0+(ty-20)*K;u=P(t,23.0,23.45);px,py=lerp(3440,qx,u),lerp(1680,qy,u)-4*150*u*(1-u);D.shadow=NONE
        at(c,px,py,lerp(.95,.80,u),lambda:plip(c,0,0,0,SKY,t,squash(t,23.45,.2),(0,0),"open" if t<24.2 else "joy",1.9+.35*S(t*12),.08*S(t*7)))
    elif R2+.42<=t<10.1: ghost(c,x,y-beat(t,20),k,t,squash(t,R2+.42,.2)+.03*S(t*20))
    else:
        if h>4: SHD(c,x,y+4,110,h);D.shadow=NONE
        if rot: at(c,x,y-h-150,k,lambda:(c.translate(0,150),plip(c,0,0,0,SKY,t,sq,look,m,arms,tilt)),rot)
        else: at(c,x,y,k,lambda:plip(c,0,0,h/k,SKY,t,sq,look,m,arms,tilt))
    D.shadow=SHD
    if R2<=t<R2+.42: u=P(t,R2,R2+.42);sheet(c,lerp(1782,1290,u),lerp(1182,1440,u)-4*190*u*(1-u),lerp(560,300,u),lerp(490,330,u),t*3,-.5*S(PI*u),26)
    if 10.1<=t<10.7: u=P(t,10.1,10.7);sheet(c,lerp(1290,1020,u),lerp(1440,1300,u)-4*260*u*(1-u),lerp(300,220,u),lerp(330,220,u),t*3,-2.4*u,26)
    # rooster in front of the party
    if t>23.1: rooster(c,3240+415,pop(t,23.1,2150,1835,60,.5)-beat(t,30),.82,t,1 if 24<t<24.9 else 0,0,not 24<t<24.9,1,flap=1)
    c.restore()
    if 18.3<t<19.75:                                          # thought bubble: a mouse?
        b=back(P(t,18.3,18.62))*(1-sm(P(t,19.55,19.75)))
        if b>0:
            el(c,235,1270,13*b,13*b,(1,1,1));el(c,262,1222,22*b,22*b,(1,1,1));c.save();c.translate(330,1070);c.scale(b,b);el(c,0,0,176,128,(1,1,1));c.translate(12,58)
            line(c,[(64,-18),(100,-26),(112,-54),(134,-60)],10,(1,.62,.70));ball(c,18,-34,62,38,(.72,.72,.78))
            for q in(-1,1): ball(c,-34+q*30,-88,25,25,(.72,.72,.78));el(c,-34+q*30,-86,15,15,PINK)
            ball(c,-34,-52,40,34,(.72,.72,.78));el(c,-48,-58,6,8,INK);el(c,-22,-58,6,8,INK);el(c,-36,-42,7,6,(1,.45,.55));c.restore()
    if t>PARTY:
        for x0,y0,v,cc,p,s in CONF:
            yy=y0*.8+v*(t-PARTY)*2.3
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    c.new_path()
    word(c,"WHO",t+.75,.2,2.65,[RED],290,430);word(c,"is hiding?",t+.2,.2,2.1,[BLU,PUR],175,625)
    word(c,"Oink, oink!",t,2.1,3.55,[(1,.42,.58)],180,520);word(c,"PIG!",t,R1,5.3,[(1,.42,.58)],340,520)
    word(c,"Who is it?",t,5.9,7.4,[BLU,PUR],185,500);word(c,"Moo!",t,7.5,8.95,[BRN],290,520);word(c,"COW!",t,R2,10.75,[BRN],330,520)
    word(c,"Sniff, sniff...",t,11.5,12.85,[GRN],160,500);word(c,"Flowers?",t,12.95,14.35,[(1,.42,.58),ORG,PUR],205,510)
    word(c,"ROOSTER!",t,R3,16.1,[RED],215,390);word(c,"Cock-a-doodle-doo!",t,R3+.25,16.1,[ORG],110,560)
    word(c,"Tiny tail!",t,16.95,18.25,[(.42,.50,.70)],170,480);word(c,"A mouse?",t,18.35,19.75,[(.42,.50,.70)],195,490)
    word(c,"Oh! So BIG!",t,R4+.05,TURN+.1,[PUR],180,480);word(c,"ELEPHANT!",t,TURN+.25,23.7,R6,205,480)
    word(c,"You found us!",t,PARTY+.1,30,R6,170,480)
if __name__=="__main__": run.main(frame,A)
