import sys,random,math
A=sys.argv[:];sys.argv=["x"]
import run
from draw import *
from pizza import txt,rr,line,INK
rn=random.Random(2)
def circ(c,x,y,r,col): el(c,x,y,r,r,col)
def pz(c,pine=False):                                            # slice, tip down
    c.move_to(-88,-58);c.line_to(88,-58);c.line_to(0,104);c.close_path();c.set_line_join(1);c.set_line_width(14);c.set_source_rgb(.93,.63,.22);c.stroke_preserve();c.set_source_rgb(1,.82,.38);c.fill()
    rr(c,-106,-92,212,44,22);lin(c,-92,-48,(.95,.70,.38),(.76,.45,.18));c.fill()
    if pine:
        for x,y,r in((-42,-24,.2),(34,-14,-.4),(-6,28,.9),(6,-34,1.7)):
            c.save();c.translate(x,y);c.rotate(r);c.move_to(-22,12);c.line_to(-13,-13);c.line_to(13,-13);c.line_to(22,12);c.close_path();c.set_line_width(7);c.set_source_rgb(.93,.66,.05);c.stroke_preserve();c.set_source_rgb(1,.92,.25);c.fill();line(c,[(-5,-8),(-8,9)],3,(.93,.70,.10));line(c,[(6,-8),(9,9)],3,(.93,.70,.10));c.restore()
        for x,y in((-14,2),(26,14),(-48,4)): rr(c,x-10,y-8,20,16,4);c.set_source_rgb(.95,.50,.52);c.fill()
    else:
        for x,y in((-42,-20),(36,-22),(-2,32)): circ(c,x,y,21,(.62,.11,.08));circ(c,x,y,17,(.82,.22,.15))
        el(c,2,-22,14,7,(.25,.55,.2),1,.5)
def broc(c):
    c.move_to(-26,98);c.line_to(26,98);c.curve_to(22,50,40,30,62,8);c.line_to(-62,8);c.curve_to(-40,30,-22,50,-26,98);c.close_path();lin(c,0,98,(.62,.82,.36),(.46,.70,.28));c.fill()
    for x,y,r in((-58,-8,42),(58,-8,42),(-30,-46,46),(32,-48,46),(0,-14,48)): circ(c,x,y+5,r,(.13,.40,.16));circ(c,x,y,r,(.22,.56,.22));
    for i in range(26): a=i*2.4;q=8+3.1*i;circ(c,q*.95*math.cos(a),-26+q*.55*S(a),7,(.36,.70,.30))
def choc(c):
    c.save();c.rotate(.18);rr(c,-66,-96,132,192,10);c.set_source_rgb(.27,.13,.07);c.fill()
    for i in range(3):
        for j in range(4): rr(c,-60+41*i,-90+46*j,37,42,5);c.set_source_rgb(.43,.22,.12);c.fill();rr(c,-54+41*i,-84+46*j,25,30,4);c.set_source_rgb(.52,.28,.16);c.fill()
    rr(c,-72,14,144,90,8);c.set_source_rgb(.55,.30,.78);c.fill();c.move_to(-72,20);[c.line_to(-72+12*q,(6 if q%2 else 22)) for q in range(13)];c.line_to(72,40);c.line_to(-72,40);c.close_path();c.set_source_rgb(.86,.87,.93);c.fill();c.restore()
def fries(c):
    for i,(x,h,r) in enumerate(((-56,84,-.16),(-36,104,-.08),(-14,92,.0),(8,112,.03),(30,96,.09),(54,86,.17),(-46,66,-.05),(22,74,.02),(44,60,.1))):
        c.save();c.translate(x*.8,20);c.rotate(r);rr(c,-10,-h,20,h+20,4);c.set_source_rgb(*((1,.84,.35) if i<6 else (.98,.75,.25)));c.fill();line(c,[(-5,-h+8),(-5,0)],4,(1,.93,.60));c.restore()
    c.move_to(-74,-14);c.curve_to(-40,14,40,14,74,-14);c.line_to(56,100);c.line_to(-56,100);c.close_path();lin(c,-14,100,(.93,.22,.20),(.74,.10,.12));c.fill()
    for d in(-30,0,30): line(c,[(d*1.1,16),(d*.85,92)],9,(1,1,1),.85)
