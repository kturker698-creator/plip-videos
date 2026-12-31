# Episode 17: Detective Plip, who ate the cookie? Reusable: room() (cosy evening living room, 4 zones), cookie() (with bites), nibbled bite lists,
# mouse() (mama and babies), sleuth() (Plip with checked cap), lens() (magnifying glass that shows a print, a bite or a huge eye), armchair(), blanket(), dark() (lights off, only eyes).
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at
SKY=(.16,.60,1);INK=(.16,.12,.25);WOOD=(.66,.42,.26);CK=(.90,.64,.34);CHOC=(.38,.21,.14);FUR=(.86,.72,.60);PNK=(1,.62,.70);CRM=(1,.96,.86);CORAL=(.95,.45,.40);CAP=(.72,.50,.30)
R6=[RED,ORG,(.95,.72,.05),GRN,BLU,PUR];SHD=D.shadow;NONE=lambda *a:None;_el=D.el;_bl=D.blink
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col):
    c.new_path();c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
def key(t,ks):
    if t<=ks[0][0]: return list(ks[0][1])
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b: u=sm(P(t,a,b));return [lerp(m,n,u) for m,n in zip(p,q)]
    return list(ks[-1][1])
# ---- cookie. bites: (angle, distance, radius) in parts of the cookie radius
CHIPS=[(-.45,-.42,.15),(.20,-.55,.13),(.52,-.12,.16),(-.08,-.08,.17),(-.60,.12,.13),(.30,.38,.15),(-.28,.50,.14),(.02,.78,.10),(.70,.30,.09),(-.12,-.80,.09)]
BIG=[(-.35,1.0,.34),(.25,1.02,.36),(-.95,1.05,.34),(-.05,.66,.34)]
def nibble(a0,a1,n=7): return [(lerp(a0,a1,i/(n-1)),.92,.115) for i in range(n)]
def cookie(c,x,y,r,bites=(),rot=0,half=0):
    if r<2:return
    c.save();c.translate(x,y);c.rotate(rot);c.rectangle(-r*1.15,-r*1.15,2.3*r,2.3*r);c.clip();c.push_group()
    el(c,0,r*.05,r,r,dk(CK,.30))
    c.new_path()
    for i in range(49): a=i*2*PI/48;q=r*(.975+.02*S(a*9));c.line_to(q*math.cos(a),q*S(a)-r*.02)
    c.close_path();g=C.RadialGradient(-r*.3,-r*.4,r*.1,0,0,r*1.05);g.add_color_stop_rgb(0,*lt(CK,.35));g.add_color_stop_rgb(.7,*CK);g.add_color_stop_rgb(1,*dk(CK,.16));c.set_source(g);c.fill()
    for i in range(16): a=i*2.4;q=r*.85*((i+.5)/16)**.5;el(c,q*math.cos(a),q*S(a),r*.035,r*.03,dk(CK,.22),.7)
    for a,b,s in CHIPS: el(c,a*r,b*r+r*.02,s*r,s*r*.92,dk(CHOC,.3),1,a*3);el(c,a*r,b*r,s*r*.95,s*r*.86,CHOC,1,a*3);el(c,a*r-s*r*.3,b*r-s*r*.35,s*r*.28,s*r*.18,(1,.9,.8),.5)
    c.set_operator(C.OPERATOR_CLEAR)
    for a,d,s in bites: c.new_path();c.arc(r*d*math.cos(a),r*d*S(a),r*s,0,2*PI);c.fill()
    if half: c.new_path();c.move_to(-2*r,-2*r);c.line_to(2*r,-2*r);c.line_to(2*r,-.12*r);[c.line_to(r-2*r*i/8,(-.12+.12*(i%2))*r) for i in range(9)];c.line_to(-2*r,0);c.close_path();c.fill()
    c.set_operator(C.OPERATOR_OVER);c.pop_group_to_source();c.paint();c.restore()
def crumbs(c,x,y,w,n,seed,s=1):
    R=random.Random(seed)
    for i in range(n): r=R.uniform(4,10)*s;el(c,x+R.uniform(-w,w),y+R.uniform(-9,9)*s,r,r*.75,R.choice([CK,dk(CK,.18),CHOC]))
def burst(c,x,y,d,n=16,s=1,seed=1):
    if not 0<=d<.9:return
    R=random.Random(seed)
    for i in range(n):
        a=-PI*R.uniform(.05,.95);v=R.uniform(180,520)*s;r=R.uniform(6,13)*s*(1-d/.9);el(c,x+v*math.cos(a)*d,y+v*S(a)*d+900*s*d*d,r,r*.8,R.choice([CK,dk(CK,.18),CHOC]))
def mprint(c,x,y,k,col=CHOC,rot=PI/2):               # tiny mouse foot print, walks to the right
    def f():
        el(c,0,4,12,14,col)
        for i in range(4): a=-PI/2+(i-1.5)*.52;el(c,24*math.cos(a),4+25*S(a),5,8,col,1,a+PI/2)
    at(c,x,y,k,f,rot)
def fprint(c,x,y,k):                                   # big webbed frog foot print, same direction as the mouse prints
    def f():
        c.new_path();c.move_to(-10,-26);c.line_to(74,-62);c.curve_to(62,-40,62,-24,92,0);c.curve_to(62,24,62,40,74,62);c.line_to(-10,26);c.close_path();c.set_line_join(1);c.set_line_width(16);c.set_source_rgb(*lt(CHOC,.10));c.stroke_preserve();c.fill()
        el(c,-24,0,42,36,CHOC);[el(c,X,Y,19,18,CHOC) for X,Y in((78,-64),(98,0),(78,64))]
    c.save();c.translate(x,y);c.scale(k,k*.72);f();c.restore()
