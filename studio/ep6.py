import sys,random
A=sys.argv[:];sys.argv=["x"]
import draw as D, run
from draw import *
from ep3 import rr,box,line,at,key
SKY=(.16,.60,1);LX,LY=300,1290
R6=[RED,ORG,YEL,GRN,BLU,PUR];COL=dict(plip=BLU,duck=(1,.66,.08),berry=RED,frog=GRN,whale=(.30,.45,.92))
# every hiccup: time, who
HIC=[(2.4,"plip"),(4.2,"plip"),(5.4,"plip"),(9.0,"plip"),(15.0,"duck"),(16.2,"berry"),(17.4,"frog")]
seq=["frog","berry","duck","plip"]
HIC+=[(19.2+.6*i,seq[i%4]) for i in range(6)]+[(22.8,"frog"),(22.8,"duck"),(23.4,"berry"),(23.4,"plip")]
BIG=26.4
POS=dict(plip=(560,1590,1.0),frog=(190,1660,.95),berry=(880,1530,.95),duck=(900,1745,.95))
def hop(w,t):
    h=sum(jump(t,a,.5,150 if a<14 else 120) for a,n in HIC if n==w);q=sum(squash(t,a+.5,.16)-.18*S(PI*P(t,a-.16,a+.02)) for a,n in HIC if n==w);return h,q
def scene(c,t):
    lin(c,0,1300,(.40,.78,1),(.93,.98,1));c.paint()
    c.save();c.translate(890,210);c.rotate(t*.3)
    for i in range(10): c.rotate(PI/5);line(c,[(0,-112),(0,-140-7*S(t*4+i))],18,YEL)
    c.restore();c.save();c.translate(890,210);c.arc(0,0,94,0,2*PI);shade(c,YEL,0,0,94);c.fill();face(c,0,-8,.58,t,1,(-.4,.6),"open" if t>BIG else "smile");c.restore()
    for x,y,s,v in[(200,230,1,9),(560,150,.7,12),(420,760,.8,8),(1000,700,.7,10)]: cloud(c,(x+v*t+200)%(W+400)-200,y,s,1)
    lin(c,1000,1400,(.62,.86,.62),(.48,.78,.52));hill(c,[1090,1030,1110,1040,1090],0);c.fill()
    # tree
    box(c,905,860,74,470,20,(.62,.42,.28));
    for x,y,r in((850,850,120),(1010,820,140),(930,720,140),(940,900,130)): c.arc(x,y,r,0,2*PI);shade(c,(.40,.74,.36),x,y,r);c.fill()
    for x,y in((840,820),(930,690),(1020,860),(900,920),(985,760)): el(c,x,y,17,18,RED);el(c,x-5,y-6,5,5,(1,.75,.75))
    lin(c,1200,1920,(.66,.88,.50),(.38,.70,.38));hill(c,[1235,1215,1230,1212,1236],0);c.fill()
    el(c,LX,LY+6,300,78,(.30,.60,.38));el(c,LX,LY,288,68,(.42,.76,.98))
    for i in range(3):
        q=(t*.4+i/3)%1;c.save();c.translate(LX,LY);c.scale(1,.24);c.arc(0,0,60+210*q,0,2*PI);c.restore();c.set_line_width(4);c.set_source_rgba(1,1,1,.5*(1-q));c.stroke()
    for i,(x,y) in enumerate([(50,1440),(690,1330),(1030,1390),(60,1850),(420,1870),(1000,1890),(720,1880)]): flower(c,x,y,1,t+20,i)
    # picnic blanket
    P4=[(250,1530),(830,1530),(960,1790),(120,1790)]
    c.move_to(*P4[0]);[c.line_to(*p) for p in P4[1:]];c.close_path();c.set_source_rgb(1,.97,.95);c.fill_preserve();c.save();c.clip()
    for i in range(0,9,2): u,v=i/9,(i+1)/9;c.move_to(lerp(250,830,u),1530);c.line_to(lerp(250,830,v),1530);c.line_to(lerp(120,960,v),1790);c.line_to(lerp(120,960,u),1790);c.close_path();c.set_source_rgba(.95,.35,.38,.55);c.fill()
    for y,h in((1545,38),(1625,45),(1715,52)): c.rectangle(0,y,W,h);c.set_source_rgba(.95,.35,.38,.42);c.fill()
    c.restore()
