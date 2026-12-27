import sys,os,subprocess,random
A=sys.argv[:];sys.argv=["x"]
import draw as D
from draw import *
from ep3 import rr,box,line,at,key
sys.argv=A;SKY=(.16,.60,1);TY=1490;PINK=(1,.60,.74);CRM=(1,.96,.86);CHO=(.46,.27,.18);CX=560
rnd=random.Random(12)
SPR=[(rnd.uniform(-185,185),rnd.uniform(0,1),rnd.choice([RED,YEL,GRN,BLU,PUR,ORG]),rnd.uniform(0,3),rnd.uniform(24,25.9)) for _ in range(85)]
CF=[(rnd.uniform(0,W),rnd.uniform(-1500,0),rnd.uniform(330,520),rnd.choice([RED,YEL,GRN,BLU,ORG,PUR]),rnd.uniform(0,6),rnd.uniform(11,18)) for _ in range(95)]
def chef(c):
    for x,y,r in((-52,-385,50),(50,-388,50),(0,-425,60),(0,-370,56)): el(c,x,y,r+5,r+5,(.80,.84,.92))
    for x,y,r in((-52,-385,50),(50,-388,50),(0,-425,60),(0,-370,56)): el(c,x,y,r,r,(1,1,1))
    rr(c,-70,-345,140,66,14);lin(c,-345,-279,(1,1,1),(.86,.89,.96));c.fill()
def party(c,x,y,rot,col=PUR):
    c.save();c.translate(x,y);c.rotate(rot);c.move_to(-36,0);c.line_to(0,-96);c.line_to(36,0);c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.save();c.clip()
    for i in range(4): line(c,[(-50,-8-28*i),(50,-30-28*i)],10,YEL)
    c.restore();el(c,0,-98,14,14,(1,.45,.6));c.restore()
def kitchen(c,t):
    lin(c,0,1500,(.99,.88,.80),(1,.95,.86));c.paint()
    for i in range(12): c.rectangle(i*180-20,0,90,1100);c.set_source_rgba(1,1,1,.28);c.fill()
    c.rectangle(0,1090,W,420);c.set_source_rgb(.80,.93,.92);c.fill()
    for i in range(10):
        for j in range(4): rr(c,8+110*i,1100+104*j,100,94,10);c.set_source_rgb(*((.88,.97,.96) if (i+j)%2 else (.74,.90,.90)));c.fill()
    c.rectangle(0,1078,W,16);c.set_source_rgb(1,1,1);c.fill()
    # window
    box(c,330,690,420,350,20,(1,1,1));rr(c,352,712,376,306,10);c.save();c.clip();lin(c,712,1018,(.45,.78,1),(.86,.96,1));c.paint();at(c,440+8*t,800,.55,lambda:cloud(c,0,0,1,1));at(c,660+6*t,850,.42,lambda:cloud(c,0,0,1,1));el(c,430,1040,170,80,(.58,.84,.52));el(c,660,1050,190,90,(.48,.78,.46));c.restore()
    line(c,[(540,712),(540,1018)],14,(1,1,1),0)
    for s_ in(-1,1):
        x=540+s_*228;c.move_to(x+s_*24,680);c.line_to(x-s_*105,680);c.curve_to(x-s_*85,800,x-s_*30,880,x-s_*4,900);c.curve_to(x-s_*30,960,x-s_*26,1010,x-s_*32,1050);c.line_to(x+s_*24,1050);c.close_path();c.set_source_rgb(*PINK);c.fill()
    line(c,[(280,680),(800,680)],16,(.75,.50,.32))
    # shelves
    for x0 in(40,830):
        box(c,x0,900,210,20,8,(.78,.54,.35))
        for i,(col,h) in enumerate([((.95,.45,.42),86),((.42,.72,.95),70),((.55,.82,.48),94)] if x0<100 else [((1,.80,.35),78),((.72,.55,.95),96),((1,.62,.45),66)]):
            box(c,x0+14+64*i,900-h,54,h,12,col);box(c,x0+18+64*i,900-h-14,46,18,6,(1,1,1))
def bunting(c,k,t):
    if k<=0:return
    for i in range(13):
        x=-30+95*i;y=lerp(-140,0,k)+640+70*S(PI*(i/12))-0;c.move_to(x,y);c.line_to(x+78,y+4);c.line_to(x+39,y+78+4*S(t*3+i));c.close_path();c.set_source_rgb(*[RED,YEL,GRN,BLU,PUR,ORG][i%6]);c.fill()