# ---- friends
def mouse(c,x,y,k,t,mood="smile",sq=0,look=(0,0),wave=0,ph=0,scarf=GRN,belly=0,rot=0,tail=1,hold=None):
    def f():
        c.scale(1+sq,1-sq)
        if tail: line(c,[(60+i*13,-30-46*S(i*.42)*(i/12)-10*S(t*5+i*.4)*(i/12)) for i in range(13)],13,dk(PNK,.12))
        for d in(-1,1): el(c,d*40,-7,30,13,PNK)
        b=1+.22*belly;ball(c,0,-72,76*b,70,FUR);el(c,0,-62,50*b,48,lt(FUR,.6),.9)
        for d in(-1,1):
            c.save();c.translate(d*74,-226);c.rotate(d*(.12+.10*S(t*6+ph)));ball(c,0,0,56,58,dk(FUR,.05));el(c,0,4,37,40,PNK,.9);c.restore()
        ball(c,0,-162,98,82,FUR);el(c,0,-132,50,36,lt(FUR,.62),.95)
        rr(c,-66,-103,132,27,13);c.set_source_rgb(*scarf);c.fill();rr(c,28,-92,28,52,11);c.set_source_rgb(*dk(scarf,.14));c.fill()
        for d in(-1,1):
            for q in(-1,0,1): line(c,[(d*46,-140+q*7),(d*112,-142+q*19)],4,dk(FUR,.42))
        face(c,0,-164,.82,t,ph,look,mood)
        ball(c,0,-147,14,11,(1,.42,.52))
        if hold: hold()
        for d in(-1,1):
            c.save();c.translate(d*62,-92);c.rotate(-d*(.2+1.9*wave*(1+.15*S(t*14+ph))) if not hold else d*.55);line(c,[(0,0),(d*20,30)],24,dk(FUR,.12));el(c,d*22,33,14,14,PNK);c.restore()
    SHD(c,x,y,80*k,0);at(c,x,y,k,f,rot)
def capdraw(c):
    c.new_path();c.move_to(-100,-248);c.curve_to(-104,-400,104,-400,100,-248);c.close_path();c.save();c.clip_preserve();shade(c,CAP,0,-310,110);c.fill()
    for i in range(-6,7): line(c,[(i*30-60,-400),(i*30+40,-230)],6,lt(CAP,.32));line(c,[(i*30+60,-400),(i*30-40,-230)],6,dk(CAP,.22))
    c.restore()
    c.new_path();c.move_to(-128,-236);c.curve_to(-80,-282,80,-282,128,-236);c.curve_to(70,-250,-70,-250,-128,-236);c.close_path();c.set_line_join(1);c.set_line_width(14);c.set_source_rgb(*dk(CAP,.30));c.stroke_preserve();c.fill()
    ball(c,0,-366,20,16,RED)
def sleuth(c,x,y,k,t,h=0,sq=0,look=(0,0),m="smile",arms=0,tilt=0,cap=1,capy=0):
    def f():
        plip(c,0,0,h,SKY,t*(.3 if cap else 1),sq,look,m,arms,tilt)
        if cap: c.save();c.translate(0,-h-150);c.rotate(tilt);c.translate(0,150);c.scale(1+sq,1-sq);c.translate(0,capy);capdraw(c);c.restore()
    at(c,x,y,k,f)
def lens(c,x,y,r,fn,hx,hy):                            # handle ends in Plip's hand
    a=math.atan2(hy-y,hx-x);ex,ey=x+r*math.cos(a),y+r*S(a);line(c,[(ex,ey),(hx,hy)],30,dk(WOOD,.25));line(c,[(ex,ey),(hx,hy)],18,lt(WOOD,.12))
    c.save();c.new_path();c.arc(x,y,r,0,2*PI);c.clip();c.set_source_rgb(.88,.96,1);c.paint();c.translate(x,y);fn();c.restore()
    c.save();c.new_path();c.arc(x,y,r-6,0,2*PI);c.clip();c.translate(x,y);c.rotate(.7);c.rectangle(-r,-r*.72,2*r,r*.26);c.rectangle(-r,-r*.34,2*r,r*.09);c.set_source_rgba(1,1,1,.30);c.fill();c.restore()
    c.new_path();c.arc(x,y,r,0,2*PI);c.set_line_width(24);c.set_source_rgb(*dk(YEL,.22));c.stroke();c.arc(x,y,r-2,0,2*PI);c.set_line_width(12);c.set_source_rgb(*YEL);c.stroke()
def pal(c,n,x,y,k,t,h=0,sq=0,q=0,m="smile",flap=0,rot=0,air=0):
    SHD(c,x,y+3,92*k,h*k);D.shadow=NONE
    at(c,x,y,k,{"berry":lambda:berry(c,0,0,h,t,sq,m,rot),"frog":lambda:frog(c,0,0,h,t,sq,"open" if m in("open","joy","o") else "smile",air,.999),"duck":lambda:duck(c,0,0,h,t,sq,q,rot,flap)}[n]);D.shadow=SHD