def basket(c,x,y):
    c.set_line_width(16);c.set_source_rgb(.72,.48,.26);c.arc(x,y-70,72,PI,2*PI);c.stroke();box(c,x-92,y-78,184,86,18,(.84,.60,.34))
    for i in range(5): line(c,[(x-74+37*i,y-68),(x-74+37*i,y)],6,(.70,.46,.25))
    for dx,col in((-45,RED),(5,ORG),(48,RED)): el(c,x+dx,y-86,27,26,col);el(c,x+dx-8,y-95,7,7,(1,.8,.75))
def glass(c,x,y,k,lvl,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k)
    if lvl>0: rr(c,-36,-8-96*lvl,72,96*lvl+8,10);c.set_source_rgb(.45,.78,1);c.fill()
    c.move_to(-46,-116);c.line_to(-38,4);c.line_to(38,4);c.line_to(46,-116);c.close_path();c.set_source_rgba(.85,.95,1,.40);c.fill_preserve();c.set_line_width(6);c.set_source_rgba(1,1,1,.95);c.stroke();line(c,[(10,-10),(42,-170)],10,(1,.45,.5));c.restore()
def fly(t,i):                                   # giant hiccup: everybody goes up, then falls down
    u=t-BIG-.12
    if u<0: return 0,0
    T_=2.0+.12*i
    if u<T_: x=u/T_;return 4*(1000+70*i)*x*(1-x),2*PI*sm(x)*(1 if i%2 else -1)
    return 0,0