def ice(c):
    c.move_to(-48,6);c.line_to(48,6);c.line_to(0,106);c.close_path();c.set_line_join(1);c.set_line_width(8);c.set_source_rgb(.80,.52,.24);c.stroke_preserve();c.set_source_rgb(.93,.69,.38);c.fill()
    for a in((-34,8,14,76),(-8,8,24,54),(34,8,-14,76),(8,8,-24,54)): line(c,[a[:2],a[2:]],4,(.76,.48,.22))
    circ(c,-28,-14,40,(1,.62,.72));circ(c,28,-14,40,(.98,.94,.80));circ(c,0,-54,42,(.60,.36,.24))
    for x,y in((-40,-28),(14,-28),(-14,-70)): el(c,x,y,10,7,(1,1,1),.5,-.5)
    circ(c,4,-98,13,(.85,.10,.16))
def cookie(c):
    circ(c,3,8,92,(.55,.33,.15));circ(c,0,0,92,(.84,.60,.33));circ(c,-8,-10,74,(.90,.68,.41))
    for i in range(22): a=i*2.4;q=17*i**.5;el(c,q*math.cos(a),q*S(a),9,4,(.97,.84,.62),.9,a*2)
    for x,y,r in((-44,-30,.3),(18,-50,1.1),(48,2,-.4),(-10,8,.8),(-50,36,-.8),(24,48,.2),(-14,-66,0),(62,-36,.9)): el(c,x,y,15,10,(.22,.10,.16),1,r);el(c,x-3,y-3,6,2.5,(.46,.28,.36),1,r)
def burger(c):
    rr(c,-88,54,176,42,20);c.set_source_rgb(.86,.55,.24);c.fill();rr(c,-94,26,188,36,17);c.set_source_rgb(.36,.18,.10);c.fill()
    c.move_to(-94,18);c.line_to(94,18);c.line_to(66,34);c.line_to(40,52);c.line_to(16,34);c.line_to(-94,32);c.close_path();c.set_source_rgb(1,.78,.18);c.fill()
    for i in range(8): circ(c,-84+24*i,10,16,(.42,.74,.28))
    rr(c,-84,-14,168,20,9);c.set_source_rgb(.88,.20,.16);c.fill()
    c.move_to(-92,-12);c.curve_to(-92,-116,92,-116,92,-12);c.close_path();lin(c,-96,-10,(.95,.68,.34),(.80,.48,.19));c.fill()
    for x,y,r in((-46,-46,.4),(-14,-68,-.3),(22,-66,.5),(50,-42,-.5),(4,-38,.2),(-28,-26,0),(34,-24,.6)): el(c,x,y,8,5,(1,.93,.74),1,r)
IT=[(pz,"F","Basically wet bread."),(broc,"S","Elite. Flawless."),(choc,"D","Brown sadness."),(fries,"C","Soggy potato sticks."),(lambda c:pz(c,True),"S","The only real pizza."),(ice,"F","Too cold."),(cookie,"S","Better than chocolate chip."),(burger,"D","A messy sandwich.")]
NAME=["PIZZA","BROCCOLI","CHOCOLATE","FRIES","PINEAPPLE PIZZA","ICE CREAM","RAISIN COOKIES","BURGER"]
DUR=[3.5]+[2.25]*7;ST=[.15];[ST.append(ST[-1]+d) for d in DUR];END=ST[-1]
TI="SABCDF";TC=dict(S=(1,.45,.45),A=(1,.70,.42),B=(1,.86,.42),C=(.62,.90,.45),D=(.42,.78,1),F=(.72,.58,1))
Y0,RH,X0,X1=690,124,56,930
ry=lambda k:Y0+RH*TI.index(k)+RH/2
SLOT=[];cnt={}
for f,k,s in IT: SLOT.append((X0+190+132*cnt.get(k,0),ry(k)));cnt[k]=cnt.get(k,0)+1
MV=[(1.45,3.05)]+[(1.15,1.5)]*7                                  # start / landing of the move
FO=(500,372)
def pop(t,a,b): return back(P(t,a,a+.2))*(1-sm(P(t,b-.12,b)))
def pos(i,u):
    x,y=SLOT[i]
    if i==0:                                                    # fake-out: hovers over S, thinks, drops to F
        sx,sy=X0+190,ry("S")
        if u<.45: q=sm(P(u,0,.45));return lerp(FO[0],sx,q),lerp(FO[1],sy-8,q),lerp(1.35,.62,q)
        if u<1.3: return sx+7*S(u*40)*(u>1.0),sy-8,.62
        q=P(u,1.3,1.6)**2;return sx,lerp(sy-8,y,q),lerp(.62,.52,q)
    q=P(u,0,.35)**1.6;return lerp(FO[0],x,q),lerp(FO[1],y,q)-90*S(PI*q),lerp(1.35,.52,q)
