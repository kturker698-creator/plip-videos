import sys,random,math
A=sys.argv[:];sys.argv=["x"]
import run
from draw import *
INK=(.09,.08,.10);CX,CY,R=540,1040,392
rn=random.Random(4)
def txt(c,s,x,y,size,col=(1,1,1),stroke=INK,sw=.16,k=1,font="Montserrat",rot=0):
    if k<=.01: return
    c.save();c.select_font_face(font,0,1);c.set_font_size(size);w=c.text_extents(s)[4]
    if w>930: size*=930/w;c.set_font_size(size);w=930
    c.translate(x,y);c.rotate(rot);c.scale(k,k);c.move_to(-w/2,size*.36);c.text_path(s);c.set_line_join(1)
    if sw: c.set_line_width(size*sw);c.set_source_rgb(*stroke);c.stroke_preserve()
    c.set_source_rgb(*col);c.fill();c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-PI/2,0);c.arc(x+w-r,y+h-r,r,0,PI/2);c.arc(x+r,y+h-r,r,PI/2,PI);c.arc(x+r,y+r,r,PI,1.5*PI);c.close_path()
def line(c,p,w,col,a=1):
    c.set_line_cap(1);c.set_line_join(1);c.set_line_width(w);c.set_source_rgba(*col,a);c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
# ---- table
PL=[(rn.uniform(0,1080),rn.uniform(200,700),rn.uniform(0,.05)) for _ in range(60)]
def table(c):
    for i in range(6):
        x=i*180;k=.03*((i*7)%4);lin(c,0,H,(.33-k,.21-k,.15-k),(.25-k,.15-k,.11-k));c.rectangle(x,0,180,H);c.fill()
        for j in range(9):
            a=x+12+j*19;c.move_to(a,0)
            for y in range(0,1981,60): c.line_to(a+7*S(y*.004+j+i*2)+3*S(y*.011+i),y)
            c.set_line_width(2);c.set_source_rgba(.14,.08,.06,.28);c.stroke()
        c.rectangle(x-3,0,6,H);c.set_source_rgba(.08,.04,.03,.8);c.fill()
    g=C.RadialGradient(540,950,200,540,1000,1250);g.add_color_stop_rgba(0,1,.9,.7,.16);g.add_color_stop_rgba(1,0,0,0,.55);c.set_source(g);c.paint()
def board(c):
    c.save();c.translate(CX,CY)
    el(c,14,34,470,470,(0,0,0),.35)
    c.arc(0,0,462,0,2*PI);g=C.RadialGradient(-150,-200,50,0,0,480);g.add_color_stop_rgb(0,.86,.66,.43);g.add_color_stop_rgb(1,.70,.49,.29);c.set_source(g);c.fill()
    c.save();c.arc(0,0,462,0,2*PI);c.clip()
    for i in range(24):
        y=-460+i*40;c.move_to(-470,y);c.curve_to(-150,y+16*S(i),150,y-16*S(i*1.7),470,y);c.set_line_width(3);c.set_source_rgba(.52,.33,.18,.35);c.stroke()
    c.restore();c.arc(0,0,452,0,2*PI);c.set_line_width(5);c.set_source_rgba(1,.88,.68,.35);c.stroke();c.restore()
# ---- pizza, centred at 0,0
def ring(rad,amp,n,ph):
    return [((rad+amp*S(n*a+ph)+amp*.6*S((n*2+1)*a+ph*2))*math.cos(a),(rad+amp*S(n*a+ph)+amp*.6*S((n*2+1)*a+ph*2))*S(a)) for a in [i*2*PI/120 for i in range(120)]]
CR=ring(R,5,7,1);SA=ring(R-46,5,9,2);CH=ring(R-58,8,11,.5)
def poly(c,p): c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
CB=[];CS=[]
while len(CB)<150:
    a,r=rn.uniform(0,6.28),(R-75)*rn.uniform(0,1)**.5;CB.append((r*math.cos(a),r*S(a),rn.uniform(8,34),rn.random(),rn.uniform(0,3)))
