# Episode 19: the garbage truck swallowed Duck's toy Bunny. Reusable: gtruck() (garbage truck: bin lift, hopper, tipping body, rear gate), wbin() (sorting bin with lid and picture),
# bunny() (plush rabbit, dirty 0-1), peel(), bottle(), carton(), socks(), tub19() (bath tub), street19() (morning street).
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,wheel,at,helmet
from ep7 import house
SKY=(.16,.60,1);PINK=(1,.56,.72);INK=(.16,.12,.25);TEAL=(.16,.72,.68);SUNY=(1,.78,.18);R6=[RED,ORG,(.95,.72,.05),GRN,BLU,PUR]
SHD=D.shadow;NONE=lambda *a:None;G=1490;K=.95;BAR=5/3;DUR=16*BAR
BRN=(.80,.60,.38);FOODC=(.30,.72,.34);GLASC=(.98,.70,.10);PAPC=(.20,.55,.95)
_el=D.el
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
def poly(c,pts,col,w=0):
    c.new_path();[c.line_to(*p) for p in pts];c.close_path();c.set_line_join(1)
    if w:c.set_line_width(w);c.set_source_rgb(*col);c.stroke_preserve()
    c.set_source_rgb(*col);c.fill()
# ---- things
def bunny(c,x,y,k,t,dirty=0,rot=0,wig=0,peelhat=0):           # plush rabbit, origin = bottom
    def f():
        c.translate(0,-100);c.rotate(rot);c.translate(0,100)
        for d in(-1,1):
            a=d*(.20+.10*S(t*5+d)+.25*wig*S(t*16+d));c.save();c.translate(d*26,-165);c.rotate(a);ball(c,0,-62,22,70,PINK);el(c,0,-58,11,50,(1,.84,.88));c.restore()
        for d in(-1,1): ball(c,d*34,-14,30,18,PINK)
        for d in(-1,1): ball(c,d*56,-72,15,32,PINK,-d*(.7+.5*wig*S(t*14)))
        ball(c,0,-58,52,54,PINK);el(c,0,-50,32,35,(1,.88,.90))
        ball(c,0,-138,64,52,PINK)
        line(c,[(0,-84),(0,-20)],3,(.95,.62,.70));[line(c,[(-6,-76+15*i),(6,-76+15*i)],3,(.95,.62,.70)) for i in range(4)]
        for d in(-1,1): el(c,d*25,-144,10,11,INK);el(c,d*25-3,-148,3.5,4,(1,1,1));el(c,d*42,-124,11,7,(1,.38,.5),.5)
        el(c,0,-130,8,6,(.90,.30,.42));c.set_line_width(4);c.set_line_cap(1);c.set_source_rgb(*INK)
        for d in(-1,1): c.new_path();c.arc(d*8,-122,8,.1,PI-.1);c.stroke()
        if dirty>0:
            for a,b,r,s in((-40,-160,15,10),(30,-72,18,12),(-24,-40,13,10),(48,-118,10,9),(-46,-72,9,8),(8,-176,12,7)): el(c,a,b,r,s,(.50,.52,.28),.75*dirty,.4)
            if peelhat: c.save();c.translate(0,-180);c.scale(.62,.62);peel(c);c.restore()
    at(c,x,y,k,f)
def peel(c):                                            # banana peel, origin = middle
    for a in(-1.25,-.35,.55,1.35):
        c.save();c.rotate(a*.8);c.new_path();c.move_to(-16,-30);c.curve_to(-30,20,-26,55,0,82);c.curve_to(26,55,30,20,16,-30);c.close_path();c.set_source_rgb(*((1,.84,.22) if a in(-1.25,.55) else (1,.90,.48)));c.fill();c.restore()
    poly(c,[(-15,-26),(-9,-62),(9,-62),(15,-26)],(1,.84,.22),6);line(c,[(0,-62),(3,-76)],13,(.55,.40,.20))
def bottle(c):
    rr(c,-26,-50,52,110,18);c.set_source_rgba(.25,.72,.50,.95);c.fill();rr(c,-11,-96,22,56,8);c.set_source_rgb(.25,.72,.50);c.fill();rr(c,-15,-102,30,16,6);c.set_source_rgb(.18,.55,.40);c.fill()
    rr(c,-26,-16,52,44,4);c.set_source_rgb(1,.97,.88);c.fill();el(c,0,6,12,12,ORG);line(c,[(-15,-34),(-15,-24)],7,(.80,1,.90));line(c,[(-15,38),(-15,46)],7,(.80,1,.90))
