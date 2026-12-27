import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at,key,cone
SKY=(.16,.60,1);rnd=random.Random(3)
ST=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(2,6),rnd.uniform(0,6),rnd.uniform(.4,1)) for _ in range(130)]
CL=[(rnd.uniform(0,W),rnd.uniform(-2600,300),rnd.uniform(.8,1.8)) for _ in range(12)]
CR=[(130,1660,95),(480,1790,130),(900,1720,110),(700,1590,60),(260,1540,50),(1010,1560,45)]
R6=[RED,ORG,YEL,GRN,BLU,PUR]
def bubble(c):
    c.arc(0,-190,205,0,2*PI);c.set_source_rgba(.85,.95,1,.20);c.fill_preserve();c.set_line_width(9);c.set_source_rgba(1,1,1,.85);c.stroke()
    c.set_line_width(15);c.set_line_cap(1);c.arc(0,-190,172,PI*1.12,PI*1.36);c.set_source_rgba(1,1,1,.8);c.stroke();rr(c,-92,-16,184,28,14);c.set_source_rgb(.95,.96,1);c.fill();rr(c,-92,-16,184,28,14);c.set_line_width(4);c.set_source_rgb(.7,.75,.88);c.stroke()
def astro(c,x,y,h,t,sq,look,m,arms,tilt,k): at(c,x,y,k,lambda:(plip(c,0,0,h,SKY,t,sq,look,m,arms,tilt),c.translate(0,-h),bubble(c)))
def rocket(c,x,y,t,fl,plipin,legs,k=1):
    def f():
        if fl>0:
            for w,l,col in((78,250,(1,.45,.12)),(54,185,(1,.75,.20)),(28,110,(1,.97,.75))):
                L=l*fl*(1+.14*S(t*47+w));c.move_to(-w,-6);c.curve_to(-w*1.15,L*.5,-14,L*.8,0,L);c.curve_to(14,L*.8,w*1.15,L*.5,w,-6);c.close_path();c.set_source_rgb(*col);c.fill()
        for d in(-1,1):
            if legs>0: line(c,[(d*80,-70),(d*170,-70+92*legs)],17,(.62,.66,.76));el(c,d*170,-66+92*legs,34*legs,11*legs,(.5,.54,.64))
            c.move_to(d*92,-235);c.curve_to(d*195,-180,d*205,-80,d*190,-10);c.curve_to(d*150,-60,d*110,-62,d*80,-60);c.close_path();c.set_source_rgb(.93,.28,.30);c.fill()
        rr(c,-62,-40,124,44,12);c.set_source_rgb(.45,.49,.60);c.fill()
        c.move_to(-92,-40);c.curve_to(-138,-250,-108,-440,0,-585);c.curve_to(108,-440,138,-250,92,-40);c.close_path()
        g=C.LinearGradient(-125,0,125,0);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(.55,.95,.96,1);g.add_color_stop_rgb(1,.74,.79,.90);c.set_source(g);c.fill_preserve()
        c.save();c.clip();c.rectangle(-200,-620,400,175);c.set_source_rgb(.93,.28,.30);c.fill();c.rectangle(-200,-130,400,36);c.set_source_rgb(1,.78,.2);c.fill();c.restore()
        c.arc(0,-310,86,0,2*PI);c.set_source_rgb(1,.78,.2);c.fill();c.arc(0,-310,70,0,2*PI);c.set_source_rgb(.30,.62,.92);c.fill_preserve();c.save();c.clip()
        if plipin: at(c,0,-240,.46,lambda:plip(c,0,0,3*abs(S(t*8)),SKY,t,0,(0,-.4),"o" if 9.6<t<11 else "open",1.7+.3*S(t*12),0))
        c.restore();c.set_line_width(10);c.set_line_cap(1);c.arc(0,-310,58,PI*1.1,PI*1.4);c.set_source_rgba(1,1,1,.7);c.stroke()
        for i in range(3): el(c,-52+52*i,-172,9,9,(.65,.70,.82))
    at(c,x,y,k,f)