CHAR=[(rn.uniform(0,6.28),rn.uniform(R-34,R-8),rn.uniform(7,20)) for _ in range(38)]
PEP=[(0,-20)]+[(178*math.cos(a+.3),178*S(a+.3)) for a in [i*2*PI/6 for i in range(6)]]+[(290*math.cos(a+.1),290*S(a+.1)) for a in [i*2*PI/10 for i in range(10)]]
BAS=[(95,-85,.4),(-105,70,2.2),(-230,-60,1.1),(225,120,-.6),(60,235,.9),(-60,-250,2.8),(260,-110,1.9)]
OLI=[(-60,130),(120,60),(-150,-130),(150,-200),(-250,150),(240,20),(10,-140),(-30,300),(-310,30),(130,290)]
def pizza(c):
    poly(c,CR);g=C.RadialGradient(0,0,R-60,0,0,R+4);g.add_color_stop_rgb(0,.93,.70,.38);g.add_color_stop_rgb(.55,.94,.72,.41);g.add_color_stop_rgb(1,.70,.42,.18);c.set_source(g);c.fill()
    for a,r,s in CHAR: el(c,r*math.cos(a),r*S(a),s,s*.6,(.45,.23,.10),.38,a+PI/2)
    c.arc(0,0,R-22,0,2*PI);c.set_line_width(9);c.set_source_rgba(1,.90,.66,.38);c.stroke()
    poly(c,SA);c.set_source_rgb(.76,.18,.09);c.fill();poly(c,CH);g=C.RadialGradient(-90,-120,20,0,0,R);g.add_color_stop_rgb(0,1,.86,.50);g.add_color_stop_rgb(1,.97,.72,.32);c.set_source(g);c.fill()
    for x,y,s,k,p in CB: el(c,x,y,s,s*.72,(1,.94,.74) if k<.45 else ((.90,.48,.17) if k<.75 else (.98,.80,.42)),.55 if k<.45 else .33,p)
    for x,y in PEP:
        el(c,x+4,y+7,44,44,(.35,.10,.03),.35);el(c,x,y,43,43,(.62,.11,.08));el(c,x,y,37,37,(.78,.20,.13))
        for q in range(7): el(c,x+22*math.cos(q*2.4+x)*(.4+.09*q),y+22*S(q*2.4+x)*(.4+.09*q),4.5,3.6,(.95,.55,.40),.7)
        c.arc(x,y,31,3.5,4.7);c.set_line_width(5);c.set_source_rgba(1,.75,.6,.5);c.stroke()
    for x,y in OLI: c.arc(x,y,14,0,2*PI);c.set_line_width(12);c.set_source_rgb(.13,.13,.15);c.stroke();c.arc(x,y,17,3.6,4.8);c.set_line_width(3);c.set_source_rgba(1,1,1,.5);c.stroke()
    for x,y,r in BAS:
        c.save();c.translate(x,y);c.rotate(r);c.move_to(-44,0);c.curve_to(-22,-32,22,-30,46,0);c.curve_to(22,30,-22,32,-44,0);c.close_path();lin(c,-28,28,(.36,.64,.24),(.13,.40,.15));c.fill();line(c,[(-38,0),(38,0)],3,(.60,.82,.42),.8);c.restore()
def under(c):
    poly(c,CR);g=C.RadialGradient(-60,-80,30,0,0,R);g.add_color_stop_rgb(0,.90,.68,.40);g.add_color_stop_rgb(1,.74,.48,.24);c.set_source(g);c.fill()
    for a,r,s in CHAR: el(c,r*.72*math.cos(a*1.7),r*.72*S(a*1.7),s*2,s*1.5,(.42,.22,.10),.36,a)
    for x,y,s,k,p in CB[:70]: el(c,x,y,s*.8,s*.6,(.45,.25,.12),.22,p)
# cuts
P1=[(-430+860*u,-30+120*S(u*5.2+.4)*(0.35+u)+44*S(u*19)) for u in [i/90 for i in range(91)]]
MC,MR=(6,-14),132
CIR=[(MC[0]+(MR+4*S(5*a))*math.cos(a-.6),MC[1]+(MR+4*S(5*a))*S(a-.6)) for a in [i*2*PI/80 for i in range(81)]]
WA=1.12;WW=.055                                                 # sliver wedge
def wedge(c,g=0): c.move_to(MC[0]+100*math.cos(WA),MC[1]+100*S(WA));c.line_to(440*math.cos(WA-WW-g),440*S(WA-WW-g));c.line_to(440*math.cos(WA+WW+g),440*S(WA+WW+g));c.close_path()
KZ=[]
for i in range(15):
    y=-330+47*i;w=math.sqrt(max(0,350**2-y*y));KZ+=[(-w if i%2 else w,y),((w if i%2 else -w)*.98,y+20)]
