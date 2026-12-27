import cairocffi as C, math, random, sys, subprocess
W,H=1080,1920; FPS=30; DUR=35.0
FONT="Comic Relief"
S=math.sin; PI=math.pi; B=0.625
RED=(.95,.27,.30);YEL=(1,.80,.16);GRN=(.36,.78,.36);BLU=(.22,.58,.95);WHT=(.97,.97,1)
ORG=(1,.55,.18);PUR=(.62,.42,.90)
EV=[(7.5,RED,"RED"),(12.5,YEL,"YELLOW"),(17.5,GRN,"GREEN"),(22.5,BLU,"BLUE")]
def cl(x): return max(0.,min(1.,x))
def P(t,a,b): return cl((t-a)/(b-a))
def sm(x): return x*x*(3-2*x)
def back(x):
    if x<=0: return 0
    x=cl(x)-1; return 1+2.7*x**3+1.7*x*x
def bnc(x):
    x=cl(x)
    if x<.3636:return 7.5625*x*x
    if x<.7273:x-=.5454;return 7.5625*x*x+.75
    if x<.909:x-=.8181;return 7.5625*x*x+.9375
    x-=.9545;return 7.5625*x*x+.984375
def mix(a,b,k): return tuple(p+(q-p)*k for p,q in zip(a,b))
def lt(c,k): return mix(c,(1,1,1),k)
def dk(c,k): return mix(c,(.12,.08,.25),k)
def lerp(a,b,k): return a+(b-a)*k
def jump(t,a,d,h):
    x=(t-a)/d
    return 4*h*x*(1-x) if 0<x<1 else 0
def squash(t,t0,amp=.28):          # damped wobble after an impact
    x=t-t0
    return amp*min(1,x/.08)*math.exp(-5*x)*math.cos(17*max(0,x-.08)) if 0<=x<1.2 else 0