def frame(c,t):
    c.save();lin(c,0,H,(.12,.12,.19),(.05,.05,.09));c.paint()
    for i in range(14):
        for j in range(25): el(c,40+80*i+(40 if j%2 else 0),30+80*j+(t*14)%160-80,3,3,(1,1,1),.05)
    sh=0
    for i in range(8):
        d=t-ST[i]-MV[i][1]
        if 0<=d<.35: sh=(20 if IT[i][1] in"DF" else 9)*(1-d/.35)
    c.translate(sh*S(t*88),sh*S(t*73))
    txt(c,"RANKING FOOD CORRECTLY",493,186,62,(1,1,1))
    for k in TI:
        y=ry(k)-RH/2;fl=0
        for i in range(8):
            d=t-ST[i]-MV[i][1]
            if IT[i][1]==k and 0<=d<.5: fl=1-d/.5
        rr(c,X0,y+4,X1-X0,RH-8,14);c.set_source_rgb(*mix((.19,.19,.27),TC[k],.75*fl));c.fill()
        rr(c,X0,y+4,120,RH-8,14);c.set_source_rgb(*TC[k]);c.fill();txt(c,k,X0+60,y+RH/2,74,INK,sw=0)
    for i,(f,k,s) in enumerate(IT):
        u=t-ST[i]
        if u<0: continue
        m0,m1=MV[i]
        if u<m0: a=back(P(u,-.12 if i==0 else 0,.22));x,y=FO;z=1.35*a*(1+.03*S(t*9));r=.05*S(t*5)
        elif u<m1: x,y,z=pos(i,u-m0);r=0
        else: x,y=SLOT[i];z=.52*(1+squash(u,m1,.35));r=0
        if u<m0+.1:
            g=C.RadialGradient(x,y,10,x,y,230);g.add_color_stop_rgba(0,1,.9,.6,.28);g.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(g);c.arc(x,y,230,0,2*PI);c.fill()
        if z>.01: c.save();c.translate(x,y);c.rotate(r);c.scale(z,z);el(c,6,104,80,12,(0,0,0),.25);f(c);c.restore()
        e=DUR[i]
        if u<m0+.12: txt(c,NAME[i],493,560,58,(1,1,1),k=pop(u,.05,m0+.12))
        elif i==0 and u<m1: txt(c,"Hmm...",493,440,96,(1,1,1),k=pop(u,m0+.35,m1))
        if u<e and u>=(m0+.12 if i else m1): txt(c,k+" TIER",493,350,104,TC[k],k=pop(u,m0+.12 if i else m1,e));txt(c,s,493,490,74,(1,1,1),k=pop(u,(m0+.12 if i else m1)+.08,e))
    if t>END: 
        txt(c,"This list is final.",493,350,98,(1,.80,.10),k=pop(t,END,99));txt(c,"I will not be taking questions.",493,490,58,k=pop(t,END+.8,99))
    c.restore()
if __name__=="__main__": run.main(frame,A)