KP=[]
for a,b in zip(KZ,KZ[1:]):
    for q in range(12): u=q/12;KP.append((lerp(a[0],b[0],u),lerp(a[1],b[1],u)))
T1=(1.9,4.4);T2=(6.0,7.6);TL=7.9;T4=(10.6,11.4);TS=11.7;T5=(14.3,16.9);TF=18.7
def whole(c,t):                                                 # current state of the pizza as one layer
    c.push_group();pizza(c)
    kt=P(t,*T5)
    if kt>0:
        n=int(kt*(len(KP)-1))+1;p=KP[:n+1]
        c.save();c.arc(0,0,R+16,0,2*PI);c.clip()
        for w,col,d in((62,(.58,.03,.02),6),(54,(.86,.09,.05),0)):
            c.set_line_cap(1);c.set_line_join(1);c.set_line_width(w);c.set_source_rgb(*col);c.move_to(p[0][0],p[0][1]+d);[c.line_to(q[0],q[1]+d) for q in p[1:]];c.stroke()
        c.set_line_width(9);c.set_source_rgba(1,.62,.55,.75);c.move_to(p[0][0],p[0][1]-13);[c.line_to(q[0],q[1]-13) for q in p[1:]];c.stroke();c.restore()
    c.set_operator(C.OPERATOR_DEST_OUT);c.set_source_rgb(0,0,0);c.set_line_cap(1);c.set_line_join(1);c.set_line_width(11)
    n=int(P(t,*T1)*90)
    if n>0 and t<T5[0]+9: poly_open(c,P1[:n+1]);c.stroke()
    n=int(P(t,*T2)*80)
    if n>0: poly_open(c,CIR[:n+1]);c.stroke()
    if t>=TL: poly(c,CIR);c.fill()
    if t>T4[0]:
        k=P(t,*T4)
        if t>=TS: c.new_path();wedge(c,.012);c.fill()
        c.new_path()
        if t<TS:
            for s in(-1,1): a=WA+s*WW;line_raw(c,(MC[0]+100*math.cos(WA),MC[1]+100*S(WA)),(440*math.cos(a),440*S(a)),k)
    c.set_operator(C.OPERATOR_OVER);return c.pop_group()
def poly_open(c,p): c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]]
def line_raw(c,a,b,k): c.move_to(*a);c.line_to(lerp(a[0],b[0],k),lerp(a[1],b[1],k));c.stroke()
def layer(c,g,sh=(0,14)):
    c.save();c.translate(*sh);c.set_source_rgba(.22,.10,.04,.85);c.mask(g);c.restore();c.set_source(g);c.paint()
def plate(c,x,y,r,lab,t,t0):
    k=back(P(t,t0,t0+.35))
    if k<=0:return
    c.save();c.translate(x,y);c.scale(k,k);el(c,6,12,r,r,(0,0,0),.35);el(c,0,0,r,r,(.96,.96,.97));el(c,0,0,r*.74,r*.74,(.88,.89,.92));el(c,0,0,r*.71,r*.71,(.98,.98,.99));c.restore()
    txt(c,lab,x,y+r+34,46,(1,1,1),k=k)
# gloved hand, held object at origin; arm leaves to lower right
def hand(c,ax,ay,s=1):
    a=math.atan2(ay,ax);c.save();c.scale(s,s);c.rotate(a)
    c.move_to(60,-74);c.line_to(1500,-120);c.line_to(1500,120);c.line_to(60,74);c.close_path();lin(c,-110,110,(1,1,1),(.76,.78,.84));c.fill()
    rr(c,40,-80,64,160,22);c.set_source_rgb(.90,.91,.95);c.fill()
    rr(c,-88,-66,150,132,54);lin(c,-66,66,(.24,.24,.28),(.09,.09,.11));c.fill()
    for i in range(4): rr(c,-116+0*i,-66+33*i,84,31,15);lin(c,-66+33*i,-36+33*i,(.32,.32,.37),(.13,.13,.16));c.fill()
    c.restore()
def cutter(c,x,y,t,spin):
    c.save();c.translate(x,y);el(c,16,20,66,66,(0,0,0),.28)
    line(c,[(0,0),(118,96)],30,(.70,.72,.78));line(c,[(0,0),(118,96)],12,(.92,.94,.98))
    el(c,0,0,66,66,(.62,.65,.71));el(c,0,0,60,60,(.86,.88,.92));el(c,0,0,38,38,(.74,.77,.82))
    for i in range(3): a=spin+i*2.09;el(c,24*math.cos(a),24*S(a),6,6,(.45,.47,.53))
    el(c,0,0,13,13,(.25,.26,.30));c.translate(150,122);line(c,[(-30,-24),(60,49)],44,(.75,.12,.10));hand(c,1,1.25,1.05);c.restore()