def el(c,x,y,rx,ry,col,a=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.arc(0,0,1,0,2*PI);c.restore()
    c.set_source_rgba(*col,a);c.fill()
def shade(c,col,x,y,r):
    g=C.RadialGradient(x-r*.35,y-r*.45,r*.1,x,y,r*1.35)
    g.add_color_stop_rgb(0,*lt(col,.38));g.add_color_stop_rgb(.55,*col);g.add_color_stop_rgb(1,*dk(col,.22));c.set_source(g)
def blink(t,ph):
    x=(t+ph)%2.9
    return .1 if x<.12 else 1
def face(c,x,y,s,t,ph=0,look=(0,0),mouth="smile",cheek=(1,.5,.55)):
    b=blink(t,ph)
    for d in(-1,1):
        ex=x+d*42*s
        if mouth=="joy":
            c.set_line_width(11*s);c.set_line_cap(1);c.set_source_rgb(.16,.12,.25);c.arc(ex,y+8*s,20*s,PI*1.1,PI*1.9);c.stroke()
        else:
            el(c,ex,y,20*s,27*s*b,(.16,.12,.25))
            if b==1:
                el(c,ex+look[0]*7*s-6*s,y+look[1]*8*s-9*s,8*s,9*s,(1,1,1));el(c,ex+look[0]*7*s+7*s,y+look[1]*8*s+9*s,4*s,4*s,(1,1,1),.8)
        el(c,x+d*76*s,y+32*s,19*s,12*s,cheek,.55)
    my=y+34*s
    if mouth in("open","joy"):
        c.move_to(x-26*s,my);c.curve_to(x-22*s,my+48*s,x+22*s,my+48*s,x+26*s,my);c.close_path();c.set_source_rgb(.45,.10,.20);c.fill_preserve()
        c.save();c.clip();el(c,x,my+36*s,18*s,14*s,(1,.45,.5));c.restore()
    elif mouth=="o": el(c,x,my+12*s,11*s,14*s,(.45,.10,.20))
    elif mouth=="sad":
        c.set_line_width(8*s);c.set_line_cap(1);c.set_source_rgb(.16,.12,.25);c.arc(x,my+28*s,18*s,PI*1.2,PI*1.8);c.stroke()
    else:
        c.set_line_width(8*s);c.set_line_cap(1);c.set_source_rgb(.16,.12,.25);c.arc(x,my-6*s,20*s,PI*.18,PI*.82);c.stroke()
def shadow(c,x,y,r,h): 
    k=1/(1+h/250);el(c,x,y,r*k,r*.2*k,(.1,.15,.3),.20*k)
# ---- characters; (x,y)=feet
def plip(c,x,y,h,col,t,sq=0,look=(0,0),mouth="smile",arms=0,tilt=0):
    shadow(c,x,y+4,120,h)
    c.save();c.translate(x,y-h-150);c.rotate(tilt);c.translate(0,150);c.scale(1+sq,1-sq)
    for d in(-1,1): el(c,d*48,-8,36,20,dk(col,.18))
    for d in(-1,1):
        c.save();c.translate(d*105,-125);c.rotate(d*(-arms))
        c.set_line_cap(1);c.set_line_width(38);c.set_source_rgb(*dk(col,.12));c.move_to(0,0);c.line_to(d*42,38);c.stroke();c.restore()
    w=14*S(t*5)
    c.move_to(w,-345);c.curve_to(w+16,-275,130,-215,130,-125);c.curve_to(130,-45,72,-12,0,-12)
    c.curve_to(-72,-12,-130,-45,-130,-125);c.curve_to(-130,-215,w-30,-265,w,-345);c.close_path()
    shade(c,col,0,-140,150);c.fill()
    el(c,-62,-200,17,32,(1,1,1),.55,.55)
    face(c,0,-135,1,t,0,look,mouth);c.restore()
def berry(c,x,y,h,t,sq=0,mouth="smile",rot=0):
    shadow(c,x,y+4,85,h);c.save();c.translate(x,y-h);c.rotate(rot);c.scale(1+sq,1-sq)
    for d in(-1,1): el(c,d*30,-6,22,13,(.75,.15,.2))
    c.move_to(0,-8);c.curve_to(-60,-12,-112,-110,-92,-165);c.curve_to(-75,-205,-25,-200,0,-188);c.curve_to(25,-200,75,-205,92,-165);c.curve_to(112,-110,60,-12,0,-8);c.close_path()
    shade(c,RED,0,-110,105);c.fill()
    for a,b in[(-58,-150),(58,-150),(0,-170),(-66,-100),(66,-100),(-32,-38),(32,-38)]: el(c,a,b,5,8,(1,.88,.5))
    for k in range(5):
        a=-PI/2+(k-2)*.62;c.save();c.translate(0,-188);c.rotate(a+PI/2);c.move_to(-14,6);c.curve_to(-20,-22,-6,-44,0,-56);c.curve_to(6,-44,20,-22,14,6);c.close_path();c.set_source_rgb(.33,.72,.33);c.fill();c.restore()
    face(c,0,-112,.68,t,1.1,(0,0),mouth);c.restore()
def duck(c,x,y,h,t,sq=0,quack=0,rot=0,flap=0,mouth="smile"):   # faces left
    shadow(c,x,y+4,95,h);c.save();c.translate(x,y-h);c.rotate(rot);c.scale(1+sq,1-sq)
    for d in(-1,1): el(c,d*30-8,-6,28,12,ORG)
    c.move_to(80,-85);c.curve_to(125,-100,138,-135,135,-150);c.curve_to(110,-150,70,-140,50,-120);c.close_path();c.set_source_rgb(*dk(YEL,.08));c.fill()
    c.save();c.translate(0,-78);c.scale(105,74);c.arc(0,0,1,0,2*PI);c.restore();shade(c,YEL,0,-78,100);c.fill()
    c.arc(-38,-172,74,0,2*PI);shade(c,YEL,-38,-172,74);c.fill()
    for k in range(3):
        c.set_line_width(9);c.set_line_cap(1);c.set_source_rgb(*dk(YEL,.06));c.move_to(-38,-240);c.line_to(-52+16*k,-268+4*abs(k-1));c.stroke()
    el(c,40,-84,52,34,dk(YEL,.12),1,-.2-flap)
    b=blink(t,2)
    for ex in(-72,-12):
        el(c,ex,-184,13,18*b,(.16,.12,.25))
        if b==1: el(c,ex-4,-191,5,6,(1,1,1))
    el(c,-88,-156,13,8,(1,.5,.45),.55);el(c,8,-156,13,8,(1,.5,.45),.55)
    el(c,-44,-150+12*quack,30,11+5*quack,dk(ORG,.15));el(c,-44,-156-5*quack,36,14,ORG);c.restore()
def frog(c,x,y,h,t,sq=0,mouth="smile",air=0,s=1):
    if s==1: shadow(c,x,y+4,90,h)
    c.save();c.translate(x,y-h);c.scale(s*(1+sq),s*(1-sq))
    for d in(-1,1):
        el(c,d*78,-34+air*30,36,28+air*22,dk(GRN,.14),1,d*.3);el(c,d*(88+air*8),-8+air*62,34,13,dk(GRN,.2))
        c.arc(d*48,-138,34,0,2*PI);shade(c,GRN,d*48,-138,34);c.fill()
    c.save();c.translate(0,-72);c.scale(98,72);c.arc(0,0,1,0,2*PI);c.restore();shade(c,GRN,0,-72,98);c.fill()
    el(c,0,-46,62,40,lt(GRN,.55),.8)
    b=blink(t,.6)
    for d in(-1,1):
        el(c,d*48,-142,22,22*b,(1,1,1));el(c,d*46,-142,13,15*b,(.16,.12,.25));el(c,d*46-4,-148,5,5*b,(1,1,1));el(c,d*70,-84,14,9,(1,.5,.5),.55)
    if mouth=="open": el(c,0,-78,30,20,(.45,.1,.2));el(c,0,-68,18,8,(1,.45,.5))
    else:
        c.set_line_width(7);c.set_line_cap(1);c.set_source_rgb(.12,.25,.15);c.arc(0,-112,42,PI*.22,PI*.78);c.stroke()
    c.restore()
def whale(c,x,y,k,t,mouth="smile"):  # rises k 0..1 out of pond, clipped at waterline
    if k<=0:return
    c.save();c.rectangle(0,0,W,y+18);c.clip();c.translate(x,y+lerp(260,20,k)+6*S(t*3))
    c.save();c.translate(196,20);c.rotate(.12*S(t*4))
    c.move_to(-26,20);c.curve_to(-20,-30,-10,-60,0,-84);c.curve_to(10,-60,20,-30,26,20);c.close_path();c.set_source_rgb(*dk(BLU,.12));c.fill()
    for d in(-1,1): el(c,d*32,-92,42,19,dk(BLU,.12),1,d*-.45)
    c.restore()
    c.move_to(-165,0);c.curve_to(-175,-150,-60,-195,20,-170);c.curve_to(105,-145,140,-60,150,20);c.line_to(-165,20);c.close_path();shade(c,BLU,-20,-80,170);c.fill()
    el(c,-50,0,105,46,lt(BLU,.72));face(c,-52,-82,.72,t,1.9,(-.4,-.4),mouth);c.restore()
# ---- world
def hill(c,pts,y0):
    c.move_to(-20,H);c.line_to(-20,pts[0]);x=-20;n=len(pts)-1;st=(W+40)/n
    for i in range(n): c.curve_to(x+st/2,pts[i],x+st/2,pts[i+1],x+st,pts[i+1]);x+=st
    c.line_to(W+20,H);c.close_path()
def lin(c,y0,y1,a,b):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g)
def reveal(c,k,fn,x=480,y=1250):
    if k<=0:return
    c.save()
    if k<1: c.arc(x,y,1750*sm(k),0,2*PI);c.clip()
    fn();c.restore()