def table(c):
    lin(c,TY-45,TY+50,(1,.86,.66),(.93,.72,.48));c.rectangle(0,TY-45,W,95);c.fill();c.rectangle(0,TY+50,W,20);c.set_source_rgb(.74,.50,.30);c.fill()
    lin(c,TY+70,H,(.98,.55,.62),(.86,.38,.48));c.rectangle(0,TY+70,W,H);c.fill()
    for i in range(9):
        for j in range(4): el(c,40+130*i+65*(j%2),TY+140+95*j,17,17,(1,1,1),.55)
    for i in range(14): el(c,40+80*i,TY+70,42,32,(1,1,1))
    c.rectangle(0,TY+52,W,18);c.set_source_rgb(1,1,1);c.fill()
def bowl(c,x,t,lvl,mixk,col):
    y=TY;el(c,x,y+4,120,18,(.3,.15,.1),.25)
    el(c,x,y-190,172,40,(.62,.80,.92));el(c,x,y-184,156,32,(.45,.64,.80))
    if lvl>0:
        el(c,x,y-168-10*lvl,150*(.75+.25*lvl),30*(.7+.3*lvl),col)
        if mixk>0:
            for i in range(3):
                c.save();c.translate(x,y-178);c.scale(1,.2);c.arc(0,0,40+36*i,t*9+i,t*9+i+3.6);c.restore();c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(*dk(col,.14));c.stroke()
    if mixk>0:
        a=t*10;hx,hy=x+70*math.cos(a),y-180+14*S(a)
        c.save();c.translate(hx,hy);c.rotate(.28*math.cos(a)-.25);line(c,[(0,-120),(0,-300)],22,(.95,.42,.45))
        for q in(-44,-22,0,22,44): c.move_to(0,-125);c.curve_to(q*1.5,-90,q*1.3,-10,0,18);c.set_line_width(7);c.set_source_rgb(.78,.82,.90);c.stroke()
        c.restore()
def bowl_front(c,x,lvl,col,t,mixk):
    y=TY;c.move_to(x-174,y-190);c.curve_to(x-165,y-70,x-110,y,x-70,y);c.line_to(x+70,y);c.curve_to(x+110,y,x+165,y-70,x+174,y-190);c.curve_to(x+140,y-140,x-140,y-140,x-174,y-190);c.close_path();shade(c,(.50,.78,.98),x,y-90,170);c.fill()
    for i in range(6): el(c,x-125+50*i,y-92+(10 if i in(0,5) else 24),13,13,(1,1,1),.8)
def egg(c,x,y,r,rot): c.save();c.translate(x,y);c.rotate(rot);c.scale(.78,1);c.arc(0,0,r,0,2*PI);c.restore();shade(c,(1,.90,.78),x,y,r);c.fill()
def bag(c,x,y,rot):
    c.save();c.translate(x,y);c.rotate(rot);box(c,-75,-95,150,190,18,(1,.97,.90));c.rectangle(-75,-40,150,70);c.set_source_rgb(.98,.60,.40);c.fill();c.select_font_face(D.FONT,0,1);c.set_font_size(40);c.set_source_rgb(1,1,1);c.move_to(-62,9);c.show_text("FLOUR");line(c,[(-70,-95),(70,-95)],14,(.86,.80,.68));c.restore()