def bottle(c,x,y,t,sq):
    c.save();c.translate(x,y);el(c,40,60,70,60,(0,0,0),.22);c.rotate(-.68)
    c.move_to(-9,0);c.line_to(9,0);c.line_to(26,64);c.line_to(-26,64);c.close_path();c.set_source_rgb(.97,.97,.95);c.fill()
    w=76-9*sq;rr(c,-w,60,2*w,300,46);g=C.LinearGradient(-w,0,w,0);g.add_color_stop_rgb(0,.96,.24,.17);g.add_color_stop_rgb(.35,.90,.12,.08);g.add_color_stop_rgb(1,.60,.05,.04);c.set_source(g);c.fill()
    rr(c,-w+16,90,16,200,8);c.set_source_rgba(1,1,1,.35);c.fill();c.save();c.translate(0,205);c.rotate(PI/2*0);txt(c,"KETCHUP",0,-46,30,(1,1,1),sw=0);c.restore()
    c.translate(12,262);c.rotate(.68);hand(c,1,1.1,1.12);c.restore()
def rage(t):
    v=0
    for a,b in((2.7,12),(6.3,34),(8.2,48),(12.3,66),(14.6,80),(16.4,92),(TF+.45,100)):
        v=lerp(v,b,sm(P(t,a,a+.6)))
    return v
def meter(c,t):
    k=back(P(t,1.0,1.4));v=rage(t)
    if k<=0:return
    q=v/100;j=(3+9*q)*q if t<TF else 11;c.save();c.translate(540+j*S(t*57),500+j*S(t*71));c.scale(k,k)
    rr(c,-400,-32,800,64,32);c.set_source_rgb(*INK);c.fill();rr(c,-392,-24,784,48,24);c.set_source_rgb(.24,.23,.27);c.fill()
    if v>.5:
        c.save();rr(c,-392,-24,784,48,24);c.clip();c.rectangle(-392,-24,784*q,48);g=C.LinearGradient(-392,0,392,0);g.add_color_stop_rgb(0,.30,.80,.35);g.add_color_stop_rgb(.45,1,.80,.15);g.add_color_stop_rgb(1,.95,.10,.10);c.set_source(g);c.fill();c.restore()
    txt(c,f"YOUR RAGE: {round(v)}%",0,0,36,(1,1,1),sw=.2);c.restore()