def cloud(c,x,y,s,a):
    for dx,dy,r in[(-70,8,46),(-22,-22,62),(42,-8,52),(88,14,36)]: el(c,x+dx*s,y+dy*s,r*s,r*s,(1,1,1),a)
    c.rectangle(x-80*s,y+6*s,175*s,44*s);c.set_source_rgba(1,1,1,a);c.fill() if False else c.new_path()
rnd=random.Random(5)
FL=[(70,1290),(330,1262),(610,1268),(1000,1285),(60,1720),(330,1790),(430,1650),(980,1790),(620,1830),(150,1850)]
CONF=[(rnd.uniform(0,W),rnd.uniform(-1500,0),rnd.uniform(260,430),rnd.choice([RED,YEL,GRN,BLU,ORG,PUR]),rnd.uniform(0,6),rnd.uniform(12,20)) for _ in range(95)]
SPL=[(rnd.uniform(-PI,0),rnd.uniform(420,1050),rnd.uniform(12,30)) for _ in range(34)]
def flower(c,x,y,k,t,i):
    sw=5*S(t*2+i);gk=P(t,17.5,18.2)
    c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(*mix((.70,.71,.75),(.22,.6,.28),gk));c.move_to(x,y);c.curve_to(x,y-20,x+sw,y-40,x+sw,y-58);c.stroke()
    col=mix((.78,.79,.83),RED,min(1,k*2));s=.55+.6*back(k)
    for q in range(5): a=q*2*PI/5+sw*.03;el(c,x+sw+17*s*math.cos(a),y-62+17*s*S(a),14*s,14*s,col)
    el(c,x+sw,y-62,11*s,11*s,mix((.9,.9,.93),YEL,P(t,12.5,13)))