def carton(c):
    box(c,-56,-42,112,90,6,BRN);poly(c,[(-56,-42),(-82,-74),(-20,-66),(-4,-42)],lt(BRN,.25));poly(c,[(56,-42),(82,-74),(20,-66),(4,-42)],lt(BRN,.15));c.rectangle(-11,-42,22,90);c.set_source_rgb(*lt(BRN,.5));c.fill()
    for q in(-34,34): line(c,[(q,30),(q,6)],5,dk(BRN,.3));line(c,[(q-8,14),(q,5),(q+8,14)],5,dk(BRN,.3))
def sock1(c,h=120,foot=1,plain=0):                              # standing sock, opening at the bottom (0,0)
    c.new_path();c.move_to(0,0);c.line_to(0,-h);c.set_line_cap(1);c.set_line_join(1)
    if foot: c.curve_to(0,-h-20,16,-h-22,34,-h-14)
    c.set_line_width(42);c.set_source_rgb(*PINK);c.stroke()
    if plain: line(c,[(0,0),(0,-h+4)],20,(1,.84,.88));return
    rr(c,-25,-16,50,26,9);c.set_source_rgb(1,.86,.90);c.fill()
    for i in range(2): line(c,[(-18,-44-30*i),(18,-44-30*i)],9,(1,.84,.88),0)
def socks(c,t,sp=27,foot=1,plain=0):
    for d in(-1,1): c.save();c.translate(d*sp,0);c.rotate(d*.15+.10*S(t*9+d));c.scale(d,1);sock1(c,110,foot,plain);c.restore()
def icon(c,kind):
    if kind=="FOOD": c.save();c.scale(.52,.52);c.translate(0,-4);peel(c);c.restore()
    elif kind=="GLASS": c.save();c.scale(.52,.52);c.translate(0,20);bottle(c);c.restore()
    elif kind=="PAPER": c.save();c.scale(.50,.50);c.translate(0,10);carton(c);c.restore()
    else: el(c,0,0,18,18,(1,1,1))
def wbin(c,x,y,k,col,kind,lid=0,sq=0,rot=0,wob=0):        # origin = bottom middle, lid opens 0-1
    def f():
        c.scale(1+sq,1-sq)
        c.save();c.translate(64,-206);c.rotate(1.9*lid+.06*wob);c.translate(-64,206);rr(c,-76,-226,150,26,13);c.set_source_rgb(*dk(col,.18));c.fill();rr(c,-26,-240,52,18,9);c.fill();c.restore()
        if lid>.05: el(c,0,-202,64,11,dk(col,.62))
        c.new_path();c.move_to(-68,-204);c.line_to(68,-204);c.line_to(55,-14);c.line_to(-55,-14);c.close_path();c.set_line_join(1);c.set_line_width(12);lin(c,-204,0,lt(col,.22),dk(col,.06));c.stroke_preserve();c.fill()
        el(c,0,-122,49,49,(1,1,1));c.save();c.translate(0,-122);icon(c,kind);c.restore()
        if kind: 
            c.select_font_face(FONT,0,1);c.set_font_size(34);w=c.text_extents(kind)[4];c.move_to(-w/2,-34);c.set_source_rgb(1,1,1);c.show_text(kind)
        for d in(-1,1): el(c,d*44,-10,16,16,INK);el(c,d*44,-10,6,6,(.8,.82,.9))
    at(c,x,y,k,f,rot)
def fish(c):                                            # fish bone
    line(c,[(-40,0),(30,0)],7,(.93,.95,.98));[line(c,[(q,-16),(q,16)],6,(.93,.95,.98)) for q in(-16,0,16)];poly(c,[(-38,0),(-58,-16),(-58,16)],(.93,.95,.98),5);el(c,42,0,19,16,(.93,.95,.98));el(c,46,-3,4,4,INK)
# ---- the truck, origin = ground middle, local units
PV=(-230,-130)
def b2l(x,y,tip):                                       # body point -> truck point
    a=-tip;dx,dy=x-PV[0],y-PV[1];return PV[0]+dx*math.cos(a)-dy*S(a),PV[1]+dx*S(a)+dy*math.cos(a)