def jug(c,x,y,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.set_line_width(16);c.set_source_rgb(.70,.86,.98);c.arc(66,0,38,-PI/2,PI/2);c.stroke();rr(c,-58,-80,122,160,24);c.set_source_rgb(.86,.95,1);c.fill();rr(c,-46,-40,98,110,16);c.set_source_rgb(1,1,1);c.fill();c.move_to(-58,-80);c.line_to(-84,-84);c.line_to(-56,-44);c.close_path();c.set_source_rgb(.86,.95,1);c.fill();c.restore()
def oven(c,x,t,on,rise,opn):
    y=TY;box(c,x-250,y-400,500,390,34,(.98,.48,.46));box(c,x-205,y-20,60,24,8,(.3,.3,.38));box(c,x+145,y-20,60,24,8,(.3,.3,.38))
    for i in range(3): el(c,x-150+75*i,y-355,19,19,(1,1,1));line(c,[(x-150+75*i,y-355),(x-150+75*i+13*math.cos(t*2+i),y-355+13*S(t*2+i))],6,(.4,.3,.4))
    rr(c,x+85,y-378,130,46,12);c.set_source_rgb(.18,.2,.28);c.fill();el(c,x+118,y-355,9,9,(.4,1,.5) if on<.1 else (1,.55,.2));el(c,x+150,y-355,9,9,(.4,1,.5));el(c,x+182,y-355,9,9,(.4,1,.5))
    rr(c,x-205,y-310,410,265,22);c.set_source_rgb(.30,.22,.26);c.fill_preserve();c.save();c.clip();c.set_source_rgba(1,.55,.16,.75*on);c.paint()
    el(c,x,y-60,220,60,(1,.80,.30),.5*on)
    hh=lerp(38,128,rise)*(1+.03*S(t*8));c.move_to(x-115,y-95);c.line_to(x-115,y-95-hh*.7);c.curve_to(x-110,y-110-hh*1.25,x+110,y-110-hh*1.25,x+115,y-95-hh*.7);c.line_to(x+115,y-95);c.close_path();shade(c,mix((1,.92,.66),(.90,.64,.34),rise),x,y-140,120);c.fill();box(c,x-125,y-125,250,58,12,(.65,.70,.80));line(c,[(x-210,y-62),(x+210,y-62)],8,(.62,.62,.70));c.restore()
    c.move_to(x-150,y-290);c.line_to(x-95,y-290);c.line_to(x-175,y-120);c.line_to(x-190,y-120);c.close_path();c.set_source_rgba(1,1,1,.16);c.fill();line(c,[(x-150,y-28),(x+150,y-28)],16,(1,1,1))
TI=[(21,190,118,(1,.66,.76)),(21.6,142,108,(1,.90,.52)),(22.2,95,98,(.60,.84,1))]
def cake(c,x,t,lit,blow):
    y=TY;el(c,x,y+2,235,24,(.3,.15,.1),.22);el(c,x,y-12,225,24,(.86,.90,.97));el(c,x,y-18,205,18,(1,1,1));b=y-22
    for i,(T0,w,hh,col) in enumerate(TI):
        if t<T0-.35: break
        dy=-760*(1-bnc(P(t,T0-.35,T0+.35))) if t<T0+.35 else 0;q=squash(t,T0-.09,.13);top=b-hh*(1-q);ww=w*(1+q*.6)
        c.save();c.translate(0,dy);rr(c,x-ww,top,2*ww,b-top,20);lin(c,top,b,lt(col,.22),dk(col,.06));c.fill();el(c,x,top+9,ww-4,17,lt(col,.55))
        k=sm(P(t,23.3+.12*i,23.9+.12*i))
        if k>0:
            c.move_to(x-ww-3,top+14);c.curve_to(x-ww,top-15,x+ww,top-15,x+ww+3,top+14);n=7-i;st=2*(ww+3)/n;xx=x+ww+3
            for j in range(n): dd=(24+22*((j*3+i)%3))*k;c.curve_to(xx,top+14+dd*1.4,xx-st,top+14+dd*1.4,xx-st,top+14);xx-=st
            c.close_path();c.set_source_rgb(*((1,1,1) if i!=1 else (.98,.56,.70)));c.fill()
        for dx,v,cc,rot,ts in SPR:
            if abs(dx)<ww-16 and int(v*2.99)==i and t>ts+.42: line(c,[(x+dx-7*math.cos(rot),top+46+(b-top-62)*((v*2.99)%1)-7*S(rot)),(x+dx+7*math.cos(rot),top+46+(b-top-62)*((v*2.99)%1)+7*S(rot))],8,cc)
        if t>26.1:
            for j in range(5-i):
                kk=back(P(t,26.2+.07*j+.15*i,26.5+.07*j+.15*i))
                if kk>0 and i<2 and abs(j-(4-i)/2)>=.9: px=x-ww+22+(2*ww-44)*j/(4-i);el(c,px,top-13*kk,17*kk,17*kk,(.93,.20,.30));el(c,px-5,top-18*kk,5*kk,6*kk,(1,.75,.8))
        c.restore();b=top+(6 if dy==0 else 0)
        if dy!=0 and i<2: b=y-22-sum(h for _,_,h,_ in TI[:i+1])
    for j,T0 in enumerate((27,27.6,28.2)):
        k=back(P(t,T0,T0+.3))
        if k>0:
            px=x-46+46*j;py=b-2;h=78*k;rr(c,px-9,py-h,18,h,7);c.set_source_rgb(*[(.98,.45,.52),(.45,.80,.55),(.70,.55,.98)][j]);c.fill()
            for q in(.3,.6): line(c,[(px-8,py-h*q),(px+8,py-h*q-9)],6,(1,1,1))
            f=P(t,T0+.25,T0+.5)*(1-P(t,34.5+.1*(2-j),34.75+.1*(2-j)))
            if f>0:
                g=C.RadialGradient(px,py-h-24,4,px,py-h-24,120);g.add_color_stop_rgba(0,1,.85,.4,.55*f);g.add_color_stop_rgba(1,1,.8,.3,0);c.set_source(g);c.arc(px,py-h-24,120,0,2*PI);c.fill()
                ln=-34*blow+3*S(t*17+j);c.move_to(px-11*f,py-h-12);c.curve_to(px-15*f,py-h-30*f,px+ln-3,py-h-42*f,px+ln,py-h-60*f);c.curve_to(px+ln+6,py-h-38*f,px+15*f,py-h-28*f,px+11*f,py-h-12);c.close_path();c.set_source_rgb(1,.60,.12);c.fill();el(c,px+ln*.15,py-h-20,6*f,11*f,(1,.95,.6))
            if t>34.8:
                for q in range(3):
                    u=(t-34.8-.2*q)/1.1
                    if 0<u<1: el(c,px-20*u+8*S(6*u+q),py-h-20-110*u,8+12*u,8+12*u,(.8,.8,.85),.5*(1-u))
def frame(c,t):
    D.blink=blink;kitchen(c,t)
    dim=sm(P(t,28.6,29.2))*(1-sm(P(t,34.7,35.1)))
    bunting(c,back(P(t,28.4,29)) if t>28.4 else 0,t)
    # who is where
    plx=key(t,[(0,(-200,)),(.9,(255,)),(40,(255,))])[0]
    h=0;sq=0;look=(0,0);m="smile";arms=.2*S(t*4);tilt=0
    if t<.9: h=80*abs(S(t*10));m="open"
    elif t<2.2: m="open";arms=1.6+.3*S(t*13)
    elif t<4.6: look=(.7,-1)
    elif t<6.9: look=(1,-.4)
    elif t<7.75: m="o" if t<7.35 else "open";tilt=.12*S(t*30)*(t<7.35);h=jump(t,7.3,.4,60);look=(1,0)
    elif t<12.4: look=(1,-.3);m="open" if t>10 else "smile"
    elif t<16.4: m="open";arms=.9+.25*S(t*10);look=(1,.2);tilt=.05*S(t*10)
    elif t<19.7: look=(1,.3);m="o" if t>18.4 else "smile"
    elif t<20.7: h=jump(t,19.8,.6,120);m="joy";arms=1.8
    elif t<28.5:
        look=(1,-.5);m="open";arms=.4
        for a in(21,21.6,22.2,27,27.6,28.2): h+=jump(t,a,.45,45)
        if 23.9<t<26: arms=1.7+.4*S(t*16);m="joy"
    elif t<29.6: look=(1,0);m="o";arms=.2
    elif t<34.2: h=jump(t,29.75,.6,110);m="open";arms=1.7+.2*S(t*9);look=(1,-.2)
    else: h=60*abs(S(PI*t/.6)) if t>35 else 0;m="joy" if t>35 else "o";arms=1.8+.3*S(t*11)
    white=P(t,6.9,7.05)*(1-P(t,7.35,7.75));pc=mix(SKY,(.97,.97,1),.85*white)
    hop=lambda ph:(50*abs(S(PI*t/.6+ph)) if t>35 else jump(t,29.7,.6,100)+(18*abs(S(t*7+ph)) if 12.6<t<16.2 else 0)+jump(t,19.8+.1*ph,.6,90))
    fm="open" if t>19.7 or 12.6<t<16.2 or 7.8<t<9.8 else "smile"
    at(c,82,TY+14,.8,lambda:(frog(c,0,0,hop(1),t,0,fm),party(c,0,-hop(1)-158,0,ORG) if t>28.9 else None))
    def P_(): plip(c,0,0,h,pc,t,sq,look,m,arms,tilt);c.save();c.translate(0,-h-150);c.rotate(tilt);c.translate(0,150);chef(c);c.restore()
    at(c,plx,TY+16,.92,P_)
    bx=lerp(900,845,sm(P(t,28.4,29)));at(c,bx,TY+14,.95,lambda:(berry(c,0,0,hop(2),t,0,fm if t>4.8 else "smile"),party(c,30,-hop(2)-190,.25,BLU) if t>28.9 else None))
    if t>29.2:                                   # birthday duck
        dx=lerp(1300,970,sm(P(t,29.2,29.9)));dh=jump(t,29.95,.55,130)+(14*abs(S(t*10)) if t<29.9 else 0)+(55*abs(S(PI*t/.6+.5)) if t>35.2 else 0);bl=S(PI*P(t,34.2,34.9))
        at(c,dx-26*bl,TY+22,.95,lambda:(duck(c,0,0,dh,t,0,1 if 30<t<31 else (.7*bl if bl>0 else (.5*abs(S(t*8)) if t>35 else 0)),-.10*bl,.5*abs(S(t*12)) if 29.9<t<31.2 or t>35 else 0),party(c,-40,-dh-236,-.12,PINK)))
        if bl>.1:
            for i in range(9): u=(t*2.4+i/9)%1;el(c,lerp(870,640,u),1235-75*u+16*S(i*2.4),9*(1-u)+4,6*(1-u)+3,(1,1,1),.8*(1-u)*bl)
    table(c)
    bcol=mix((.98,.97,.94),(1,.88,.56),P(t,10.4,14));lvl=sm(P(t,6,6.8))*.35+sm(P(t,8.2,9.8))*.3+P(t,10.6,11.8)*.35
    bwx=lerp(580,1500,sm(P(t,16.4,17.1)))+lerp(900,0,sm(P(t,4.2,4.9)))
    if 4.1<t<17.1:
        mk=1 if 12.5<t<16.2 else 0;bowl(c,bwx,t,lvl,mk,bcol);bowl_front(c,bwx,lvl,bcol,t,mk)
    if 5<t<7.2:                                  # 1 flour
        q=key(t,[(5,(900,1230,0)),(5.6,(690,1010,-.3)),(5.9,(680,1010,-2.1)),(6.75,(680,1010,-2.2)),(7.2,(1250,900,0))]);bag(c,*q)
        for i in range(60):
            u=(t-5.92-.013*i)/.33
            if 0<u<1: el(c,600+16*S(i*2.1),lerp(1090,1300,u*u),12+6*S(i),12+6*S(i),(1,1,.98),.95)
    if 6.85<t<8:
        u=(t-6.85)/1.15
        for i in range(16): a=i*PI/8;el(c,470+(60+330*u**.6)*math.cos(a),1230+(40+230*u**.6)*S(a)-60*u,95*(1-u*.35),85*(1-u*.35),(1,1,1),.85*(1-u))
    for i in(0,1):                               # 2 milk
        a=7.9+1.05*i
        if a-.3<t<a+1.2:
            q=key(t,[(a-.3,(-120 if i==0 else 1200,1150,0)),(a+.15,(700,1080,0)),(a+.3,(690,1080,-.95)),(a+.8,(690,1080,-1.0)),(a+1.2,(1250,1000,0))]);jug(c,*q);f=P(t,a+.28,a+.4)*(1-P(t,a+.72,a+.85))
            if f>0: c.move_to(612,1115);c.curve_to(585,1140,580,1210,580,1305);c.set_line_width(28*f);c.set_line_cap(1);c.set_source_rgb(1,1,1);c.stroke()
    for i in(0,1,2):                             # 3 eggs
        a=10.2+.6*i;u=P(t,a-.45,a+.1)
        if 0<u<1: egg(c,lerp(930,580,u),lerp(1300,1250,u)-4*300*u*(1-u),46,-9*u)
        d=t-a-.1
        if 0<=d<.5:
            for s_ in(-1,1): c.save();c.translate(580+s_*(40+190*d),1230-160*d+700*d*d);c.rotate(s_*(1+7*d));c.scale(.8,1);c.arc(0,0,42,PI*.95,PI*2.05);c.close_path();c.restore();c.set_source_rgba(1,.91,.80,1-d*2);c.fill()
            el(c,580,1270+60*d,34,30,YEL,1-d*2)
    if 12.6<t<16.3:                              # batter drops
        for i in range(22):
            u=((t*1.1+i*.137)%1);a=-PI*(.15+.7*((i*.37)%1));vx=430*math.cos(a);el(c,580+vx*u,1300-560*u+900*u*u-60,9+i%5,9+i%5,(1,.88,.56),1-max(0,u-.8)*5)
    if 16.6<t<20.9:
        ox=lerp(-700,570,sm(P(t,16.7,17.3)))+lerp(0,1000,sm(P(t,20.2,20.8)));sh=5*S(t*40)*(19.7<t<20.1);oven(c,ox+sh,t,P(t,17.3,17.8)*(1-P(t,19.8,20)),sm(P(t,17.6,19.7)),0)
        if 19.8<t<20.7:
            for i in range(7): u=P(t,19.8+.05*i,20.6);el(c,ox-150+50*i,1090-150*u,26+22*u,24+20*u,(1,1,1),.7*(1-u))
    if t>20.5:
        cxx=lerp(-400,CX,sm(P(t,20.5,20.95)));cake(c,cxx,t,1,S(PI*P(t,34.2,35)))
        for dx,v,cc,rot,ts in SPR:
            u=(t-ts)/.45
            if 0<u<1: x=CX+dx;y=lerp(620,1180+260*v,u*u);line(c,[(x-9*math.cos(rot+8*u),y-9*S(rot+8*u)),(x+9*math.cos(rot+8*u),y+9*S(rot+8*u))],9,cc)
    if dim>0:
        g=C.RadialGradient(CX,1090,150,CX,1150,900);g.add_color_stop_rgba(0,.16,.08,.30,.06*dim);g.add_color_stop_rgba(1,.14,.08,.32,.62*dim);c.set_source(g);c.paint()
    if t>34.8:
        for x0,y0,v,cc,p,s in CF:
            yy=y0+v*(t-34.8)*1.7
            if -30<yy<H: c.save();c.translate(x0+40*S(t*2+p),yy);c.rotate(t*3+p);c.scale(1,abs(S(t*4+p))+.15);c.rectangle(-s,-s*.6,2*s,1.2*s);c.set_source_rgb(*cc);c.fill();c.restore()
    if 2.2<t<4.7:                                # idea: a cake for duck
        k=back(P(t,2.2,2.55))*(1-sm(P(t,4.4,4.7)))
        if k>0:
            el(c,455,1130,15*k,15*k,(1,1,1));el(c,500,1080,26*k,26*k,(1,1,1));c.save();c.translate(690,880);c.scale(k,k);el(c,0,0,285,185,(1,1,1))
            c.save();c.scale(.40,.40);c.translate(-CX-230,-TY+330);cake(c,CX,30,1,0);c.restore();at(c,130,95,.72,lambda:duck(c,0,0,0,t,0,0));c.restore()
    R6=[RED,ORG,YEL,GRN,BLU,PUR]
    word(c,"Plip bakes",t,.4,4.6,[SKY],155,330);word(c,"a CAKE!",t,.9,4.6,R6,215,540)
    for a,b,n,w_,col in((5.2,7.4,"1","bag of flour",ORG),(7.7,9.9,"2","cups of milk",BLU),(10,12.3,"3","eggs",(1,.66,.12))): word(c,n,t,a,b,[col],310,400);word(c,w_,t,a+.15,b,[col],170,585)
    word(c,"MIX! MIX!",t,12.6,16.2,[PUR,RED,GRN],190,520);word(c,"BAKE",t,17.1,19.6,[ORG],280,520);word(c,"DING!",t,19.8,20.8,[YEL],280,520)
    word(c,"Sprinkles!",t,23.8,26.6,R6,200,500)
    for i,a in enumerate((27,27.6,28.2)): word(c,str(i+1),t,a,a+.58,[[RED,GRN,PUR][i]],320,520)
    word(c,"SURPRISE!",t,29.7,32.2,R6,200,500);word(c,"Make a wish!",t,32.4,34.4,[(1,.85,.4)],170,500)
    word(c,"Happy",t,35,39,R6,200,380);word(c,"BIRTHDAY!",t,35.3,39,[PUR,BLU,GRN,YEL,ORG,RED],200,570)
if __name__=="__main__":
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    if A[1]=="still":
        for v in A[2:]: frame(c,float(v));s.write_to_png(f"n_{float(v):05.1f}.png")
    else:
        a,b,out=float(A[1]),float(A[2]),A[3]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","tmp_"+out],stdin=subprocess.PIPE)
        for i in range(round(a*30),round(b*30)): frame(c,i/30);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();assert p.wait()==0;os.rename("tmp_"+out,out)