# ---- room
rn=random.Random(8);SN=[(rn.uniform(0,1),rn.uniform(0,1),rn.uniform(3,7),rn.uniform(.05,.11)) for _ in range(34)]
def win(c,x,y,w,h,t,moon=1):
    c.save();rr(c,x,y,w,h,18);c.clip();lin(c,y,y+h,(.10,.13,.38),(.30,.36,.68));c.paint()
    if moon: el(c,x+w*.68,y+h*.27,44,44,(1,.95,.72));el(c,x+w*.68-20,y+h*.27-12,36,36,(.14,.17,.43))
    el(c,x+w*.25,y+h+20,w*.55,h*.28,(.80,.88,1));el(c,x+w*.85,y+h+20,w*.5,h*.22,(.90,.95,1))
    for a,b,r,v in SN: el(c,x+(a*w+12*S(t+a*9)),y+((b+v*t)%1)*h,r,r,(1,1,1),.9)
    c.restore();rr(c,x,y,w,h,18);c.set_line_width(22);c.set_source_rgb(*CRM);c.stroke();line(c,[(x+w/2,y),(x+w/2,y+h)],12,CRM);line(c,[(x,y+h/2),(x+w,y+h/2)],12,CRM);box(c,x-26,y+h+4,w+52,26,10,CRM)
def curtain(c,x,y,h,d,col):
    c.new_path();c.move_to(x,y);c.line_to(x+d*96,y);c.curve_to(x+d*96,y+h*.4,x+d*20,y+h*.55,x+d*42,y+h);c.line_to(x,y+h);c.close_path();lin(c,y,y+h,lt(col,.15),dk(col,.15));c.fill()
    for q in(24,50): line(c,[(x+d*q,y+8),(x+d*q*.6,y+h*.6)],5,dk(col,.16))
def frame_(c,x,y,w,h,fn,col=(.93,.72,.30)):
    box(c,x-w/2-16,y-h/2-16,w+32,h+32,14,col);c.save();rr(c,x-w/2,y-h/2,w,h,8);c.clip();c.set_source_rgb(*CRM);c.paint();c.translate(x,y);fn();c.restore()