def frame(c,t):
    D.blink=blink
    shake=12*S(t*60)*(1-P(t,BIG+.1,BIG+.9)) if t>BIG else 0
    c.save();c.translate(shake,0);scene(c,t)
    # whale takes a deep breath, then the giant hiccup
    br=sm(P(t,24.1,26.1))*(1-P(t,BIG,BIG+.2));wk=1+.42*br;wh=0
    c.save();c.translate(LX-10,LY+18);c.scale(wk,wk);c.translate(-(LX-10),-(LY+18));whale(c,LX-10,LY-wh,1,t,"o" if 24.1<t<BIG else("open" if t>BIG or t<1 else "smile"));c.restore()
    if t>BIG:
        for i in range(120):
            u=(t-BIG-.006*i)/1.9
            if 0<u<1: a=-PI/2+.5*S(i*2.7);v=1500+300*S(i*5.1);x=LX-30+v*math.cos(a)*u*1.2;y=LY-180+v*S(a)*u*1.5+2300*u*u;r=(13+8*S(i))*(1-.4*u);el(c,x,y,r,r,mix(BLU,(.8,.95,1),(i%4)/4),.95)
    basket(c,430,1590 if t<BIG else 1590-fly(t,1)[0]*.4)
    o=[]
    for i,n in enumerate(("berry","plip","frog","duck")):
        x,y,k=POS[n];h,sq=hop(n,t);rot=0;m="smile";fh,fr=fly(t,i);h+=fh;rot=fr;sq+=squash(t,BIG+.12+2.0+.12*i,.24)
        his=[a for a,w in HIC if w==n]
        if any(a-.02<t<a+.45 for a in his): m="o"
        elif t>BIG and t<29.2: m="open"
        if n=="duck" and t<14:                    # sneaks up on Plip, then BOO
            x,y=key(t,[(10.2,(900,1745)),(12.3,(760,1600)),(13.4,(760,1600)),(14.2,(900,1745))]);h+=14*abs(S(t*8))*(10.2<t<12.3)+jump(t,12.6,.6,260);k=.95
        if n=="frog": 
            x=key(t,[(5.9,(190,)),(6.5,(300,)),(9.6,(300,)),(10.2,(190,))])[0];h+=jump(t,5.9,.6,90)+jump(t,9.6,.6,90)
            if 9.05<t<10: m="o"
        o.append((y,n,x,k,h,sq,rot,m))
    sh=shadow
    for y,n,x,k,h,sq,rot,m in sorted(o):
        if h>5 or n=='plip': sh(c,x,y+4,88 if n!='plip' else 115,h);D.shadow=lambda *a:None
        else: D.shadow=sh
        if n=="plip":
            big=sm(P(t,7.3,8.6))*(1-P(t,9.0,9.15));kk=k*(1+.40*big);look=(0,0);arms=.2*S(t*4);mm=m
            if t<2.3: arms=1.1;mm="open" if t<1.2 else "smile";look=(.3,.3)
            for a,w in HIC:
                if w=="plip" and a<t<a+.45: arms=2;mm="o"
                elif w=="plip" and a+.45<=t<a+1.0 and a<14: look=(0,1)
            if 7.2<t<8.7: mm="smile";arms=1.0;look=(-.6,.3)
            if 8.7<t<9: mm="o"
            if 10.2<t<12.6: mm="smile";look=(-.6,-.2) if t<12 else (0,0)
            if 12.62<t<13.5: h+=jump(t,12.62,.75,330);mm="o";arms=2
            if 13.5<t<14.9: mm="open" if t>14 else "smile";arms=1.6 if t>14 else .2;look=(S(t*5),0) if t<14 else (0,0)
            if 15<t<19: look=(1,.4) if t<17.3 else (-1,.3);mm="o" if t<18 else "smile"
            if 24.1<t<BIG: look=(-1,-.8);mm="o";arms=.3
            if BIG<t<29: arms=2;mm="open"
            if 29.2<t<30.6: look=(S(t*4),0)
            if t>30.6: mm="joy";arms=1.8+.3*S(t*12);h+=50*abs(S(PI*t/.6))
            at(c,x,y-h,kk,lambda:plip(c,0,0,0,SKY,t,sq,look,mm,arms,0),0) if rot==0 else at(c,x,y-h-150,kk,lambda:(c.translate(0,150),plip(c,0,0,0,SKY,t,sq,look,mm,arms,0)),rot)
            if t<2.1: glass(c,x+165,y-60-40*S(t*3),.9,1-P(t,.6,2))
            if 7.0<t<8.8: glass(c,x-190,y-90,.95,1-P(t,7.3,8.6),.25)
        else:
            if t>30.6: h+=50*abs(S(PI*t/.6+len(n)));m="open"
            fn={"berry":lambda:berry(c,0,0,0,t,sq,m),"frog":lambda:frog(c,0,0,0,t,sq,m,0,.999),"duck":lambda:duck(c,0,0,0,t,sq,1 if m in("o","open") else 0,0,.6*abs(S(t*13)) if m!="smile" else 0)}[n]
            at(c,x,y-h-(90 if rot else 0),k,lambda:(c.translate(0,90) if rot else None,fn()),rot)
            if n=="frog" and 5.9<t<7.0: glass(c,x+110,y-90-h,.95,1)
    D.shadow=sh
    # Plip's water fountain hits the frog
    if 9.0<t<9.9:
        for i in range(70):
            u=(t-9.0-.005*i)/.55
            if 0<u<1: r=11+7*S(i*2.3);el(c,lerp(500,300+90*S(i*1.9),u),lerp(1400,1540,u)-4*170*u*(1-u),r,r,mix((.35,.70,1),(.85,.96,1),(i%4)/4),.95)
    # little butterfly with the last tiny hiccup
    if t>28.9:
        u=P(t,28.9,29.7);bx,by=lerp(1150,600,sm(u)),lerp(700,1010,sm(u))-60*S(t*3)*(t<29.8)-jump(t,30.0,.4,70)
        for d in(-1,1):
            f=abs(math.cos(t*11));c.save();c.translate(bx,by);c.scale(.25+.75*f,1);el(c,d*34,-16,30,34,(1,.55,.75),1,d*.3);el(c,d*28,24,20,24,(1,.80,.35),1,-d*.3);c.restore()
        el(c,bx,by,9,34,(.3,.22,.4));el(c,bx,by-34,15,15,(.3,.22,.4));el(c,bx-5,by-37,4,5,(1,1,1));el(c,bx+5,by-37,4,5,(1,1,1))
    c.restore()
    for i,(a,n) in enumerate(HIC):
        if a>19 and i%2 and a>22.7: continue
        nxt=.62 if a>19 else 1.05;big_=a in(9.0,);word(c,"HIC!",t,a,a+nxt,[COL[n]],320 if big_ else 270,560 if a<19 else 540)
    word(c,"Gulp, gulp...",t,7.2,8.9,[(.35,.70,1)],170,520);word(c,"Shhh...",t,10.6,12.4,[PUR],190,520);word(c,"BOO!",t,12.6,14,[(1,.66,.08)],330,560)
    word(c,"All gone?",t,13.95,14.95,[GRN,BLU],180,520)
    word(c,"Uh-oh...",t,24.3,26.3,[(.45,.55,.98)],210,480);word(c,"HIIIC!",t,BIG,28.7,R6,330,560)
    word(c,"hic!",t,30.0,30.9,[(1,.45,.68)],130,820);word(c,"The end!",t,31.1,35,R6,210,520)
    word(c,"Plip has the",t,.1,2.3,[SKY],135,330);word(c,"HICCUPS!",t,.4,2.3,R6,205,520)
if __name__=="__main__": run.main(frame,A)
