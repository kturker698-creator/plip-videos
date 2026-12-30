# Episode 14: Whale slurps juice from a little boat and blows a glitter picture of the fruit into the evening sky. Guess the fruit!
# Reusable: bigw() (Whale from the front, puffing cheeks), juiceboat() (toy boat with a glass and straw), banana()/grapes()/melon(), picture() (any drawing made of flying light dots),
# lake() (dusk lake with mountains), jetty() and lantern(), fountain().
import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at,key
SKY=(.16,.60,1);PINK=(1,.55,.68);INK=(.16,.12,.25);JY=(1,.80,.14);JP=(.62,.34,.90);JR=(1,.30,.36);JB=(.22,.52,1);LEAF=(.30,.74,.36)
R6=[RED,ORG,(.98,.74,.08),GRN,BLU,PUR];DUR=26.0;WX=540;HOLE=1132;WL=1606;PC=(540,880)
_el=D.el
def blink(t,ph): return .1 if (t+ph+.5)%2.6<.12 else 1     # 26 s = 10 blinks, so the loop fits
def el(c,x,y,rx,ry,col,a=1,rot=0):
    if rx>.3 and ry>.3 and a>0:_el(c,x,y,rx,ry,col,a,rot)
def ball(c,x,y,rx,ry,col):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,x,y,max(rx,ry));c.fill()
# ---- time line of a round: boat arrives, slurp a-b, spout, reveal, burst
RO=[dict(col=JY,inn=-1,a=.15,b=1.35,sp=1.75,rev=4.0,end=5.75,out=2.0),dict(col=JP,inn=4.95,a=5.95,b=6.9,sp=7.2,rev=9.0,end=10.75,out=7.4),
    dict(col=JR,inn=9.95,a=10.95,b=11.9,sp=12.2,rev=14.0,end=15.9,out=12.3),dict(col=JB,inn=14.95,a=16.35,b=17.45,sp=19.9,rev=20.0,end=99,out=17.8),dict(col=JY,inn=24.55,a=26.15,b=27.3,sp=30,rev=31,end=99,out=30)]
POP=19.9
# ---- fruit, origin in the middle, about 220 px each way
def leaf(c,x,y,l,rot,col=LEAF):
    c.save();c.translate(x,y);c.rotate(rot);c.new_path();c.move_to(0,0);c.curve_to(l*.3,-l*.42,l*.8,-l*.36,l,0);c.curve_to(l*.7,l*.3,l*.3,l*.3,0,0);c.close_path();lin(c,-l*.4,l*.3,lt(col,.25),dk(col,.08));c.fill();line(c,[(l*.1,0),(l*.8,-l*.03)],5,lt(col,.45));c.restore()
def banana(c):
    c.save();c.rotate(-.12);c.new_path();c.move_to(-196,-118);c.curve_to(-190,60,-40,190,150,120);c.curve_to(190,104,214,70,206,44);c.curve_to(120,70,-40,40,-128,-138);c.close_path()
    c.set_line_join(1);c.set_line_width(14);lin(c,-140,170,(1,.92,.36),(1,.74,.10));c.stroke_preserve();c.fill()
    c.new_path();c.move_to(-166,-110);c.curve_to(-120,50,20,120,190,72);c.set_line_width(9);c.set_line_cap(1);c.set_source_rgb(.93,.66,.08);c.stroke()
    c.new_path();c.move_to(-196,-116);c.line_to(-190,-186);c.line_to(-146,-188);c.line_to(-128,-138);c.close_path();c.set_line_width(12);c.set_source_rgb(.62,.60,.18);c.stroke_preserve();c.fill()
    el(c,202,60,18,22,(.45,.32,.18),1,.3);c.new_path();c.move_to(-120,-30);c.curve_to(-90,30,-50,60,-10,76);c.set_line_width(13);c.set_source_rgba(1,1,1,.75);c.stroke();c.restore()
def grapes(c):
    line(c,[(0,-120),(6,-172),(30,-206)],17,(.55,.38,.22));leaf(c,4,-146,140,-.35);leaf(c,-2,-146,120,PI+.45,dk(LEAF,.06))
    n=0
    for j,(m,y) in enumerate(((4,-92),(5,-28),(4,38),(3,102),(2,160),(1,212))):
        for i in range(m): x=(i-(m-1)/2)*78;ball(c,x,y-14,46,46,mix((.66,.36,.92),(.50,.24,.80),(n*7%5)/5));el(c,x-15,y-31,11,8,(1,1,1),.75,-.6);n+=1