def gtruck(c,x,t,mv=0,tip=0,gate=0,flap=0,inside=None,mouthful=None,cab=None,shake=0,rot=0,glow=0):
    c.save();c.translate(x,G);c.scale(K,K)
    el(c,10,4,400,24,(.12,.12,.28),.28);c.rotate(rot);c.translate(shake*7*S(t*55),shake*4*S(t*47))
    box(c,-345,-136,735,54,16,(.34,.36,.48))
    if tip>.03: p=b2l(70,-150,tip);line(c,[(95,-120),p],26,(.62,.66,.76));line(c,[(95,-120),p],12,(.90,.93,.98))
    c.save();c.translate(*PV);c.rotate(-tip);c.translate(-PV[0],-PV[1])
    def hop_back(): poly(c,[(-346,-318),(-330,-392),(-222,-500),(-196,-470),(-196,-200),(-330,-200)],(.20,.24,.32),8)
    def hop_front():
        c.new_path();c.move_to(-196,-466);c.line_to(-196,-134);c.line_to(-325,-134);c.curve_to(-345,-180,-352,-250,-346,-318);c.curve_to(-300,-322,-240,-360,-196,-466);c.close_path();c.set_line_join(1);lin(c,-470,-134,lt(SUNY,.15),dk(SUNY,.08));c.fill()
        for i in range(3): line(c,[(-322+30*i,-165),(-300+30*i,-195)],11,(1,1,1))
        line(c,[(-346,-318),(-322,-322)],14,dk(SUNY,.25));el(c,-328,-232,10,15,RED)
        if flap>0:
            c.save();c.translate(-204,-474);c.rotate(-1.25*(1-flap));c.translate(204,474);poly(c,[(-204,-478),(-350,-330)],dk(TEAL,.15),22);c.restore()
    if gate<=.01:
        hop_back()
        if mouthful: mouthful()
        hop_front()
    else:
        el(c,-200,-300,34,160,(.20,.24,.32))
    # container
    rr(c,-200,-484,345,354,46);lin(c,-484,-130,lt(TEAL,.28),dk(TEAL,.10));c.fill()
    for i in range(4): rr(c,-172+82*i,-458,15,306,7);c.set_source_rgba(1,1,1,.20);c.fill()
    rr(c,-200,-206,345,34,4);c.set_source_rgb(*SUNY);c.fill()
    el(c,-28,-335,88,88,(1,1,1));c.save();c.translate(-28,-335)         # three leaves in a ring
    for i in range(3):
        c.save();c.rotate(i*2*PI/3+.3);c.new_path();c.move_to(-34,-34);c.curve_to(-20,-76,26,-74,44,-38);c.curve_to(18,-26,-12,-22,-34,-34);c.close_path();c.set_source_rgb(*(GRN,(.20,.66,.42),(.52,.80,.30))[i]);c.fill();line(c,[(-22,-38),(26,-46)],5,(1,1,1));c.restore()
    c.restore()
    if gate>.01:
        el(c,-198,-300,26,150,(.20,.24,.32))
        for i,(yy,r,col) in enumerate(((-190,24,BRN),(-226,20,(.62,.80,.95)),(-176,16,YEL))): el(c,-204,yy,r*.8,r,col)
        c.save();c.translate(-198,-474);c.rotate(1.15*gate);c.translate(198,474);hop_front();c.restore()
        c.save();c.new_path();c.rectangle(-520,-800,322,700);c.clip()
        if inside: inside()
        c.restore()
    c.restore()
    # cab
    c.new_path();c.move_to(168,-120);c.line_to(168,-405);c.curve_to(168,-432,185,-440,205,-440);c.line_to(292,-440);c.curve_to(338,-440,352,-385,372,-290);c.curve_to(398,-280,402,-255,402,-225);c.line_to(402,-120);c.close_path();lin(c,-440,-120,lt(ORG,.30),dk(ORG,.04));c.fill()
    def pth(): c.new_path();c.move_to(188,-250);c.line_to(188,-412);c.line_to(282,-412);c.curve_to(316,-412,328,-360,344,-250);c.close_path()
    pth();c.set_source_rgb(.72,.92,1);c.fill_preserve();c.save();c.clip()
    if cab: D.shadow=NONE;cab();D.shadow=SHD
    c.restore();pth();c.set_line_join(1);c.set_line_width(10);c.set_source_rgb(1,1,1);c.stroke()
    rr(c,200,-214,50,12,6);c.set_source_rgb(1,1,1);c.fill();el(c,384,-216,19,24,(1,.95,.60));box(c,356,-150,62,34,14,(.34,.36,.48))
    g=.5+.5*S(t*4.2);el(c,232,-452,46,34,(1,.75,.2),.30*g*glow);rr(c,210,-470,46,34,15);c.set_source_rgb(*mix((.95,.55,.10),(1,.88,.45),g*glow));c.fill()
    for q in(-215,-85,278):
        c.new_path();c.arc(q,-74,84,PI,2*PI);c.close_path();c.set_source_rgb(.24,.26,.36);c.fill()
        wheel(c,q,-68,68,mv/68);el(c,q,-68,14,14,SUNY)
    c.restore()