SPL=[(rn.uniform(0,6.28),rn.uniform(330,620),rn.uniform(8,34)) for _ in range(46)]
STEPS=[(2.0,5.2,"STEP 1","Cut a straight line"),(5.4,9.4,"STEP 2","Save the middle for yourself"),(9.6,13.5,"STEP 4","Share it equally"),(13.7,17.3,"STEP 5","Add a little ketchup"),(17.5,20.2,"STEP 6","Flip it for extra flavor")]
def pop(t,a,b): return back(P(t,a,a+.22))*(1-sm(P(t,b-.12,b)))
def frame(c,t):
    c.save();sh=0
    if TF+.42<t<TF+1.0: sh=26*(1-P(t,TF+.42,TF+1.0))
    c.translate(sh*S(t*90),sh*S(t*77));z=1.014+.012*S(t*.9);c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000)
    table(c);board(c)
    plate(c,190,1590,112,"YOU",t,TS-.35)
    fl=P(t,TF,TF+.45)
    # sauce puddle after flip
    if t>TF+.4:
        d=P(t,TF+.4,TF+.75);dd=1-(1-d)**3
        for a,v,r in SPL: el(c,CX+v*dd*math.cos(a),CY+v*dd*S(a),r,r*.8,(.80,.07,.04))
        for i in range(12): a=i*.5236+.2;el(c,CX+(R-14)*math.cos(a),CY+(R-14)*S(a),(66+18*S(i*3))*dd,(48+14*S(i*5))*dd,(.80,.07,.04),1,a)
    c.save();c.translate(CX,CY);c.save()
    if fl<=0:
        g=whole(c,t);layer(c,g)
    else:
        lift=1+.22*S(PI*fl);sx=math.cos(PI*sm(fl));el(c,20,40+60*S(PI*fl),R*abs(sx)*.98,R*.98,(0,0,0),.3)
        c.scale(lift,lift);c.scale(max(.02,abs(sx)),1)
        if sx>0: g=whole(c,t);layer(c,g)
        else:
            c.push_group();under(c);c.set_operator(C.OPERATOR_DEST_OUT);c.set_source_rgb(0,0,0);c.save();c.scale(-1,1);c.set_line_width(11);c.set_line_join(1);poly_open(c,P1);c.stroke();poly(c,CIR);c.fill();wedge(c,.012);c.fill();c.restore();c.set_operator(C.OPERATOR_OVER);g=c.pop_group();layer(c,g)
    c.restore()
    # middle is lifted off
    if TL<=t<9.5:
        k=sm(P(t,TL+.15,9.3));c.save();c.translate(640*k*k,(-60*S(PI*min(1,k*1.4)))+900*k*k);s=1+.28*sm(P(t,TL,TL+.4));c.translate(*MC);c.scale(s,s);c.rotate(.5*k);c.translate(-MC[0],-MC[1])
        c.push_group();c.save();poly(c,CIR);c.clip();pizza(c);c.restore();g=c.pop_group();layer(c,g,(8,20));c.save();c.translate(MC[0]+118,MC[1]+92);hand(c,1,1.3,.95);c.restore();c.restore()
    # the generous slice
    if t>=TS:
        k=sm(P(t,TS,TS+.75));mx,my=265*math.cos(WA),265*S(WA);dx,dy=190-CX,1590-CY;s=lerp(1,.68,k)
        c.save();c.translate(lerp(mx,dx,k),lerp(my,dy,k)-110*S(PI*k));c.scale(s,s);c.rotate(-1.9*k);c.translate(-mx,-my);c.push_group();c.save();wedge(c);c.clip();pizza(c);c.restore();g=c.pop_group();layer(c,g,(4,8));c.restore()
    c.restore()
    if TS+.95<t<14.0: 
        k=pop(t,TS+.95,14.0);txt(c,"ME",CX,CY-14,96,(1,1,1),k=k)
    # tools
    def pathpos(p,u): n=len(p)-1;f=u*n;i=min(n-1,int(f));q=f-i;return lerp(p[i][0],p[i+1][0],q),lerp(p[i][1],p[i+1][1],q)
    def tool(t0,t1,p,fn,inn=.5,out=.5):
        if t0-inn<t<t1+out:
            x,y=pathpos(p,P(t,t0,t1));a=1-sm(P(t,t0-inn,t0));b=sm(P(t,t1,t1+out));q=max(a,b);fn(CX+x+760*q,CY+y+900*q)
    tool(*T1,P1,lambda x,y:cutter(c,x,y,t,x/60),1.35)
    tool(*T2,CIR,lambda x,y:cutter(c,x,y,t,t*6))
    if T4[0]-.5<t<T4[1]+.45:
        a=[(MC[0]+100*math.cos(WA),MC[1]+100*S(WA)),(430*math.cos(WA),430*S(WA))];tool(*T4,a,lambda x,y:cutter(c,x,y,t,t*6),.45,.4)
    if T5[0]-.6<t<T5[1]+.6: tool(*T5,KP,lambda x,y:bottle(c,x,y,t,.5+.5*S(t*20) if T5[0]<t<T5[1] else 0),.55,.5)
    if TF-.55<t<TF+.35:
        q=max(1-sm(P(t,TF-.5,TF-.1)),sm(P(t,TF+.05,TF+.35)))
        for d in(-1,1): c.save();c.translate(CX+d*(R-10+500*q),CY+60+500*q);hand(c,d*1,1.0,1.1);c.restore()
    c.restore()
    # text
    if t<1.95:
        k=pop(t,-.3,1.95);txt(c,"HOW TO CUT A PIZZA",540,270,104,k=k);txt(c,"LIKE A PRO",540,385,128,(1,.80,.10),k=pop(t,.12,1.95),font="Montserrat")
    for a,b,n,s in STEPS:
        if a<=t<b: k=pop(t,a,b);txt(c,n,540,268,76,(1,.80,.10),k=k);txt(c,s,540,376,84,k=k)
    if t>=20.3: txt(c,"Perfect.",540,270,128,(1,1,1),k=pop(t,20.3,30));
    if t>=21.0: txt(c,"Any questions?",540,392,92,(1,.80,.10),k=pop(t,21.0,30))
    if t>=1: meter(c,t)
if __name__=="__main__": run.main(frame,A)