def melon(c):
    c.save();c.translate(0,-96);c.rotate(-.10)
    for r,col in((232,(.18,.58,.28)),(212,(.50,.84,.42)),(190,(.95,1,.86)),(174,(1,.33,.38))): c.new_path();c.arc(0,0,r,0,PI);c.close_path();c.set_line_join(1);c.set_line_width(10);c.set_source_rgb(*col);c.stroke_preserve();c.fill()
    for i in range(6): a=.12+i*.58;line(c,[(222*math.cos(a),222*S(a)),(222*math.cos(a+.13),222*S(a+.13))],20,(.10,.42,.20))
    for x,y in((-105,38),(-38,34),(38,34),(105,38),(-72,92),(0,92),(72,92),(-34,142),(34,142)): el(c,x,y,9,14,(.22,.10,.14),1,-x*.004);el(c,x-3,y-5,3,4,(1,1,1),.8)
    line(c,[(-140,16),(-60,16)],9,(1,.62,.64));c.restore()
FR=[banana,grapes,melon]
def dots(fn,seed,step=21):                         # turn a drawing into points of light
    s=C.ImageSurface(C.FORMAT_ARGB32,560,560);q=C.Context(s);q.translate(280,280);fn(q);s.flush();b=bytes(s.get_data());st=s.get_stride();r=random.Random(seed);o=[]
    for j,y in enumerate(range(12,550,step)):
        for x in range(12+(j%2)*step//2,550,step):
            k=y*st+x*4
            if b[k+3]>200: o.append((x-280,y-280,(b[k+2]/255,b[k+1]/255,b[k]/255),r.random(),r.random()))
    r.shuffle(o);return o
PT=[dots(f,i+3) for i,f in enumerate(FR)]
GLOW={}
def spark(c,x,y,r,col,a=1):
    if r<.5 or a<=0:return
    el(c,x,y,r*2.1,r*2.1,col,.20*a);el(c,x,y,r,r,lt(col,.25),a);el(c,x-r*.2,y-r*.2,r*.42,r*.42,(1,1,1),.9*a)
def star4(c,x,y,r,a=1,col=(1,1,1),rot=0):
    if r<1:return
    c.save();c.translate(x,y);c.rotate(rot);c.new_path()
    for i in range(8): q=r if i%2==0 else r*.24;c.line_to(q*math.cos(i*PI/4),q*S(i*PI/4))
    c.close_path();c.restore();c.set_source_rgba(*col,a);c.fill()
def picture(c,i,t,back_=False):
    R=RO[i];sp,rv,en=R['sp'],R['rev'],R['end']
    if not sp-.05<t<en+1.5 or(back_ and not rv<t<=en):return
    n=len(PT[i]);px,py=PC
    full=back(P(t,rv,rv+.38));gone=t>en
    if back_:
        g=C.RadialGradient(px,py,60,px,py,430);g.add_color_stop_rgba(0,*lt(R['col'],.5),.55*min(1,full));g.add_color_stop_rgba(1,*R['col'],0);c.set_source(g);c.arc(px,py,430,0,2*PI);c.fill()
        c.save();c.translate(px,py);c.rotate(t*.25)
        for k in range(12): c.rotate(PI/6);c.new_path();c.move_to(-14,-250);c.line_to(14,-250);c.line_to(26,-250-70*min(1,full));c.line_to(-26,-250-70*min(1,full));c.close_path();c.set_source_rgba(1,1,1,.20*min(1,full));c.fill()
        c.restore();return
    if full>0 and not gone:
        bt=.05*abs(S(PI*(t-rv)/.5));at(c,px,py,.35+.70*full+bt,lambda:FR[i](c),.07*S((t-rv)*6)*math.exp(-(t-rv)*.6))
        for k in range(9): a=k*.7+.4;rr_=260+30*S(k*5);u=(t*1.1+k*.37)%1;star4(c,px+rr_*math.cos(a),py+rr_*.95*S(a),26*S(PI*u),1,(1,1,1),u)
        return
    for k,(x,y,col,u1,u2) in enumerate(PT[i]):
        early=k<n*.60
        s0=sp+.95*(k/(n*.60)) if early else rv-.42+.25*u1
        u=(t-s0)/.62
        if u<=0:continue
        if gone:
            d=t-en;a0=math.atan2(y,x);v=160+330*u1;qx=px+x+v*math.cos(a0)*d*1.2;qy=py+y+v*S(a0)*d-120*d+620*d*d
            if qy<WL+30: spark(c,qx,qy,(8+4*u2)*(1-.6*P(d,.6,1.5)),col,1-P(d,.9,1.5))
            continue
        tx,ty=px+x,py+y;w=(1-min(1,u))
        if u<1: e=1-(1-u)**2;qx=WX+(tx-WX)*e**1.5+60*S(u*PI)*S(k*2.4);qy=lerp(HOLE-10,ty,e)-60*S(PI*u)
        else: qx=tx+5*S(t*4+k);qy=ty+5*S(t*3.3+k*1.7)
        # colours of the finished picture only come with the reveal, so there is something to guess
        cc=mix(mix(R['col'],lt(R['col'],.4),u2),col,sm(P(t,rv-.25,rv)))
        spark(c,qx,qy,(9+3.5*S(t*7+k*1.3))*min(1,.5+u*.5),cc)
# ---- place
rn=random.Random(14)
ST=[(rn.uniform(0,W),rn.uniform(20,1000),rn.uniform(2,5),rn.uniform(0,6)) for _ in range(80)]
def lantern(c,x,y,k,col,t,ph=0):
    c.save();c.translate(x,y);c.rotate(.07*S(t*2+ph));c.scale(k,k)
    g=C.RadialGradient(0,45,10,0,45,130);g.add_color_stop_rgba(0,*lt(col,.5),.55);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(0,45,130,0,2*PI);c.fill()
    line(c,[(0,-20),(0,6)],5,(.30,.20,.36));ball(c,0,45,48,40,col);el(c,0,48,26,30,(1,.97,.75),.65)
    for d in(-1,1): c.save();c.translate(0,45);c.scale(.55,1);c.new_path();c.arc(0,0,40,PI/2 if d<0 else -PI/2,1.5*PI if d<0 else PI/2);c.restore();c.set_line_width(3);c.set_source_rgba(*dk(col,.25),.6);c.stroke()
    box(c,-20,1,40,11,5,(.45,.28,.42));box(c,-20,79,40,11,5,(.45,.28,.42));c.restore()
BG=None
def lake(c,t,glow):
    global BG
    if BG is None:
        BG=C.ImageSurface(C.FORMAT_RGB24,W,H);b=C.Context(BG)
        g=C.LinearGradient(0,0,0,1330)
        for p,col in((0,(.17,.13,.45)),(.42,(.40,.24,.66)),(.72,(.86,.42,.68)),(1,(1,.74,.56))): g.add_color_stop_rgb(p,*col)
        b.set_source(g);b.paint()
        for pts,y0,a,z in(([1160,1050,1130,1010,1120,1060,1170],1000,(.52,.34,.66),(.80,.50,.68)),([1240,1190,1215,1150,1210,1180,1230],1150,(.36,.26,.56),(.52,.34,.62))): lin(b,y0,y0+260,a,z);hill(b,pts,0);b.fill()
        for i in range(34):
            x=i*34-10;h=50+38*((i*7)%5)/4
            if 330<x<750:continue
            b.move_to(x-22,1300);b.line_to(x,1300-h-26);b.line_to(x+22,1300);b.close_path();b.set_source_rgb(.24,.20,.44);b.fill()
        lin(b,1290,1920,(.62,.40,.72),(.16,.20,.50));b.rectangle(0,1290,W,640);b.fill();b.rectangle(0,1288,W,5);b.set_source_rgba(1,.9,.85,.6);b.fill()
    c.set_source_surface(BG,0,0);c.paint()
    for x,y,r,p in ST: el(c,x,y,r,r,(1,.98,.85),.45+.4*S(t*1.7+p))
    for x,y,s,v in((150,700,.8,6),(930,610,.7,8)): cloud(c,(x+v*t+150)%(W+300)-150,y,s,.16)
    col,gk=glow
    if gk>0:
        g=C.RadialGradient(540,1420,30,540,1420,560);g.add_color_stop_rgba(0,*lt(col,.3),.50*gk);g.add_color_stop_rgba(1,*col,0);c.save();c.rectangle(0,1293,W,640);c.clip();c.set_source(g);c.paint();c.restore()
    for i in range(34):
        x=(i*197+22*t*(1 if i%2 else -1))%1240-80;y=1315+(i*53)%600;k=(y-1290)/600;line(c,[(x,y),(x+40+80*k,y)],4+5*k,mix((.80,.55,.80),(.36,.44,.78),k))
def jetty(c,x0,x1,y):
    for x in((x0+46,x1-34) if x0<0 else (x0+34,x1-46)): box(c,x-15,y,30,170,8,(.50,.32,.36));el(c,x,y+170,34,9,(.75,.75,1),.5)
    box(c,x0,y-8,x1-x0,42,12,(.80,.55,.42))
    for i in range(int((x1-x0)//62)+1): line(c,[(x0+20+62*i,y-4),(x0+14+62*i,y+28)],4,(.62,.40,.34))
def bigw(c,t,puff=0,mouth="smile",look=(0,0),bel=None,bk=0,dy=0,sq=0):
    y=WL+dy
    c.save();c.rectangle(0,0,W,WL+8);c.clip()
    c.save();c.translate(775,y-130);c.scale(.85,.85);c.rotate(.34+.10*S(t*3));c.new_path();c.move_to(-46,40);c.curve_to(-40,-80,-24,-150,0,-214);c.curve_to(24,-150,40,-80,46,40);c.close_path();c.set_source_rgb(*dk(BLU,.16));c.fill()
    for d in(-1,1): el(c,d*52,-228,70,33,dk(BLU,.16),1,d*-.45)
    c.restore();c.translate(WX,y);c.scale(1+sq,1-sq);w=1+.05*puff
    for d in(-1,1): el(c,d*262,-62+10*S(t*3),74,36,dk(BLU,.12),1,d*(.55+.12*S(t*3)))
    c.new_path();c.move_to(-250*w,60);c.curve_to(-292*w,-190,-196,-470,0,-470);c.curve_to(196,-470,292*w,-190,250*w,60);c.close_path();shade(c,BLU,0,-210,300);c.fill()
    el(c,-120,-368,44,20,(1,1,1),.40,-.75)
    c.save();c.new_path();c.move_to(-250*w,60);c.curve_to(-292*w,-190,-196,-470,0,-470);c.curve_to(196,-470,292*w,-190,250*w,60);c.close_path();c.clip();el(c,0,40,196,150,lt(BLU,.72))
    if bk>0: el(c,0,20,150,108,lt(bel,.15),.75*bk);[el(c,-90+36*i,20-((t*90+i*37)%100),9,9,(1,1,1),.6*bk) for i in range(6)]
    for i in range(-3,4): c.new_path();c.move_to(i*44,-120);c.curve_to(i*50,-40,i*52,20,i*52,70);c.set_line_width(4);c.set_source_rgba(*dk(lt(BLU,.55),.05),.55);c.stroke()
    c.restore();el(c,0,-464,42,12,dk(BLU,.42))
    if puff>0:
        for d in(-1,1): ball(c,d*(150+52*puff),-190,70*puff+30,62*puff+24,lt(BLU,.10)) if puff>.12 else None
    b=blink(t,1.9)
    for d in(-1,1):
        ex,ey=d*112,-292
        if mouth=="joy": c.new_path();c.set_line_width(17);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(ex,ey+14,32,PI*1.1,PI*1.9);c.stroke()
        elif mouth=="strain": c.set_line_join(1);line(c,[(ex-d*-28,ey-20),(ex-d*24,ey),(ex-d*-28,ey+20)],16,INK)
        else:
            el(c,ex,ey,32,43*b,INK)
            if b==1: el(c,ex-9+look[0]*11,ey-14+look[1]*13,13,15,(1,1,1));el(c,ex+11+look[0]*11,ey+14+look[1]*13,6,6,(1,1,1),.8)
        el(c,d*(182+20*puff),-222,34,20,(1,.52,.62),.65)
    if mouth in("joy","open"):
        c.new_path();c.move_to(-62,-226);c.curve_to(-54,-118,54,-118,62,-226);c.close_path();c.set_line_join(1);c.set_line_width(10);c.set_source_rgb(.45,.10,.20);c.stroke_preserve();c.fill_preserve();c.save();c.clip();el(c,0,-140,44,30,(1,.45,.5));c.restore()
    elif mouth=="suck": el(c,0,-196,30,27,dk(BLU,.24));el(c,0,-194,17,15,(.45,.10,.20))
    elif mouth=="strain": 
        c.new_path();c.move_to(-40,-192);[c.line_to(-40+16*i,-192+(9 if i%2 else -9)) for i in range(1,6)];c.set_line_join(1);c.set_line_width(12);c.set_line_cap(1);c.set_source_rgb(*INK);c.stroke()
    else: c.new_path();c.set_line_width(13);c.set_line_cap(1);c.set_source_rgb(*INK);c.arc(0,-232,44,PI*.18,PI*.82);c.stroke()
    c.restore()
    # water line
    for i in range(3): u=(t*.4+i/3)%1;c.save();c.translate(WX,WL+4);c.scale(1,.12);c.new_path();c.arc(0,0,262+110*u,0,2*PI);c.restore();c.set_line_width(5);c.set_source_rgba(1,1,1,.45*(1-u));c.stroke()
    el(c,WX,WL+8,262,15,(.80,.86,1),.55)
def juiceboat(c,x,t,lvl,col,suck,bub=0):           # x = middle; the glass stands in the boat, the straw reaches the mouth
    y=1716+6*S(t*3.2+x*.01)
    c.save();c.translate(x,y);c.rotate(.018*S(t*2.6))
    # glass
    top,bot=-236,-52;hw=lambda v:lerp(64,88,v)        # v 0 bottom, 1 top
    c.new_path();c.move_to(-88,top);c.line_to(-64,bot);c.line_to(64,bot);c.line_to(88,top);c.close_path();c.set_source_rgba(.92,.97,1,.45);c.fill()
    v=.90*lvl
    if v>.01:
        yy=lerp(bot-4,top,v);a=hw(v)-7;sl=5*S(t*7);c.new_path();c.move_to(-a,yy+sl);c.curve_to(-a*.4,yy-sl*2,a*.4,yy+sl*2,a,yy-sl);c.line_to(58,bot-6);c.line_to(-58,bot-6);c.close_path();lin(c,top,bot,lt(col,.22),col);c.fill()
        for i in range(6): u=(t*.7+i*.31)%1;el(c,-40+16*i,lerp(bot-12,yy+16,u),6,6,(1,1,1),.6) if yy<bot-40 else None
    # straw: bent, up to the mouth of Whale
    pts=[(20,bot-14),(-6,top-34),(2,WL-196-y+6)] if suck else [(20,bot-14),(-10,top-46),(38,top-78)]
    c.new_path();c.move_to(*pts[0]);c.line_to(*pts[1]);c.line_to(*pts[2]);c.set_line_join(1);c.set_line_cap(0);c.set_line_width(24);c.set_source_rgb(1,1,1);c.stroke_preserve();c.set_line_width(16);c.set_source_rgb(*(col if suck==2 else (1,.72,.80)));c.stroke()
    if suck==2:
        for i in range(5): u=(t*2.4+i/5)%1;p=lerp(pts[0][0],pts[1][0],u);el(c,p,lerp(pts[0][1],pts[2][1],u),5,6,(1,1,1),.8)
    c.new_path();c.move_to(-88,top);c.line_to(-64,bot);c.line_to(64,bot);c.line_to(88,top);c.set_line_join(1);c.set_line_width(8);c.set_source_rgba(1,1,1,.95);c.stroke();line(c,[(-62,top+34),(-50,bot-44)],10,(1,1,1))
    # hull
    c.new_path();c.move_to(-196,-66);c.curve_to(-120,-44,120,-44,196,-66);c.curve_to(176,18,130,40,90,40);c.line_to(-90,40);c.curve_to(-130,40,-176,18,-196,-66);c.close_path();lin(c,-66,40,(1,.52,.42),(.86,.26,.34));c.fill()
    c.new_path();c.move_to(-196,-66);c.curve_to(-120,-44,120,-44,196,-66);c.set_line_width(15);c.set_line_cap(1);c.set_source_rgb(1,.95,.86);c.stroke()
    for i in(-1,0,1): el(c,i*78,-10,17,17,(1,.95,.86));el(c,i*78,-10,10,10,YEL)
    c.restore();el(c,x,y+40,212,16,(.75,.82,1),.55)
def fountain(c,t,y1,k):                             # water column from the blow hole up to y1
    if k<=0:return
    c.new_path();c.move_to(WX-34,HOLE+6);c.curve_to(WX-26,HOLE-40,WX-44,y1+60,WX-86,y1+18);c.line_to(WX+86,y1+18);c.curve_to(WX+44,y1+60,WX+26,HOLE-40,WX+34,HOLE+6);c.close_path();c.set_source_rgb(.62,.88,1);c.fill()
    for i in range(9): u=(t*2.2+i*.23)%1;x=WX+(-24+6*i);y=lerp(HOLE-44,y1+30,u);line(c,[(x,y),(x,y+34)],8,(1,1,1))
    for i in range(16): u=(t*1.4+i*.31)%1;s=1 if i%2 else -1;el(c,WX+s*(60+210*u),y1+26-70*S(PI*min(1,u*1.3))+260*u*u,13*(1-u)+4,13*(1-u)+4,(.72,.92,1),.95)
    for i in range(7): el(c,WX-84+28*i,y1+16+5*S(t*9+i),24,18,(.93,.98,1))
CF=[(rn.uniform(0,W),rn.uniform(-700,500),rn.uniform(150,260),R6[i%6],rn.uniform(0,6),rn.uniform(9,15)) for i in range(54)]
def frame(c,t):
    D.blink=blink
    # sky glow follows the picture
    glow=(JY,0)
    for R in RO[:4]:
        k=sm(P(t,R['sp'],R['sp']+.6))*(1-sm(P(t,min(R['end'],24),min(R['end'],24)+.7)))
        if k>0: glow=(R['col'],k*(.6+.4*P(t,R['rev'],R['rev']+.2)))
    lake(c,t,glow)
    if t>21.6:                                      # finale: small fruit pictures in the sky
        for i,(x,y) in enumerate(((180,770),(905,900),(182,1070))):
            k=back(P(t,21.9+.25*i,22.3+.25*i))*(1-sm(P(t,24.2+.08*i,24.6+.08*i)))
            if k>.02:
                el(c,x,y,170*k,170*k,(1,1,1),.13);at(c,x,y+10*S(t*3+i),.52*k,lambda:FR[i](c),.10*S(t*5+i))
                for q in range(5): a=q*1.256+t;star4(c,x+150*k*math.cos(a),y+150*k*S(a),17*abs(S(t*3+q)),.9)
    hoppy=[P(t,R['rev'],R['rev']+.01)*(1-P(t,R['end']-.3,R['end'])) for R in RO[:3]]
    party=max(hoppy) if t<16 else P(t,20,20.01)*(1-P(t,24.5,24.6))
    bt=lambda ph=0,h=46:h*abs(S(PI*t/.5+ph))*party
    if 20<t<24.6:
        for x0,y0,v,cc,p,s in CF:
            yy=y0+v*(t-20)*1.6;a=1-P(t,24.1,24.6)
            if -20<yy<1560: c.save();c.translate(x0+30*S(t*2+p),yy);c.rotate(t*2+p);c.scale(1,abs(S(t*3+p))+.2);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgba(*cc,a);c.fill();c.restore()
    for i in range(3): picture(c,i,t,True)
    # ---- Whale
    cur=[R for R in RO if R['inn']<=t][-1];puff=0;m="smile";look=(0,-.2);bk=0;dy=5*S(t*2.4);sq=0
    if cur['a']-.35<t<cur['b']: m="suck";look=(0,1)
    elif t<cur['a']: look=(.8 if t<cur['a']-.7 else .1,.6)
    if cur['a']<t<cur['sp']+1: puff=sm(P(t,cur['a'],cur['b']))*(1-sm(P(t,cur['sp']+.5,cur['sp']+.95)));bk=puff
    if cur['a']<t<cur['b']: sq=.012*S(t*26)
    if cur['b']<=t<cur['sp']+.9: m="smile"if cur is not RO[3] else "strain"
    if cur['sp']<t<cur['sp']+.95: sq=-.03+.012*S(t*40);m="open";look=(0,-1)
    elif cur['sp']<t<cur['rev']: look=(0,-1);m="smile"
    for R in RO[:4]:
        if R['rev']<t<R['rev']+1.5: m="joy"
    if RO[3]['b']<t<POP: k=P(t,17.5,19.8);puff=.9+.45*k;sq=(.010+.018*k)*S(t*38);bk=1
    if t>POP: sq+=squash(t,POP,.16);puff=.9*(1-P(t,POP,POP+.3))
    if 20<t<24.5: m="joy" if t<22 or t>23 else "open";bk=0
    if 24.5<=t<25.75: m="smile";look=(.8,.6)
    bigw(c,t,puff,m,look,cur['col'],bk,dy,sq)
    # ---- jetties, lanterns, friends
    for sx in(0,1):
        x=58 if sx==0 else 1022;box(c,x-9,1190,18,390,8,(.45,.29,.36));line(c,[(x,1200),(x+(56 if sx==0 else -56),1200)],14,(.45,.29,.36));lantern(c,x+(56 if sx==0 else -56),1222,.72,(1,.62,.30) if sx else (1,.48,.60),t,sx)
    jetty(c,-30,262,1572);jetty(c,818,1110,1572)
    D.shadow=lambda *a:None
    guess=any(R['sp']+.2<t<R['rev'] for R in RO[:3])
    frog_m="open" if party or t<.0 else "smile"
    at(c,226,1580,.62,lambda:frog(c,0,0,bt(.9),t,0,frog_m,0,.999))
    berryme=S(PI*P(t,12.5,13.4)) if 12.5<t<13.4 else 0
    bm="open" if party or 12.4<t<13.6 else ("o" if guess else "smile")
    at(c,984,1580,.66,lambda:duck(c,0,0,bt(.5),t,0,(abs(S(t*9)) if party else 0),0,.5*abs(S(t*12))*party))
    at(c,858,1580,.72+.12*sm(berryme),lambda:berry(c,0,0,bt(0)+(70*abs(S(PI*(t-12.5)/.45)) if berryme else 0),t,0,bm,.08*S(t*9)*(1 if party or berryme else 0)))
    # ---- juice boat (only one at a time in the middle)
    def boat(R):
        i=R['inn']
        if t<i or t>R['out']+1.2:return
        x=lerp(1330,540,1-(1-P(t,i,i+.95))**2.2)-1250*P(t,R['out'],R['out']+1.05)**2
        su=0
        if R['a']-.30<t<R['b']+.05: su=2 if t>R['a'] else 1
        juiceboat(c,x,t,1-sm(P(t,R['a'],R['b'])),R['col'],su)
    # ---- Plip
    look=(.6,-.2);pm="smile";arms=.25*S(t*4)+.1;px,py,pk,ph,tl,ps=110,1582,.70,bt(.3),0,0
    if guess: look=(.7,-1);pm="o"
    if party: pm="joy";arms=1.8+.3*S(t*13)
    if t<1.7: look=(1,.3);pm="open";arms=1.0+.4*S(t*12)
    front=False
    if 15.9<t<24.9:
        HX,HY=WX,HOLE+16+dy
        if t<16.6: u=P(t,15.95,16.55);px=lerp(110,HX,u);py=lerp(1582,HY,u)-4*170*u*(1-u);pm="open";arms=1.9;front=True;tl=.25*S(PI*u)
        elif t<POP:
            k=P(t,17.5,19.8);px=HX+(2+7*k)*S(t*38)*(t>17.5);py=HY-10*k-6*abs(S(t*19))*k;front=True;ps=squash(t,16.56,.2);ph=0
            if t<17.4: look=(0,1);pm="smile"
            else: look=(S(t*5),.8 if t<18.6 else -.6);pm="o";arms=.5+1.2*k
        elif t<24.2:
            u=P(t,POP,POP+.5);yt=1010+16*S((t-20)*5.5);py=lerp(HY-10,yt,back(u));px=WX+8*S(t*3);pk=.70+.24*sm(u);front=True;ph=0;pm="joy" if t<21.8 or t>23 else "open";arms=1.9+.35*S(t*13);tl=.12*S(t*6)
            if 22.45<t<23.2: tl=2*PI*sm(P(t,22.5,23.15));ph=jump(t,22.45,.75,95)
        else:
            u=P(t,24.2,24.9);px=lerp(WX,110,u);py=lerp(1010,1582,u*u)-4*60*u*(1-u);pk=lerp(.94,.70,u);front=True;pm="open";arms=1.9;ph=0
    ps+=squash(t,24.9,.18)
    if t>25: pm="open";look=(1,.3);arms=1.0+.4*S(t*12)*P(t,25,25.4)
    # stuck: little drops squirt out at the sides, sparks pile up
    if 17.7<t<POP:
        for i in range(12):
            u=(t*1.9+i*.271)%1;s=1 if i%2 else -1;k=P(t,17.7,19.6);spark(c,WX+s*(40+(110+110*k)*u),HOLE-10-(120+90*k)*u+230*u*u,(8+4*k)*(1-u)+2,JB)
    if t>POP and t<24.5:
        fk=1-P(t,24.15,24.5)
        g=C.RadialGradient(540,880,60,540,880,460);g.add_color_stop_rgba(0,.6,.85,1,.55*P(t,POP,POP+.3)*fk);g.add_color_stop_rgba(1,.3,.6,1,0);c.set_source(g);c.arc(540,880,460,0,2*PI);c.fill()
        fountain(c,t,lerp(HOLE,(py if t<24.2 else 1010)-6,fk)if t<24.2 else lerp(HOLE,1004,fk),1)
        for i in range(48):                         # ring of blue light in the shape of a drop
            a=i/48*2*PI;u=back(P(t,POP+.004*i,POP+.45+.004*i));r=205;dx=r*S(a);dyy=-r*math.cos(a)
            if abs(S(a/2))<.42 : pass
            top=max(0,math.cos(a));dx*=1-.55*top**3;dyy=dyy-95*top**4
            out=1+.05*S(t*5)+1.4*P(t,21.7,22.4)
            spark(c,540+dx*u*out,880+dyy*u*out,(9+3*S(t*8+i))*(1-P(t,21.8,22.4)),mix(JB,(.75,.95,1),(i%3)/2))
    def P_(): at(c,px,py,pk,lambda:plip(c,0,0,ph,SKY,t,ps,look,pm,arms,tl))
    if not front: P_()
    for i in range(3): picture(c,i,t)
    if front and not t>24.55: P_()
    if front and t>24.55: P_()
    for R in RO: boat(R)
    for i in range(3):                              # spray at the blow hole
        d=t-RO[i]['sp']
        if 0<d<1.1:
            for q in range(14): u=(d*2.2+q*.17)%1;s=1 if q%2 else -1;el(c,WX+s*(14+120*u*((q%5)/4+.3)),HOLE-150*u+260*u*u,11*(1-u)+3,11*(1-u)+3,(.80,.94,1),.9*(1-P(d,.9,1.1)))
    # ---- words
    word(c,"Guess the",t,-1,2.5,[(.98,.45,.62)],165,330);word(c,"FRUIT!",t,-1,2.5,R6,270,570)
    word(c,"?",t,2.75,3.95,[(.98,.70,.05)],330,480)
    word(c,"BANANA!",t,4.02,5.9,[(.98,.70,.05)],230,500)
    word(c,"?",t,7.5,8.95,[PUR],330,480);word(c,"GRAPES!",t,9.02,10.9,[PUR],230,500)
    word(c,"Strawberry?",t,12.35,13.95,[RED],170,480);word(c,"WATERMELON!",t,14.02,15.95,[GRN,GRN,RED,RED],200,490)
    word(c,"Blueberry?",t,17.6,19.85,[BLU],180,480);word(c,"It's PLIP!",t,20.05,22,[BLU],215,480);word(c,"HOORAY!",t,22.2,24.5,R6,225,480)
    word(c,"Again?",t,24.7,26.6,[(.98,.45,.62)],210,480)
if __name__=="__main__": run.main(frame,A)