def planet(c,x,y,r,col,t,ring=False,stripes=False,ph=0):
    if ring: c.save();c.translate(x,y);c.rotate(-.3);c.scale(1,.28);c.arc(0,0,r*1.62,PI,2*PI);c.restore();c.set_line_width(r*.2);c.set_line_cap(0);c.set_source_rgb(1,.86,.62);c.stroke()
    c.arc(x,y,r,0,2*PI);shade(c,col,x,y,r);c.fill_preserve();c.save();c.clip()
    if stripes:
        for i in range(4): el(c,x,y-r*.7+r*.45*i,r*1.1,r*.10,lt(col,.35),.7,-.15)
    else:
        for a,b,q in((-.5,-.55,.18),(.55,-.4,.13),(.35,.6,.2),(-.6,.5,.12)): el(c,x+a*r,y+b*r,q*r,q*r,dk(col,.13))
    c.restore();face(c,x,y,r/105,t,ph,(0,0),"open")
    if ring: c.save();c.translate(x,y);c.rotate(-.3);c.scale(1,.28);c.arc(0,0,r*1.62,0,PI);c.restore();c.set_line_width(r*.2);c.set_source_rgb(1,.90,.70);c.stroke()
def moonie(c,x,y,k,t,h,m,arms):
    col=(.74,.56,.98)
    def f():
        for d in(-1,1): line(c,[(d*34,-150),(d*58,-222+6*S(t*6+d))],9,dk(col,.15));el(c,d*58,-228+6*S(t*6+d),17,17,(1,.85,.35));line(c,[(d*84,-88),(d*130,-88-60*arms)],24,dk(col,.10));el(c,d*36,-8,32,16,dk(col,.2))
        c.save();c.translate(0,-88);c.scale(102,86);c.arc(0,0,1,0,2*PI);c.restore();shade(c,col,0,-88,100);c.fill()
        for a,b in((-60,-130),(66,-120),(0,-160)): el(c,a,b,9,7,lt(col,.4))
        el(c,0,-112,34,36*blink(t,.8),(1,1,1));el(c,0,-110,20,23*blink(t,.8),(.16,.12,.25));el(c,-7,-119,8,8,(1,1,1))
        for d in(-1,1): el(c,d*58,-86,14,9,(1,.5,.65),.6)
        if m=="open": c.arc(0,-66,24,0,PI);c.close_path();c.set_source_rgb(.45,.1,.25);c.fill()
        else: c.set_line_width(7);c.set_line_cap(1);c.arc(0,-74,18,PI*.15,PI*.85);c.set_source_rgb(.25,.12,.35);c.stroke()
    at(c,x,y-h,k,f)