def word(c,txt,t,t0,t1,cols,size,y=470):
    if not t0<=t<t1:return
    out=1-sm(P(t,t1-.3,t1));c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    w=sum(c.text_extents(ch)[4]+size*.03 for ch in txt);size*=min(1,900/w);c.set_font_size(size)
    adv=[c.text_extents(ch)[4]+size*.03 for ch in txt];x=W/2-sum(adv)/2;n=0
    for i,ch in enumerate(txt):
        k=back(P(t,t0+.06*i,t0+.06*i+.32))*out
        if k>0.01 and ch!=" ":
            c.save();c.translate(x+adv[i]/2,y-size*.33+9*S(t*6-i*.7));c.scale(k,k);c.rotate(.05*S(t*4+i));c.move_to(-adv[i]/2,size*.33);c.text_path(ch)
            c.set_line_join(1);c.set_line_width(size*.2);c.set_source_rgb(1,1,1);c.stroke_preserve();c.set_source_rgb(*cols[n%len(cols)]);c.fill();c.restore()
        if ch!=" ":n+=1
        x+=adv[i]
def splash(c,x,y,t,t0,col):
    d=t-t0
    if not 0<=d<1.2:return
    c.set_line_width(26*(1-P(d,0,.45)));
    if d<.45: c.arc(x,y,60+620*sm(d/.45),0,2*PI);c.set_source_rgba(*lt(col,.3),.7*(1-d/.45));c.stroke()
    for a,v,r in SPL:
        px=x+v*math.cos(a)*d;py=y+v*S(a)*d+900*d*d;el(c,px,py,r*(1-d/1.2),r*(1-d/1.2),col)