def t2w(tx,p): return tx+p[0]*K,G+p[1]*K
# ---- street
def street19(c,t):
    lin(c,0,1300,(.38,.74,1),(1,.93,.80));c.paint()
    c.save();c.translate(170,720);c.rotate(t*.3)
    for i in range(10): c.rotate(PI/5);line(c,[(0,-100),(0,-126-7*S(t*4+i))],17,YEL)
    c.restore();ball(c,170,720,82,82,YEL)
    for x,y,s,v in((210,150,.9,10),(700,110,.8,8),(930,600,.8,11),(500,690,.6,9)): cloud(c,(x+v*t+200)%(W+400)-200,y,s,1)
    lin(c,1020,1400,(.66,.88,.58),(.48,.77,.46));hill(c,[1090,1030,1110,1040,1090],0);c.fill()
    for i,x in enumerate((-40,205,455,700,930)): house(c,i+2,x,1345)
    lin(c,1310,1420,(.52,.82,.46),(.42,.74,.40));c.rectangle(0,1335,W,80);c.fill()
    for i in range(15): x=i*78-10;rr(c,x,1290,24,92,9);c.set_source_rgb(1,1,1);c.fill()
    for y in(1312,1346): c.rectangle(0,y,W,13);c.set_source_rgb(1,1,1);c.fill()
    for i in range(7): D.flower(c,40+i*168,1400,1,t,i) if t else None
    lin(c,1395,1530,(.92,.90,.90),(.84,.82,.86));c.rectangle(0,1395,W,40);c.fill()
    lin(c,1430,1600,(.58,.61,.72),(.50,.54,.66));c.rectangle(0,1432,W,140);c.fill()
    for i in range(8): rr(c,i*160-30,1536,86,11,5);c.set_source_rgb(1,.94,.70);c.fill()
    lin(c,1570,1920,(.95,.90,.84),(.86,.79,.76));c.rectangle(0,1570,W,360);c.fill();c.rectangle(0,1570,W,14);c.set_source_rgb(1,.98,.94);c.fill()
    for i in range(3): line(c,[(-10,1680+i*92),(W+10,1680+i*92)],4,(.84,.77,.73))
    for i in range(3):
        for j in range(6): x=j*210+(105 if i%2 else 0);line(c,[(x,1590+i*92 if i else 1586),(x,1680+i*92)],4,(.84,.77,.73))
def stink(c,x,y,t,k):
    if k<=0:return
    for i in range(4):
        u=(t*.6+i*.25)%1;xx=x-75+50*i;yy=y-90*u;c.new_path();c.move_to(xx,yy);c.curve_to(xx+22,yy-22,xx-22,yy-44,xx,yy-66);c.set_line_width(11);c.set_line_cap(1);c.set_source_rgba(.50,.74,.25,.85*k*S(PI*u));c.stroke()
def tub19(c,x,y,t,front=0,foam=1):
    if not front: el(c,x,y+4,190,22,(.1,.15,.3),.2);el(c,x,y-150,168,30,(.45,.78,.97));return
    c.new_path();c.move_to(x-172,y-152);c.curve_to(x-165,y-20,x-120,y,x-90,y);c.line_to(x+90,y);c.curve_to(x+120,y,x+165,y-20,x+172,y-152);c.curve_to(x+80,y-122,x-80,y-122,x-172,y-152);c.close_path();lin(c,y-152,y,lt(PUR,.45),PUR);c.fill()
    for i in range(3): el(c,x-85+85*i,y-66,20,20,(1,1,1),.75)
    for i in range(11):
        a=PI*i/10;el(c,x+170*math.cos(a),y-152+26*S(a)+4*S(t*6+i),(30+7*S(i*2.3))*foam,(27+6*S(i*1.7))*foam,(1,1,1))
def bubble(c,x,y,r):
    el(c,x,y,r,r,(.85,.96,1),.40);c.new_path();c.arc(x,y,r,0,2*PI);c.set_line_width(4);c.set_source_rgba(1,1,1,.95);c.stroke();el(c,x-r*.35,y-r*.38,r*.22,r*.15,(1,1,1),.95,-.6)
def heart(c,x,y,s,a=1):
    c.new_path();c.move_to(x,y+s);c.curve_to(x-1.5*s,y,x-.9*s,y-1.1*s,x,y-.3*s);c.curve_to(x+.9*s,y-1.1*s,x+1.5*s,y,x,y+s);c.close_path();c.set_source_rgba(1,.35,.5,a);c.fill()