def frame(c,t):
    D.blink=blink;up=P(t,10.8,13.4);alt=sm(P(t,11.4,15));cam=2300*up*up
    lin(c,0,1500,mix((.30,.70,.99),(.05,.05,.18),alt),mix((.86,.96,1),(.20,.13,.42),alt));c.paint()
    scr=0 if t<11 else 420*(min(t,21.5)-11)
    if alt>0:
        for x,y,r,p,v in ST: el(c,x,(y+scr*v)%H,r,r,(1,1,.9),alt*(.55+.45*S(t*3+p)))
    if t<16:
        for x,y,s in CL: cloud(c,(x+8*t)%1300-110,y+cam*1.05+ (0 if t>10.8 else 0),s,1) if y+cam*1.05>-150 and y+cam*1.05<H+150 and (t>10.8 or y>-100) else None
    if t<13.4:                                       # launch pad
        c.save();c.translate(0,cam);lin(c,1300,1950,(.60,.86,.52),(.36,.68,.42));hill(c,[1330,1270,1320,1280,1330],0);c.fill();lin(c,1500,2000,(.80,.82,.88),(.62,.65,.74));rr(c,250,1505,860,700,40);c.fill()
        for i in range(9): c.save();c.rectangle(270+96*i,1512,48,18);c.set_source_rgb(1,.78,.2);c.fill();c.restore()
        for i in range(8): line(c,[(935,1505-95*i),(1030,1505-95*(i+1))],9,(.90,.36,.34))
        for x in(935,1030): line(c,[(x,1505),(x,740)],16,(.93,.42,.38))
        line(c,[(935,1190),(790,1190)],22,(.93,.42,.38)) if t<8.4 else line(c,[(935,1190),(935+0,1060)],22,(.93,.42,.38))
        cone(c,330,1560,.9)
        j=lambda p:55*abs(S(PI*t/.6+p)) if t>9 else 12*abs(S(t*4+p))
        at(c,120,1700,.95,lambda:berry(c,0,0,j(0),t,0,"open"));at(c,940,1770,.95,lambda:duck(c,0,0,j(1),t,0,.6 if t>10.8 else 0,0,.4*abs(S(t*9))));at(c,390,1800,.95,lambda:frog(c,0,0,j(.5),t,0,"open"));c.restore()
    # planets
    for a,b,x,r,col,rg,sp in((15.2,19.6,235,135,(1,.62,.42),True,False),(17,21.2,850,115,(.40,.82,.80),False,True),(19,22.4,200,80,(1,.55,.70),False,False)):
        if a<t<b: planet(c,x+18*S(t+x),lerp(-260,2150,(t-a)/(b-a)),r,col,t,rg,sp,x)
    for a,x in((15.6,900),(18.2,300),(20.1,1000)):   # shooting stars
        u=(t-a)/.9
        if 0<u<1:
            for i in range(14): el(c,x-620*u+20*i,250+420*u-14*i,12-.8*i,12-.8*i,(1,.96,.65),1-i/14)
    land=sm(P(t,21,23.6))
    if t>20.8:
        gy=lerp(1100,0,land);E=sm(P(t,22.5,24.5));planet(c,250,lerp(-300,250,E),105,(.28,.60,.98),t,False,False,1)
        c.save();c.translate(0,gy);lin(c,1400,1950,(.95,.93,.86),(.68,.67,.76));hill(c,[1470,1430,1462,1436,1475],0);c.fill()
        for x,y,r in CR: el(c,x,y,r,r*.30,(.62,.61,.70));el(c,x,y+r*.05,r*.88,r*.23,(.78,.76,.80))
        c.restore()
    # rocket
    if t<10.8: rx,ry=640+(5*S(t*70) if t>8.4 else 0),1500;k=1;fl=P(t,9.8,10.6)*.45;lg=1
    elif t<21: rx=lerp(640,540,sm(P(t,11,13.5)))+35*S((t-11)*1.4)*P(t,13,15);ry=lerp(1500,1330,sm(P(t,10.8,13)))+16*S(t*5);k=1;fl=1.1;lg=1-P(t,11,11.6)
    else: rx=lerp(540+35*S(14),785,land);ry=lerp(1330,1490,land)-160*S(PI*land);k=lerp(1,.86,land);fl=(1-P(t,23.4,23.7));lg=P(t,21.6,22.4)
    if fl>0 and(t>9.8):
        n=26
        if t<12.6 or 22.8<t<24:
            for i in range(n):
                q=((t*1.3+i/n)%1);w=P(t,9.8,10.8)*(1-P(t,11.8,12.6)) if t<13 else P(t,22.8,23.3)*(1-P(t,23.6,24));gy=1500+cam if t<13 else 1490;s_=1 if i%2 else -1;el(c,(640 if t<13 else 785)+s_*(40+430*q),gy+20-90*q*(1-q)*2+10*S(i),(46+70*q)*w,(40+60*q)*w,(1,1,1) if t<13 else (.90,.88,.86),.8*(1-q))
    rocket(c,rx,ry,t,fl,4.35<t<24.6,lg,k)
    # Plip on the ground / jump into the rocket
    if t<4.35:
        x=lerp(-160,330,sm(P(t,0,1.1)));y=1640;h=(80*abs(S(t*10)) if t<1.1 else 0);kk=.92
        if t>3.5: u=P(t,3.5,4.35);x,y,kk=lerp(330,640,u),lerp(1640,1262,u),lerp(.92,.42,u);h=4*330*u*(1-u)
        astro(c,x,y,h/kk,t,squash(t,1.1,.12),(.6,-.8) if 1.8<t<3.4 else (0,0),"open",1.6+.3*S(t*12) if 1<t<2.2 or t>3.4 else .3,0,kk)
    if t>24.6:                                       # on the moon
        if t>26.9:
            f=back(P(t,26.9,27.3));line(c,[(585,1600),(585,1600-340*f)],12,(.9,.92,1));w=8*S(t*4)
            for i,cc in enumerate(R6): yy=1600-340*f+17*i;c.move_to(589,yy);c.curve_to(635,yy-14+w,675,yy+14-w,717,yy+w);c.line_to(717,yy+18+w);c.curve_to(675,yy+32-w,635,yy+4+w,589,yy+18);c.close_path();c.set_source_rgb(*cc);c.fill()
        mk=back(P(t,28.2,28.7))
        if mk>0:
            hh=jump(t,30.05,1.0,200)+(jump(t,31.4+0,1.1,260)+jump(t,32.6,1.1,260)+jump(t,33.8,1.1,260));c.save();c.rectangle(0,0,W,1668);c.clip() if t<28.8 else c.new_path();moonie(c,150,1665+150*(1-mk),1.05,t,hh,"open" if t>29.2 else "smile",1 if t>30 else .2+.2*S(t*9));c.restore()
        u=P(t,24.6,25.7);x,y,kk=lerp(785,430,u),lerp(1330,1680,u),lerp(.42,.92,u);h=4*230*u*(1-u) if u<1 else 0
        for a in(25.9,): h+=jump(t,a,1.5,430)
        h+=jump(t,30.05,1.0,200)+jump(t,31.4,1.1,330)+jump(t,32.6,1.1,330)+jump(t,33.8,1.1,330)
        sq=sum(squash(t,a,.12) for a in(25.7,27.4,31.05,32.5,33.7,34.9));m="open";look=(0,0);arms=1.6+.25*S(t*6);tl=.10*S(t*3) if h>0 else 0
        if 27.5<t<29.2: look=(-1,.1);m="o" if t<28.9 else "open";arms=.4
        astro(c,x,y,h/kk,t,sq,look,m,arms,tl,kk)
        for a,xx in((25.7,430),(27.4,430),(31.05,430),(32.5,430),(33.7,430)):
            d=t-a
            if 0<d<.8:
                for i in range(10): el(c,xx+(i-4.5)*34*(1+2*d),1690-70*d*(1+.3*S(i*3)),17*(1-d/.8),12*(1-d/.8),(.95,.93,.88),.8)
    word(c,"Plip flies to",t,.4,3.9,[(1,.55,.18)],150,330);word(c,"the MOON!",t,.9,3.9,R6,205,540)
    for i in range(5): word(c,str(5-i),t,4.8+1.2*i,5.95+1.2*i,[R6[i]],430,560)
    word(c,"BLAST OFF!",t,10.8,14.2,[RED,ORG,YEL],210,480);word(c,"SPACE!",t,16,18.8,[(.6,.85,1),(1,.8,.95),(1,.92,.5)],240,440)
    word(c,"MOON",t,23.6,25.8,[(1,.90,.55)],270,560)
    for a in(25.95,): word(c,"BOING!",t,a,27.6,[(.55,.85,1)],230,560)
    word(c,"Hello!",t,28.8,31.2,[(.80,.62,1)],240,560);word(c,"New friends!",t,31.5,34.2,R6,180,560);word(c,"Bye-bye!",t,34.3,37,[YEL,(1,.6,.7),(.5,.85,1)],210,560)
if __name__=="__main__": run.main(frame,A)