def frame(c,t):
    kr,ky,kg,kb=[P(t,e[0],e[0]+(.9)) for e in EV]
    fin=t>=25;beat=abs(S(PI*t/B)) if fin else 0
    lin(c,0,1300,(.80,.81,.86),(.93,.93,.95));c.paint()
    def sky(): lin(c,0,1300,(.36,.72,.98),(.80,.94,1));c.paint()
    reveal(c,kb,sky)
    for x,y,s,v in[(150,240,1,9),(560,180,.7,14),(300,720,.8,11),(900,640,.9,8)]: cloud(c,(x+v*t+200)%(W+400)-200,y,s,1)
    sk=back(P(t,12.6,13.5))                      # sun
    if sk>0:
        c.save();c.translate(880,250+260*(1-sk));c.scale(sk,sk);c.rotate(t*.35)
        for i in range(10): c.rotate(PI/5);c.set_line_width(20);c.set_line_cap(1);c.set_source_rgb(*YEL);c.move_to(0,-122);c.line_to(0,-152-8*S(t*5+i));c.stroke()
        c.restore();c.save();c.translate(880,250+260*(1-sk));c.scale(sk,sk);c.arc(0,0,102,0,2*PI);shade(c,YEL,0,0,102);c.fill();face(c,0,-8,.62,t,2.4);c.restore()
    rk=sm(P(t,25,27))
    if rk>0:
        for i,col in enumerate([RED,ORG,YEL,GRN,BLU,PUR]):
            c.set_line_width(40);c.set_line_cap(0);c.set_source_rgb(*col);c.arc(540,1190,515-39*i,PI,PI+PI*rk);c.stroke()
    G=[((.76,.77,.81),(.70,.71,.76)),((.82,.83,.86),(.72,.73,.78))]
    K=[((.52,.82,.50),(.40,.72,.42)),((.60,.87,.46),(.34,.70,.36))]
    HP=[[1150,1060,1170,1080,1140],[1270,1235,1262,1240,1275]]
    for j in(0,1):
        lin(c,HP[j][1],HP[j][1]+600,*G[j]);hill(c,HP[j],0);c.fill()
        def gr(): lin(c,HP[j][1],HP[j][1]+600,*K[j]);hill(c,HP[j],0);c.fill()
        reveal(c,kg,gr)
    PX,PY=790,1640                              # pond
    el(c,PX,PY+6,262,92,(.62,.64,.70));el(c,PX,PY,250,82,(.80,.82,.87))
    def pw(): el(c,PX,PY+6,262,92,(.25,.58,.35));el(c,PX,PY,250,82,(.35,.72,.98))
    reveal(c,P(t,22.3,23),pw,PX,PY)
    for i in range(3):
        q=(t*.5+i/3)%1;c.save();c.translate(PX,PY);c.scale(1,.32);c.arc(0,0,40+190*q,0,2*PI);c.restore();c.set_line_width(4);c.set_source_rgba(1,1,1,.6*(1-q));c.stroke()
    if 20.4<t<21.4:
        for i in range(7): q=(t*2+i*.37)%1;el(c,PX-60+20*i,PY-50*q,10*(1-q)+3,10*(1-q)+3,(1,1,1),.9)
    for i,(x,y) in enumerate(FL): 
        if y<1400: flower(c,x,y,P(t,7.6+.07*i,8.0+.07*i),t,i)
    if t>25.6:
        for x0,y0,v,cc,p,s in CONF:
            yy=y0+v*(t-25.6)*1.35
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    # --- Plip choreography
    x,y=480,1440;h=0;sq=0;look=(0,0);m="smile";arms=.2*S(t*4);tilt=0
    if t<1.25: h=900*(1-bnc(t/1.25))
    sq+=squash(t,.4545,.22)
    if 1.4<t<2.1: look=(-1,0)
    elif 2.1<t<2.8: look=(1,0)
    if 2.9<t<4.9: m="sad";look=(0,1);arms=-.3
    if t<.45: m="o";arms=1.9
    if 5<t<5.9: look=(-.6,-1);m="o"
    if 5.9<t<7.4: look=(-1,0);m="smile"
    if 10<t<12.5: look=(1,.2)
    if 15<t<17.4: look=(-1,.3) if t<16.8 else (-.3,-1);m="o" if t>16.8 else m
    if 20.3<t<22.4: look=(1,.6);m="o" if t>21 else m
    for T,_,_ in EV:
        sq+=squash(t,T,.3)
        if T+.1<t<T+2.4: m="joy" if t<T+1.6 else "open";arms=1.9+.3*S(t*14)
        for q in(1,2): h+=jump(t,T+q*B,B*.8,150);sq+=squash(t,T+q*B+B*.8,.13)
    if t>17.4 and t<18.1: h=0;arms=.3
    if fin:
        ph=(t-25)/B
        h=0;f=ph%1
        if t<33.6: h=4*(170 if int(ph)%4==3 else 80)*f*(1-f);sq=.14*math.exp(-9*f)
        arms=1.9+.35*S(t*10);m="joy" if int(ph)%4 in(2,3) else "open";tilt=.13*S(PI*ph)
        if 29.84<t<30.63: tilt=2*PI*sm(P(t,29.9,30.5));h=0;h=jump(t,29.84,.79,430);sq=0
        if t>33.2: m="joy";arms=1.4+.5*S(t*13);tilt=0
    col=WHT
    for T,cc,_ in EV: col=mix(col,cc,P(t,T,T+.25))
    if fin:
        pal=[BLU,PUR,RED,ORG,YEL,GRN];q=(t-25)/(2*B);i=int(q);col=mix(pal[i%6],pal[(i+1)%6],sm(P(q-i,.75,1)))
    # --- friends
    def bob(ph=0): return 55*abs(S(PI*(t-25)/B+ph)) if fin else 0
    frogback=None
    if t>=5.2:                                  # strawberry
        fy=900*(1-bnc(P(t,5.2,6.3)));bx=lerp(210,300,sm(P(t,7.05,7.5)));bx=lerp(bx,185,sm(P(t,8.1,8.8)))
        w=abs(S(t*9))*22 if 7.05<t<7.5 or 8.1<t<8.8 else 0
        berry(c,bx,1400,fy+w+bob(),t,squash(t,5.6,.2)+squash(t,7.5,.15),"open" if 7.4<t<9 or fin else "smile",.08*S(t*9) if w or fin else 0)
    if t>=10:                                   # duck
        dx=lerp(1230,660,sm(P(t,10,12.45)));dx=lerp(dx,900,sm(P(t,13.2,14.4)))
        wk=(10<t<12.45) or 13.2<t<14.4
        qk=max([S(PI*P(t,a,a+.28)) for a in(11.25,11.6,12.55,12.9,26.25,28.75,31.25)])
        duck(c,dx,1400,(abs(S(t*10))*16 if wk else 0)+bob(1),t,squash(t,12.5,.15),qk,.09*S(t*10) if wk or fin else 0,.5*abs(S(t*12)) if fin or 12.5<t<13.2 else 0)
    onhead=17.5<=t<18.1
    plip(c,x,y,h,col,t,sq,look,m,arms,tilt)
    fx,fy,fh,air=200,1660,0,0                    # frog
    if 15.2<=t:
        if t<16: k=P(t,15.2,16);fx=lerp(-150,200,k);fh=jump(t,15.2,.8,330);air=.8
        elif 16.95<=t<17.5: k=P(t,16.95,17.5);fx=lerp(200,480,k);fy=lerp(1660,1118,k);fh=jump(t,16.95,.55,240);air=1
        elif onhead: fx=480;fy=1118+330*max(0,sq)
        elif 18.1<=t<18.8: k=P(t,18.1,18.8);fx=lerp(480,200,k);fy=lerp(1118,1660,k);fh=jump(t,18.1,.7,260);air=1
        else: fh=bob(.6)
        frog(c,fx,fy,fh,t,squash(t,16,.22)+squash(t,18.8,.22)+squash(t,17.5,.12),"open" if 16.25<t<16.5 or 16.55<t<16.8 or 17.5<t<19 or fin else "smile",air,1 if not(16.95<=t<18.8) else .999)
    wk=back(P(t,21,21.6));whale(c,PX+10,PY,wk,t,"open" if t>22 else "smile")
    # water spout
    def spout(a,b,tx,ty,hh):
        if not a<t<b+.7:return
        for i in range(70):
            t0=a+(b-a)*i/70;u=(t-t0)/.6
            if 0<u<1: r=11+9*S(i*2.3)**2;el(c,lerp(PX-20,tx+60*S(i*1.7),u),lerp(PY-170,ty,u)-4*hh*u*(1-u),r,r,mix(BLU,(.7,.92,1),(i%4)/4),.95)
    spout(21.92,23,480,1180,330)
    if fin:
        for a in(26.8,29.3,31.8): spout(a,a+.5,PX-20+90*S(a*9),PY-120,330)
    for i,(fx_,fy_) in enumerate(FL):
        if y>=1400 and fy_>=1400: flower(c,fx_,fy_,P(t,7.6+.07*i,8.0+.07*i),t,i)
    for T,cc,_ in EV: splash(c,480,1290,t,T,cc)
    if 3<t<4.9:                                 # thought bubble: colour drop?
        k=back(P(t,3,3.35))*(1-sm(P(t,4.6,4.9)))
        if k>0:
            el(c,610,1090,14*k,14*k,(1,1,1));el(c,650,1040,24*k,24*k,(1,1,1));c.save();c.translate(740,920);c.scale(k,k);el(c,0,0,150,112,(1,1,1))
            for i,cc in enumerate([RED,YEL,GRN,BLU]): el(c,-84+56*i,8*S(t*6+i),23,23,cc)
            c.restore()
    R=[RED,ORG,YEL,GRN,BLU,PUR]
    word(c,"Plip finds",t,.5,2.9,R,150,400);word(c,"COLORS!",t,.95,2.9,R,190,600)
    for T,cc,n in EV: word(c,n,t,T+.05,T+2.45,[cc],290 if len(n)<5 else(235 if n=="GREEN" else 215),560)
    word(c,"RAINBOW!",t,26.25,29.6,R,195,480);word(c,"HOORAY!",t,30.3,33,R,215,480);word(c,"Bye-bye!",t,33.1,35.5,R,200,480)
if __name__=="__main__":
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);a,b,out=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
    if out=="still":
        for v in sys.argv[5:]: frame(c,float(v));s.write_to_png(f"s_{v}.png")
    else:
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","tmp_"+out],stdin=subprocess.PIPE)
        for i in range(round(a*30),round(b*30)): frame(c,i/30);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();assert p.wait()==0
        import os;os.rename("tmp_"+out,out)