def puff(c,x,y,d):                                       # burp cloud
    if not 0<=d<1.1:return
    for i in range(16):
        a=PI+(-.75+1.5*((i*7)%16)/15);v=230+(i*53)%260;q=1-(1-P(d,0,.9))**2;r=(36+(i*31)%40)*(.4+q)*(1-P(d,.6,1.1));el(c,x+v*q*math.cos(a),y+v*q*S(a)*.8-90*q,r,r,((.80,.92,.55),(.90,.97,.72),(.72,.86,.48))[i%3],.9)
rn=random.Random(19);CF=[(rn.uniform(0,W),rn.uniform(-900,-20),rn.uniform(380,620),rn.choice(R6),rn.uniform(0,6),rn.uniform(11,18)) for _ in range(60)]
# ---- time line
T_IN=1.25;T_BAN,T_BOT,T_BOX,T_EAR,T_SOCK=5*BAR,6*BAR,7*BAR,8*BAR,14.55;T_RUM=10*BAR;T_BURP=17.75;T_CATCH=19.3;T_DUNK=21.75;T_CLEAN=14*BAR
SL=dict(FOOD=(405,1665),GLASS=(250,1685),PAPER=(95,1665))
ITEMS=[("FOOD",T_BAN,peel),("GLASS",T_BOT,bottle),("PAPER",T_BOX,carton)]
TX0=690
def TX(t):
    if t<4.0: return TX0+1100*P(t,2.45,3.5)**2
    return lerp(TX0+1000,TX0,1-(1-P(t,4.0,5.55))**1.7)