def room(c,t,x0,x1):
    c.rectangle(x0,-400,x1-x0,1800);lin(c,0,1150,(.10,.40,.50),(.24,.62,.66));c.fill()
    for i in range(int(x0//90)-1,int(x1//90)+2):
        for j in range(-1,14):
            X=i*90+45*(j%2);Y=60+j*84;c.new_path();c.move_to(X,Y-17);c.line_to(X+12,Y);c.line_to(X,Y+17);c.line_to(X-12,Y);c.close_path();c.set_source_rgba(1,1,1,.10);c.fill()
    c.rectangle(x0,1110,x1-x0,220);lin(c,1110,1330,CRM,(.95,.87,.72));c.fill();box(c,x0-20,1096,x1-x0+40,24,8,CRM)
    for i in range(int(x0//180)-1,int(x1//180)+2): rr(c,i*180+18,1142,144,120,12);c.set_line_width(6);c.set_source_rgb(.88,.77,.60);c.stroke()
    c.rectangle(x0,1300,x1-x0,1000);lin(c,1300,1920,(.86,.60,.38),(.66,.40,.24));c.fill();box(c,x0-20,1282,x1-x0+40,30,8,(.99,.93,.82))
    for j,y in enumerate((1375,1465,1575,1705,1860)):
        line(c,[(x0,y),(x1,y)],5,(.62,.38,.22),0)
        for i in range(int(x0//520)-1,int(x1//520)+2): X=i*520+(j%2)*260;line(c,[(X,(1312,1375,1465,1575,1705)[j]),(X,y)],5,(.62,.38,.22),0)
    vis=lambda a,b:b>x0-60 and a<x1+60
    if vis(40,1040):
        curtain(c,30,690,400,1,CORAL);win(c,80,730,250,290,t);curtain(c,380,690,400,-1,CORAL);line(c,[(20,690),(390,690)],16,dk(WOOD,.1))
        frame_(c,890,850,190,190,lambda:(el(c,0,-20,200,200,(.75,.93,1)),at(c,-275,-108,.50,lambda:whale(c,550,340,1,1.5)),c.rectangle(-100,66,200,60),c.set_source_rgb(.35,.72,.98),c.fill()))
    if vis(1200,1920):                                 # fireplace
        x=1590;box(c,x-250,900,500,410,10,(.80,.42,.34))
        for j in range(8):
            for i in range(6): X=x-250+i*92-(46 if j%2 else 0);a,b=max(x-246,X+4),min(x+246,X+88);(rr(c,a,908+j*50,b-a,42,7),c.set_source_rgb(*lt((.80,.42,.34),.10+.08*((i*3+j)%3))),c.fill()) if b-a>16 else None
        c.new_path();c.move_to(x-150,1306);c.line_to(x-150,1130);c.curve_to(x-140,1010,x+140,1010,x+150,1130);c.line_to(x+150,1306);c.close_path();c.set_source_rgb(.22,.12,.16);c.fill()
        el(c,x,1240,140,90,(1,.55,.15),.30)
        for s,col in((1,(1,.45,.12)),(.66,(1,.72,.18)),(.36,(1,.93,.6))):
            for q in(-1,0,1):
                hh=(150+34*S(t*5+q*2))*s*(1 if q==0 else .72);X=x+q*52;c.new_path();c.move_to(X-46*s,1284);c.curve_to(X-54*s,1284-hh*.5,X-8+10*S(t*4+q),1284-hh*.7,X+8*S(t*4+q),1284-hh);c.curve_to(X+10*s,1284-hh*.6,X+56*s,1284-hh*.5,X+46*s,1284);c.close_path();c.set_source_rgb(*col);c.fill()
        line(c,[(x-90,1290),(x+80,1274)],30,dk(WOOD,.25));line(c,[(x-80,1272),(x+90,1290)],30,dk(WOOD,.10));box(c,x-290,870,580,44,12,WOOD)
        rr(c,x-180,790,60,80,14);c.set_source_rgb(*BLU);c.fill()
        for q in(-1,0,1): line(c,[(x-150+q*12,800),(x-150+q*34,740)],7,GRN);el(c,x-150+q*34,735,19,19,(YEL,RED,ORG)[q+1])
        ball(c,x+150,820,50,50,YEL);el(c,x+150,820,38,38,(1,1,1));line(c,[(x+150,820),(x+150,794)],7,INK);line(c,[(x+150,820),(x+150+22*math.cos(t*.4),820+22*S(t*.4))],6,INK)
    if vis(2150,3000):                                 # bookshelf and picture
        x=2700;box(c,x-190,740,380,570,14,WOOD);rr(c,x-166,764,332,522,8);c.set_source_rgb(*dk(WOOD,.42));c.fill();R=random.Random(4)
        for j in range(3):
            y=928+j*174;X=x-160
            while X<x+128:
                w=R.uniform(28,46);h=R.uniform(96,142);col=R.choice(R6+[(.2,.7,.68)])
                if R.random()<.86: rr(c,X,y-h,w,h,5);c.set_source_rgb(*mix(col,(.9,.85,.8),.12));c.fill();c.rectangle(X,y-h+16,w,9);c.set_source_rgba(1,1,1,.55);c.fill()
                X+=w+3
            box(c,x-176,y,352,18,4,lt(WOOD,.12))
        frame_(c,2280,860,200,230,lambda:at(c,0,112,.6,lambda:moonpic(c)),(.62,.42,.90))
    if vis(3000,4200): curtain(c,3122,690,420,1,PUR);win(c,3167,730,230,290,t);curtain(c,3447,690,420,-1,PUR);line(c,[(3122,690),(3457,690)],16,dk(WOOD,.1))
def moonpic(c): el(c,0,-190,200,220,(.80,.95,.75));at(c,0,-60,.8,lambda:berry(c,0,0,0,1.5))
def glow(c,x,y,r,a):
    g=C.RadialGradient(x,y,10,x,y,r);g.add_color_stop_rgba(0,1,.90,.60,a);g.add_color_stop_rgba(1,1,.90,.60,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,2*PI);c.fill()
def lamp(c,t,on):
    line(c,[(540,-400),(540,742)],9,INK);c.new_path();c.move_to(490,742);c.line_to(590,742);c.line_to(668,850);c.line_to(412,850);c.close_path();lin(c,742,850,lt(YEL,.15),dk(YEL,.12));c.fill();el(c,540,852,46,24,(1,1,.85) if on else (.6,.6,.6));rr(c,404,840,272,18,9);c.set_source_rgb(*dk(YEL,.2));c.fill()
    if on: glow(c,540,950,520,.34)
def flamp(c,on):
    line(c,[(3985,1040),(3985,1470)],16,dk(WOOD,.3));el(c,3985,1474,74,18,dk(WOOD,.35));c.new_path();c.move_to(3935,860);c.line_to(4035,860);c.line_to(4095,1050);c.line_to(3875,1050);c.close_path();lin(c,860,1050,(1,.93,.72),(1,.80,.45));c.fill()
    if on: glow(c,3985,1000,430,.40)
def table(c):
    el(c,540,1668,250,30,(.2,.1,.1),.22)
    for x in(370,710): rr(c,x-20,1440,40,225,12);c.set_source_rgb(*dk(WOOD,.2));c.fill()
    c.new_path();c.move_to(268,1372);c.line_to(812,1372);c.line_to(846,1530)
    for i in range(8): X=846-76.5*i;c.curve_to(X-10,1566,X-66,1566,X-76.5,1530)
    c.close_path();lin(c,1372,1560,(1,1,1),(.86,.90,.98));c.fill_preserve();c.save();c.clip()
    for i in range(9): c.rectangle(250+i*74,1360,34,220)
    c.set_source_rgba(*RED,.75);c.fill();c.rectangle(230,1420,620,30);c.rectangle(230,1490,620,30);c.set_source_rgba(*RED,.35);c.fill();c.restore();c.new_path()
    el(c,540,1372,276,40,(1,.99,.97));el(c,540,1376,150,20,(.75,.72,.78),.5)
def plate(c):
    rr(c,524,1300,32,66,8);c.set_source_rgb(.55,.80,.95);c.fill();el(c,540,1366,78,15,(.45,.72,.90));el(c,540,1300,176,26,(.45,.72,.90));el(c,540,1294,176,25,(.72,.90,1));el(c,540,1293,136,17,(.86,.96,1))
def armchair(c,front=0):
    x=3600
    if not front:
        el(c,x,1600,330,34,(.2,.1,.1),.22)
        for d in(-1,1): rr(c,x+d*220-22,1540,44,62,10);c.set_source_rgb(*dk(WOOD,.3));c.fill()
        c.new_path();c.move_to(x-230,1500);c.line_to(x-230,1120);c.curve_to(x-220,960,x+220,960,x+230,1120);c.line_to(x+230,1500);c.close_path();shade(c,CORAL,x,1200,330);c.fill()
        for i in range(3):
            for j in range(2): el(c,x-110+i*110,1090+j*100,13,13,dk(CORAL,.25))
        box(c,x-216,1380,432,96,34,lt(CORAL,.18))
    else:
        box(c,x-270,1440,540,120,24,dk(CORAL,.06))
        for d in(-1,1): rr(c,x+d*245-58,1270,116,292,50);shade(c,CORAL,x+d*245,1380,170);c.fill();el(c,x+d*245,1322,38,36,lt(CORAL,.22),.7)
def blanket(c,t,k,w):                                  # lump that wiggles; k 1 on the chair .. 0 flown away
    x,y=3600,1440;c.save();c.translate(x,y)
    if k<1: c.translate(420*(1-k),-1100*(1-k));c.rotate(2.4*(1-k))
    q=8*w*S(t*21);s=1+.03*w*S(t*17);c.scale(1/s,s);c.new_path();c.move_to(-205,30);c.curve_to(-215,-90,-150+q,-150,-105+q,-185);c.curve_to(-70+q,-255,-20,-225,0+q,-215);c.curve_to(40+q,-280,90,-215,112+q,-170);c.curve_to(165+q,-140,215,-70,205,30)
    for i in range(6): X=205-410/6*i;c.curve_to(X-12,58,X-56,58,X-410/6,30)
    c.close_path();shade(c,(.35,.55,.92),0,-100,230);c.fill_preserve();c.save();c.clip();c.new_path()
    for i in range(-4,5): line(c,[(i*62+q*.6,-300),(i*70,70)],13,(.62,.78,1),0);line(c,[(-260,-60+i*62),(-80,-84+i*62),(80,-70+i*62),(260,-56+i*62)],13,(1,.85,.45),0)
    c.restore();c.restore()
def eyesd(c,x,y,s,t,ph=0,joy=False,look=0):            # eyes that shine in the dark
    b=blink(t,ph)
    for d in(-1,1): el(c,x+d*30*s,y,21*s,25*s*b,(1,1,.86));(el(c,x+d*30*s+look*7*s,y+2*s,11*s,14*s*b,INK) if b==1 else None)
# ---- time table
OFF,ON=.5,2.0;CAPT=4.5;STOMP=8.5;CHOMP=12.5;GULP=14.0;POP=19.0;SORRY=21.0;SHARE=22.5;OFF2,ON2=24.5,25.5
CAM=[(5.25,(540,1350,1)),(6.1,(1560,1350,1)),(10.1,(1560,1350,1)),(10.9,(2580,1350,1)),(15.0,(2580,1350,1)),(15.8,(3600,1350,1)),(17.2,(3600,1350,1)),(18.9,(3600,1340,1.16)),(19.2,(3600,1350,1))]
WALK=[(5.25,(330,)),(6.0,(1265,)),(10.1,(1265,)),(10.9,(2285,)),(15.0,(2285,)),(15.8,(3215,))]
def wiggle(x,amp,t): return amp*S(t*30)*max(0,1-x) if 0<=x<1 else 0
def trail(c,x0,x1):
    for i in range(43):
        X=790+i*61
        if x0-40<X<x1+40 and not 2500<X<2720: Y=1640+26*S(i*.35)+(18 if i%2 else -18);mprint(c,X,Y,.92,CHOC,PI/2+.12*math.cos(i*.35));(crumbs(c,X+26,Y+34*(1 if i%4<2 else -1),24,2,i) if i%3==0 else None)
def dark(t):
    return max(P(t,OFF,OFF+.12)*(1-P(t,ON,ON+.12)),P(t,OFF2,OFF2+.12)*(1-P(t,ON2,ON2+.12)))
MESS=[(-30,8),(26,14),(-14,24),(36,-4),(-42,-6),(6,30),(-52,16),(50,20)]
def messy(c,x,y,s):
    for i,(a,b) in enumerate(MESS): el(c,x+a*s,y+b*s,(5+i%3*2)*s,(4+i%3*2)*s,CHOC if i%3==0 else dk(CK,.12))
def frame(c,t):
    D.blink=lambda q,ph:_bl(q+.7,ph);c.new_path();cx,cy,z=key(t,CAM);c.save();c.translate(540,1350);c.scale(z,z);c.translate(-cx,-cy)
    x0,x1=cx-545/z,cx+545/z;off=dark(t)>.5;room(c,t,x0,x1);px=key(t,WALK)[0];go=5.25<t<6.0 or 10.1<t<10.9 or 15.0<t<15.8;hop=abs(S((t-5.25)*4*PI/.5/2))*34 if go else 0
    tm=t%.5/.5;bob=12*S(PI*tm)                          # soft finger-snap bounce
    # ---------------------------------------------- zone 1: table
    if x0<1080:
        lamp(c,t,not off)
        gasp=ON<t<4.2;jm=jump(t,ON,.45,90);lk=(1,.2) if t<ON else(1,.3)
        cap=1 if t>CAPT-.5 else 0;capy=-900*(1-bnc(P(t,CAPT-.5,CAPT+.25)))
        fm="open" if t<ON else "o"
        if t<5.9: pal(c,"frog",105,1525,1.0,t,jump(t,ON+.05,.45,80)+(bob if t>2.6 else 0),0,0,"open" if t<4.6 else "smile")
        pal(c,"duck",955-130*P(t,5.4,6.1),1510,1.02,t,jump(t,ON+.1,.45,80)+(bob if t>2.6 else 0),0,max([S(PI*P(t,a,a+.25)) for a in(2.15,2.5,3.4)]),"smile",.6*abs(S(t*14)) if ON<t<2.7 else 0)
        if t<5.4: pal(c,"berry",785,1408,1.0,t,jump(t,ON+.03,.45,80)+(bob if t>2.6 else 0),0,0,fm if t<4.4 else "open")
        if t<5.25: sleuth(c,285,1420,.92,t,jm+(bob if t>2.6 else 0),squash(t,ON+.45,.12)+squash(t,CAPT-.2,.2),lk if t<4.2 else(0,-1 if t<CAPT-.2 else 0),"open" if t<OFF else("o" if t<CAPT else "joy"),1.6 if ON<t<2.7 else(1.2 if CAPT<t<5.2 else 0),0,cap,capy)
        table(c);plate(c)
        if t>=1.75: crumbs(c,540,1288,120,16,3);crumbs(c,560,1392,190,9,5)
        n=sum(t>a for a in(.80,1.05,1.30));ex=540+max(0,t-1.6)**2*5200;ey=1150-(jump(t,1.6,.5,120))
        if t<ON: cookie(c,ex,ey,134+(0 if t>OFF else 6*S(t*12)),BIG[:n],.25*max(0,t-1.6)*8)
        if t<OFF:
            for i in range(3): star(c,(420,668,640)[i],(1070,1050,1240)[i],30*abs(S(t*7+i*2)),(1,1,.8))
        for i,a in enumerate((.80,1.05,1.30)): burst(c,560,1070,t-a,12,.9,i)
    trail(c,x0,x1) if t>1.9 else None
    # ---------------------------------------------- zone 2: foot print, frog
    if x1>1100 and x0<2100:
        el(c,1585,1700,430,62,PUR,.0)
        fx,fh,air,fy=1905,0,0,1530
        if 5.6<t<8.0: fx=1880
        if 8.0<=t<STOMP: k=P(t,8.0,STOMP);fx=lerp(1880,1775,k);fh=jump(t,8.0,.5,330);air=1;fy=lerp(1530,1650,k)
        elif STOMP<=t<9.0: fx=1775;fy=1650
        elif 9.0<=t<9.45: k=P(t,9.0,9.45);fx=lerp(1775,1890,k);fh=jump(t,9,.45,200);air=1;fy=lerp(1650,1530,k)
        elif t>=9.45: fx=1890
        if t>9.0: fprint(c,1770,1668,1.25)
        if t>5.4: pal(c,"frog",fx,fy,1.22,t,fh+(bob if t>9.5 or t<7.9 else 0),squash(t,STOMP,.34)+squash(t,9.45,.2),0,"open" if t>6.9 else "smile",0,0,air)
        for i in range(8):                             # stomp dust
            d=t-STOMP
            if 0<d<.5: el(c,1775+(i-3.5)*(30+130*d),1655-60*d,20*(1-d*2),16*(1-d*2),(1,.95,.85),.8)
    # ---------------------------------------------- zone 3: nibbled piece, duck
    if x1>2100 and x0<3130:
        sx=2610;el(c,sx,1602,140,20,(.2,.1,.1),.22)
        for d in(-1,0,1): line(c,[(sx+d*50,1420),(sx+d*92,1595)],26,dk(WOOD,.12+.1*(d==0)))
        el(c,sx,1420,140,34,dk(WOOD,.05));el(c,sx,1410,140,32,lt(WOOD,.22))
        bt=nibble(2.4,3.9);r=108
        if t<CHOMP: cookie(c,sx,1310,r,bt,.0)
        elif t<GULP: cookie(c,sx,1310,r,bt+[(-.15,.80,.66),(.55,1.05,.45),(-.85,1.05,.45)],0)
        crumbs(c,sx,1408,90,10 if t>CHOMP else 5,9);burst(c,sx+50,1290,t-CHOMP,18,1,4);burst(c,sx,1310,t-GULP,14,1,6)
        lu=max(sm(P(t,CHOMP-.18,CHOMP))*(1-sm(P(t,CHOMP+.1,CHOMP+.4))),sm(P(t,GULP-.18,GULP))*(1-sm(P(t,GULP+.12,GULP+.45))))
        ch=1 if CHOMP+.4<t<GULP-.25 or GULP+.5<t<15.4 else 0
        pal(c,"duck",2915-150*P(t,15,15.7)-(120 if t<GULP-.3 else 185)*lu,1600,1.45,t,bob*.6 if not lu else 0,.05*S(t*24)*ch,max(1.5*sm(P(t,CHOMP-.35,CHOMP-.12))*(1-P(t,CHOMP,CHOMP+.05)),1.5*sm(P(t,GULP-.3,GULP-.1))*(1-P(t,GULP,GULP+.05)),.5*abs(S(t*13))*ch),"smile",.4*lu,-.16*lu)
        if t>CHOMP: messy(c,2915-150*P(t,15,15.7)-(120 if t<GULP-.3 else 185)*lu-64,1600-1.45*150-bob*.6*(not lu)+6*lu,.8)
    # ---------------------------------------------- zone 4: armchair, mice
    if t>=14.9 or x1>3125:
        flamp(c,not off);armchair(c)
        up=t>=POP;party=t>=ON2;gone=t>OFF2+.55
        if t>POP-.1:
            u=back(P(t,POP,POP+.35));md="o" if t<POP+.7 else("smile" if t<SORRY else("sad" if t<SORRY+.75 else("open" if t<ON2 else "joy")))
            hc=None if gone else (lambda:cookie(c,0,-46,62,BIG[:0]+[(-.6,1.0,.3),(-2.5,1.0,.3)] ,.0,0 if t<SHARE else 1))
            tl=.10*S(PI*P(t,SORRY,SORRY+1.2));at(c,3600+0,1440+60*(1-u),max(.05,u),lambda:mouse(c,0,0,1.32,t,md,squash(t,POP+.2,.15),(0,0) if not SORRY<t<SORRY+.75 else(0,1),1 if party else 0,.3,GRN,1.0 if party else .5,tl,1,hc))
            if party: messy(c,3600,1440-124*1.32,.9)
        armchair(c,1)
        if t<POP+.12: tail_=[(3440-i*17,1425-70*S(i*.36)*(i/13)-16*S(t*8+i*.45)*(i/13)) for i in range(14)];line(c,tail_,24,dk(PNK,.38));line(c,tail_,15,lt(PNK,.1))
        for i,(bx,by,kk,cc) in enumerate(((3355,1284,.62,YEL),(3845,1284,.62,RED),(3600,1016,.60,BLU))):
            t0=POP+.35+i*.25;u=back(P(t,t0,t0+.3))
            if u>.02: at(c,bx,by,u,lambda:mouse(c,0,-(jump(t,t0,.4,60)+(bob*1.4 if t>POP+1.2 else 0)),kk,t,"joy" if party or t<SORRY else("smile" if t<SHARE else "open"),0,(0,.6) if i<2 else(0,1),1 if t0<t<SORRY or party else 0,.9*i,cc,.8 if party else 0,0,i!=0));(messy(c,bx,by-124*kk-(bob*1.4),.55) if party else None)
        if t<POP+.7: blanket(c,t,1-P(t,POP,POP+.6)**1.3,1 if t>16.2 and S(t*2.6)>-.3 or t>17.8 else .15)
        for i in range(12):
            d=t-POP
            if 0<d<.6: a=i*PI/6+.2;star(c,3600+520*d*math.cos(a)*1.2,1290+520*d*S(a),44*(1-d/.6),(YEL,(1,1,1),PNK)[i%3])
        A4=lambda a:jump(t,POP+a,.45,110)+(bob if t<POP or t>POP+.6 else 0)
        fr=[("frog",3985,1700,1.08),("duck",3865,1800,1.0),("berry",3372,1800,1.05)]
        if t>=14.9:
            fm="o" if POP<t<POP+.8 else("open" if t<ON2 else "joy")
            for i,(n,X,Y,k) in enumerate(fr):
                v=1-sm(P(t,14.9,15.9));X+=v*(900 if n!="berry" else -1252);Y-=295*v*(n=="berry");k-=.13*v*(n=="berry");pal(c,n,X,Y,k,t,A4(.03*i),0,max(S(PI*P(t,POP+.1,POP+.35)),S(PI*P(t,POP+.5,POP+.75)),.5*abs(S(t*13)) if ON2<t<26.6 else 0),fm,.6*abs(S(t*13)) if party else 0)
                if party: messy(c,X+(-44 if n=="duck" else 0),Y-k*(({"frog":84,"duck":150,"berry":96}[n])+A4(.03*i)),.7)
    # ---------------------------------------------- detective and helper
    if t>=5.25:
        inz=px>3000;y=1600 if not inz else 1640
        if t<14.9: 
            u=sm(P(t,5.4,6.0));bx=lerp(785,px-165,u)
            if t>=5.4: pal(c,"berry",bx,lerp(1408,1505,u),.92,t,hop*.8+bob,0,0,"o" if STOMP<t<9.4 or CHOMP<t<13.2 or GULP<t<14.8 else "smile")
        wow=STOMP<t<STOMP+.7 or CHOMP<t<CHOMP+.6 or GULP<t<GULP+.7 or POP<t<POP+.8
        m="o" if wow else("joy" if t>ON2 or SHARE<t<SHARE+1 or 19.8<t<SORRY else "smile")
        lk=(1,.5) if t<15 else(1,-.1)
        jh=hop+bob*.6+jump(t,STOMP,.4,70)+jump(t,CHOMP,.4,60)+jump(t,GULP,.4,60)+jump(t,POP,.45,110)
        sleuth(c,px,y,.98,t,jh,.05*S(t*25) if go else 0,lk,m,(1.5 if party_(t) or POP<t<POP+.8 else .1),.06*S(t*12) if go else 0)
        if t>ON2: messy(c,px,y-.98*(100+jh),.95)
        # magnifying glass
        hx,hy=px+126,y-.98*(105+jh)
        if t<SHARE-.6:
            if 6.0<=t<10.15:  k=sm(P(t,6.0,6.5))*(1-sm(P(t,9.8,10.15)));tx,ty,md=1515,1450,"print"
            elif 10.9<=t<15.0: k=sm(P(t,10.9,11.3))*(1-sm(P(t,CHOMP-.55,CHOMP-.2)));tx,ty,md=2508,1290,"bite"
            else: k=0;tx,ty,md=px+40,1400,"eye"
            rx,ry=px+165,y-300-.9*jh
            if md=="eye" and 15.9<t<POP: k=sm(P(t,15.9,16.2))*(1-sm(P(t,17.4,17.7)));tx,ty=px+46,y-.98*(141+jh)
            LX,LY=lerp(rx,tx,k),lerp(ry,ty,k);r=lerp(74,138 if md!="eye" else 104,k)
            def inside():
                if md=="print" and k>.5: c.set_source_rgb(.90,.70,.50);c.paint();line(c,[(-200,70),(200,70)],10,(.62,.38,.22));mprint(c,-16,0,3.0);crumbs(c,60,70,40,4,2,2)
                elif md=="bite" and k>.5: cookie(c,215,30,250,nibble(2.5,3.8,8))
                elif md=="eye" and k>.5: c.set_source_rgb(*lt(SKY,.12));c.paint();b=blink(t,0);el(c,4,0,52,66*b,INK);(el(c,-12,-24,20,24,(1,1,1)),el(c,22,24,10,11,(1,1,1),.8)) if b==1 else None
            lens(c,LX,LY,r,inside,hx,hy)
    # sharing: pieces fly to the friends
    if SHARE<=t<OFF2+.4:
        for i,(X,Y,s) in enumerate(((3345,1520,52),(3372,1735,44),(3985,1632,44),(3768,1690,44),(3355,1244,24),(3845,1244,24),(3600,976,24))):
            u=sm(P(t,SHARE+.08*i,SHARE+.08*i+.55));xx=lerp(3600,X,u);yy=lerp(1350,Y,u)-260*u*(1-u)*(1 if Y>1400 else .3)
            if u>0: cookie(c,xx,yy+(0 if u<1 else -bob*.7),s,[(-.8,1,.5),(-2.3,1,.55)],i+u*4)
    # lights off, only eyes
    k=dark(t)
    if k>0:
        c.rectangle(x0-50,-600,x1-x0+100,3200);c.set_source_rgba(.05,.05,.17,.80*k);c.fill()
        if t<3:
            if k>.5:
                for X,Y,s,p in((105,1382,1.0,.3),(285,1290,1.25,.9),(785,1296,.85,1.6),(912,1322,.9,2.2)): eyesd(c,X,Y,s,t,p,look=0)
                ex=540+max(0,t-1.6)**2*5200;q=back(P(t,.58,.75))
                if t<ON: eyesd(c,ex+0,1000-60*S(PI*P(t,1.6,1.9))+14*abs(S(t*4*PI)),1.05*q+.01,t,-1.5,look=.0)
        elif k>.5:
            for i,(X,Y,s) in enumerate(((3215,1500,1.3),(3372,1682,.9),(3985,1546,1.05),(3821,1614,.9),(3355,1180,.65),(3845,1180,.65),(3600,916,.65),(3600,1222,1.1))): eyesd(c,X,Y+10*S(t*26+i),s,t,i*.37)
        for i,(X,Y,a) in enumerate(((860,990,.80),(250,900,1.05),(850,860,1.30),(3330,1080,24.75),(3860,1100,24.95),(3560,820,25.15))):
            if a<=t<a+.42 and (t<ON or t>20): crunch(c,X,Y,back(P(t,a,a+.12))*(1-P(t,a+.32,a+.42)),i)
    c.restore()
    for i in range(26):                                # crumb confetti at the end
        d=t-ON2
        if d>0: X=(i*197)%1080;Y=-60-(i*131)%700+(420+(i*37)%160)*d;el(c,X+20*S(t*3+i),Y,13,10,(CK,CHOC,YEL)[i%3]) if Y<H else None
    word(c,"WHO ATE",t,2.05,4.25,[RED,ORG,PUR],190,330);word(c,"the cookie?",t,2.3,4.25,[(.70,.42,.18)],165,530)
    word(c,"Look for",t,4.45,6.0,[BLU],150,330);word(c,"CLUES!",t,4.6,6.0,[PUR,BLU],215,540)
    word(c,"FROG?",t,6.9,8.45,[GRN],250,480);word(c,"TOO BIG!",t,8.6,10.2,[RED,ORG],200,480)
    word(c,"DUCK?",t,11.1,12.4,[(.96,.68,.05)],250,480);word(c,"TOO BIG!",t,12.6,13.95,[RED,ORG],200,480);word(c,"Oops!",t,14.1,15.2,[(.96,.60,.10)],230,480)
    word(c,"Who is it?",t,16.1,18.85,R6,185,480);word(c,"MICE!",t,19.05,20.85,[PUR,(.95,.42,.60),BLU],270,480)
    word(c,"Sorry!",t,21.0,22.4,[BLU],220,480);word(c,"Let's share!",t,22.5,24.45,R6,170,480);word(c,"YUMMY!",t,25.5,29,R6,235,480)
def party_(t): return t>ON2
def star(c,x,y,r,col,a=1):
    if r<1:return
    c.new_path()
    for i in range(8): q=r if i%2==0 else r*.28;c.line_to(x+q*math.cos(i*PI/4),y+q*S(i*PI/4))
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def crunch(c,x,y,k,i):
    if k<.02:return
    c.save();c.translate(x,y);c.scale(k,k);c.rotate((-.18,.16,-.1)[i%3]);c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(92);w=c.text_extents("CRUNCH!")[4];c.new_path();c.move_to(-w/2,0);c.text_path("CRUNCH!");c.set_line_join(1);c.set_line_width(18);c.set_source_rgb(1,1,1);c.stroke_preserve();c.set_source_rgb(*(ORG,RED,PUR)[i%3]);c.fill();c.restore()
if __name__=="__main__": run.main(frame,A)