def frame(c,t):
    D.shadow=SHD;c.save()
    z=1+.07*sm(P(t,T_EAR,T_EAR+.5))*(1-sm(P(t,T_SOCK,T_SOCK+.4)))+.06*sm(P(t,T_RUM,T_RUM+.9))*(1-sm(P(t,T_BURP,T_BURP+.3)))
    c.translate(500,1300);c.scale(z,z);c.translate(-500,-1300)
    street19(c,t);tx=TX(t);mv=tx-TX0
    tip=.50*sm(P(t,4.15*BAR,4.15*BAR+.8))*(1-sm(P(t,19.6,20.6)));gate=sm(P(t,7.55,8.1))*(1-sm(P(t,19.2,19.8)))
    sh=max(P(t,T_RUM,T_BURP)*(t<T_BURP),(1-P(t,1.35,1.9))*(t>1.35)*.9)
    rot=.03*S(PI*P(t,2.45,3.0))*-1+.035*math.exp(-5*max(0,t-5.5))*S(14*(t-5.5))*(t>5.5)
    # first bin on the lift (truck units)
    lift=sm(P(t,-.45,.45))*(1-sm(P(t,1.95,2.4)));turn=sm(P(t,.45,1.05))*(1-sm(P(t,1.5,2.05)))
    bx,by=-428,-150*lift;pv=(-352,-345);ang=2.25*turn
    def binpt(x,y):
        dx,dy=bx+x-pv[0],by+y-pv[1];return pv[0]+dx*math.cos(ang)-dy*S(ang),pv[1]+dx*S(ang)+dy*math.cos(ang)
    def mouthful():
        for i,(fn,a) in enumerate(((fish,.80),(peel,.92),(peel,1.02))):
            u=P(t,a,a+.42)
            if 0<u<1: at(c,lerp(-385,-262,u),lerp(-520,-250,u)-4*70*u*(1-u),.55,lambda:fn(c),u*5+i)
        u=P(t,.68,T_IN)
        if 0<u<1:
            x0,y0=-395,-560;bunny(c,lerp(x0,-262,u),lerp(y0,-215,u)-4*190*u*(1-u),.78,t,0,6.0*sm(u),1)
    def cab():
        a=t<5.75
        look=(-.9,0) if 1.3<t<2.4 or 3.9<t<8 else(0,0)
        if t>3.45 or t<2.0 or 1:
            m="open" if t<1.3 or 2.4<t<3.3 else("o" if t<5.7 else "joy" if t>T_CATCH else "smile")
            def dr(n,x,k):
                def f():
                    if n: plip(c,0,0,0,SKY,t,0,look,m,.4);helmet(c,0,SUNY)
                    else: berry(c,0,0,6*abs(S(t*6)),t,0,"open" if m in("joy","open") else m);c.translate(0,-6*abs(S(t*6)));helmet(c,0,SUNY,74,-242,-168)
                at(c,x,-232,k,f)
            if a: dr(0,226,.46);dr(1,296,.42)
            else: dr(0,266,.58)
    def inside():
        if T_EAR<=t<T_SOCK:                                # two pink ears
            k=back(P(t,T_EAR,T_EAR+.3));c.save();c.translate(-172,-285);c.rotate(-.95);c.scale(1.45,1.45);c.translate(0,110*(1-k)+5*S(t*12));socks(c,t,27,0,1);c.restore()
    if t<2.45:                                            # bin behind the near side of the hopper
        pass
    gtruck(c,tx,t,mv,tip,gate,sm(P(t,1.42,1.67)) if t<7 else 1,inside,mouthful,cab,sh,rot,1 if t>1 else .5)
    # lifted bin in front
    if t<2.45:
        c.save();c.translate(tx,G);c.scale(K,K);line(c,[(-340,-250),(-352,-345)],20,(.34,.36,.48))
        c.save();c.translate(*pv);c.rotate(ang);c.translate(-pv[0],-pv[1]);line(c,[(-352,-345),(bx+72,by-150)],16,(.55,.58,.70));wbin(c,bx,by,1,FOODC,"FOOD",sm(P(t,.55,.8))*(1-P(t,1.5,1.7)) ,0)
        if t<=.68: bunny(c,bx+2,by-232+6*S(t*14),.78,t,0,-ang*.6+.1*S(t*9),.5)
        c.restore();c.restore()
    # bins
    out=sm(P(t,20.3,20.95));b0=t2w(TX0,(-428,0))
    for i,(kind,col) in enumerate((("PAPER",PAPC),("GLASS",GLASC),("FOOD",FOODC))):
        x,y=SL[kind];ty=dict(FOOD=T_BAN,GLASS=T_BOT,PAPER=T_BOX)[kind];land=ty+.85
        if kind=="FOOD":
            if t<2.45:continue
            u=P(t,5.2,5.75);x=lerp(b0[0],x,u);y=lerp(b0[1],y,u)-4*120*u*(1-u)
        else: 
            if t<4.9:continue
            x=lerp(x-520,x,back(P(t,5.0+.12*i,5.9+.12*i)))
        x-=620*out
        lid=sm(P(t,ty-.25,ty+.1))*(1-sm(P(t,land+.05,land+.2)));h=jump(t,T_CLEAN,.1,0)
        wbin(c,x,y-h,1,col,kind,lid,squash(t,land,.18)+(squash(t,5.75,.15) if kind=="FOOD" else 0),.03*S(t*20)*(out>0 and out<1))
    # flying items go into the bins (clipped at the rim)
    ox,oy=t2w(TX0,b2l(-215,-300,.5))
    for kind,T,fn in ITEMS:
        u=P(t,T,T+.85)
        if 0<u<1:
            x1,y1=SL[kind];hh={"FOOD":430,"GLASS":480,"PAPER":520}[kind];x=lerp(ox,x1,u);y=lerp(oy,y1-120,u)-4*hh*u*(1-u)
            c.save();c.rectangle(-200,-300,1600,y1-203+300 if u>.6 else 2400);c.clip();at(c,x,y,1.15,lambda:fn(c),(1-u)*-7);c.restore()
    # ---- friends in front
    wow=T_BURP<t<T_CATCH;stk=sm(P(t,19.9,20.3))*(1-sm(P(t,21.6,21.9)));fin=t>T_CLEAN
    def bob(ph): return 58*abs(S(PI*(t-T_CLEAN)/(BAR/4)/1+ph)) if fin and t<26.2 else 0
    fx,fy=590,1690;hop=0                                    # frog
    if t>4.95:
        u=P(t,5.0,6.1);fxx=lerp(-380,fx,sm(u));hop=70*abs(S(PI*u*3)) if u<1 else 0
        if T_BAN<t<T_EAR: hop+=sum(jump(t,T+.95,.35,45) for _,T,_ in ITEMS)
        if 15.15<t<T_RUM: hop=95*abs(S(PI*(t-15.15)/(BAR/3)))
        if fin: hop=bob(.5)
        m="open" if 6<t<8 or t>15.15 and t<T_RUM or wow or fin else "smile"
        if T_RUM<t<T_BURP: m="smile"
        back_=stk*26;fxx-=0
        D.shadow=SHD;frog(c,fxx-back_*(-1),fy,hop,t,squash(t,15.15,.22),m,.5 if hop>25 else 0)
        if 15.15<=t<T_RUM+3.9:                              # socks on his eyes, like rabbit ears
            sq=squash(t,15.15,.22)
            if t<T_BURP+.25:
                for d in(-1,1): at(c,fxx+d*48,fy-hop-158*(1-sq),.95,lambda:(c.scale(d,1),c.rotate(.14+.13*S(t*11)),sock1(c,105)))
            else:                                          # the burp blows them off
                v=t-T_BURP-.25
                for d in(-1,1):
                    yy=fy-158-520*v+900*v*v
                    if yy<1750: at(c,fxx+d*48+d*90*v+120*v,yy,.95,lambda:sock1(c,105),d*4*v)
    dx,dy=775,1700                                       # duck
    if t<5.0: dx,dy=120,1700
    u=P(t,4.15,5.2);dx=lerp(120,775,sm(u)) if t<5.2 else 775;walking=0<u<1
    hopd=(18*abs(S(t*12)) if walking else 0);fl=0;q=0
    if T_IN<t<2.3 or 3.0<t<4.1: hopd=75*abs(S(PI*(t-T_IN)/.42));fl=.7*abs(S(t*15));q=abs(S(t*9))
    if t<T_IN: q=abs(S(t*9));fl=.5*abs(S(t*14))
    if wow: hopd=35*abs(S(PI*(t-T_BURP)/.4));fl=.7*abs(S(t*15));q=.6
    for _,T,_ in ITEMS: q=max(q,S(PI*P(t,T+.95,T+1.3)))
    if fin: hopd=bob(0);q=.7*abs(S(t*6));fl=0
    if T_EAR+.2<t<T_SOCK: q=.5;hopd=14*abs(S(t*9))
    mir=-1 if t<5.2 and not u>=1 else 1
    ds=1.0+.12*(t<4.2)-.12*sm(u)*0
    sqd=squash(t,T_CATCH,.25)+squash(t,T_CLEAN+.62,.2)
    lean=.10*stk
    at(c,dx,dy,1.05,lambda:(c.scale(mir,1),duck(c,0,0,hopd,t,sqd,q,lean,fl)))
    # Plip gets out of the cab
    if t>5.75:
        u=P(t,5.75,6.35);px,py=lerp(t2w(TX0,(300,0))[0],970,u),lerp(1420,1690,u);h=4*150*u*(1-u);k=lerp(.5,.86,u)
        look=(-.8,-.2);m="smile";arms=.3+.1*S(t*4);sq=squash(t,6.35,.2)
        if T_EAR<t<T_SOCK+.5: m="o";look=(-.9,-.4)
        if 15.15<t<T_RUM: m="joy"
        if T_RUM<t<T_BURP: m="o"
        if wow: m="open";look=(-.5,-1);arms=1.9
        if stk>0: m="o";arms=.1
        if fin: h=bob(.25);m="joy";arms=1.9+.3*S(t*12)
        elif t>21.9: m="joy"
        if 6.7<t<7.9: arms=1.2+.5*S(t*9)
        def pf(): plip(c,0,0,h/k,SKY,t,sq,look,m,arms,.06*S(t*3)+.10*stk);c.translate(0,-h/k-150);c.rotate(.06*S(t*3)+.10*stk);c.translate(0,150);helmet(c,sq,SUNY)
        at(c,px,py,k,pf)
    # flying socks
    u=P(t,T_SOCK,15.15)
    if 0<u<1: at(c,lerp(ox,fx,u),lerp(oy,fy-158,u)-4*260*u*(1-u),.98,lambda:socks(c,t,40),2*PI*sm(u))
    puff(c,ox,oy,t-T_BURP)
    for i in range(7):                                     # things blown out with Bunny, land off screen
        d=t-T_BURP-.03*i
        if 0<d<1.6:
            fn=(peel,fish,bottle,carton,fish,peel,carton)[i];xx=ox-(520+130*(i%3))*d*(1 if i%2 else .55);yy=oy-(900+90*i)*d+1150*d*d
            if yy<2000: at(c,xx,yy,.62,lambda:fn(c),d*(5+i))
    # Bunny: flight, hug, bath, hug
    hx,hy=dx+72,dy-40
    def hold(d,ph=0): bunny(c,hx,hy-hopd*1.05,.92,t,d,.10*S(t*5),.6 if fin else .1,d>0);at(c,dx,dy,1.05,lambda:el(c,58,-66-hopd,42,24,dk(YEL,.12),1,-.35))
    if T_BURP<=t<T_CATCH:
        u=P(t,T_BURP,T_CATCH);uu=u;x=lerp(ox,hx,sm(u));y=lerp(oy,hy,u)-4*560*uu*(1-uu);bunny(c,x,y,.55+.45*S(PI*min(1,u*1.0))+.37*u,t,1,-4*PI*sm(u),1,1)
    elif T_CATCH<=t<21.3: hold(1)
    TUB=(265,1700);tk=sm(P(t,20.75,21.3));tbx=lerp(-260,TUB[0],tk)-0;TO=sm(P(t,26.2,27))*0
    if t>20.7:
        tub19(c,tbx,1700,t)
        inb=T_DUNK<=t<T_CLEAN
        if 21.3<=t<T_DUNK: u=P(t,21.3,T_DUNK);bunny(c,lerp(hx,TUB[0],u),lerp(hy,1610,u)-4*190*u*(1-u),.85,t,1,-2*PI*sm(u),1,1)
        if inb: bunny(c,TUB[0]+18*S(t*12),1612+12*S(t*17),.95,t,1-P(t,T_DUNK+.2,T_CLEAN-.3),.16*S(t*12),1)
        tub19(c,tbx,1700,t,1,1)
        if inb:
            for i in range(5): el(c,TUB[0]-60+30*i+8*S(t*9+i),1478+14*S(t*13+i*2)+(60 if i in(0,4) else 0)+50,24,22,(1,1,1),.95*P(t,T_DUNK+.15,T_DUNK+.4))
            a=.5*S(t*16);c.save();c.translate(TUB[0]+105,1500+20*S(t*16));c.rotate(-.6+a*.3);box(c,-46,-16,92,26,10,ORG);[line(c,[(-38+15*i,10),(-38+15*i,28)],8,(1,1,1)) for i in range(6)];c.restore()
        for i in range(18):
            ph=i*.37;q_=(t*.45+ph)%1
            if t>T_DUNK: bubble(c,TUB[0]-190+(i*97)%420+20*S(t*2+i),1560-q_*900,(12+(i*7)%24)*S(PI*q_)**.5)
    if t>=T_CLEAN:
        u=P(t,T_CLEAN,T_CLEAN+.62)
        if u<1: bunny(c,lerp(TUB[0],hx,u),lerp(1610,hy,u)-4*330*u*(1-u),.95-.03*u,t,0,2*PI*sm(u),1)
        else: hold(0)
    if T_CATCH<t<21.3: stink(c,hx,hy-190,t,P(t,19.6,20))
    if T_DUNK<=t<T_DUNK+1.2: splash(c,TUB[0],1540,t,T_DUNK,(.62,.86,1))
    if fin:
        for i in range(6):
            q_=((t-T_CLEAN)*.55+i*.17)%1
            if t>T_CLEAN+.62: heart(c,hx-130+52*i+14*S(t*3+i),hy-200-330*q_,24*S(PI*q_)+1,S(PI*q_))
        for x0,y0,v,cc,p,s in CF:
            yy=y0+v*(t-T_CLEAN)*1.2
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.new_path();c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    if 4.0<t<5.6:                                          # beep rings behind the truck
        for a in(4.1,4.6,5.1):
            d=P(t,a,a+.4)
            if 0<d<1: c.new_path();c.set_line_width(12);c.set_line_cap(1);x,y=t2w(tx,(-360,-235));c.arc(x,y,40+110*d,PI-.5,PI+.5);c.set_source_rgba(1,.5,.15,1-d);c.stroke()
    c.restore()
    word(c,"OH NO!",t,-.5,3.1,[RED,ORG],210,330);word(c,"BUNNY!",t,T_IN,3.1,[(1,.40,.62)],200,520)
    word(c,"STOP!",t,3.15,4.15,[RED],280,420)
    for i,a in enumerate((4.1,4.6,5.1)): word(c,"BEEP!",t,a,a+.52,[(ORG,(.95,.68,.05),ORG)[i]],230,420)
    word(c,"Where is",t,5.85,8.1,R6,170,330);word(c,"BUNNY?",t,6.2,8.1,[(1,.40,.62)],220,530)
    word(c,"BANANA!",t,T_BAN,T_BOT-.05,[FOODC],210,420);word(c,"BOTTLE!",t,T_BOT,T_BOX-.05,[GLASC],210,420);word(c,"BOX!",t,T_BOX,T_EAR-.05,[PAPC],270,420)
    word(c,"Pink ears...",t,T_EAR+.05,T_SOCK+.05,[(1,.40,.62)],170,370);word(c,"SOCKS!",t,15.1,T_RUM,[(1,.40,.62),PUR],240,420)
    word(c,"Rumble...",t,T_RUM+.05,T_BURP,[(.45,.60,.20),TEAL],190,420);word(c,"BUUURP!",t,T_BURP,T_CATCH-.1,[(.42,.66,.16)],220,420)
    word(c,"BUNNY!",t,T_CATCH,20.25,[(1,.40,.62)],230,420);word(c,"Pee-yew!",t,20.3,21.7,[(.42,.66,.16)],210,420)
    word(c,"Scrub, scrub!",t,T_DUNK+.05,T_CLEAN,[BLU,PUR,(1,.40,.62)],190,420)
    word(c,"ALL CLEAN!",t,T_CLEAN+.05,27.2,R6,200,420)
if __name__=="__main__": run.main(frame,A)
