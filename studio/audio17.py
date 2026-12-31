from synth import *
# Detective jazz: sneaky swing in D minor, 120 bpm, turns to D major when everybody shares.
# Reusable: vib() (vibraphone), walk() (double bass), brush(), ride(), snap() (finger snaps), wah() (muted trumpet), crunch(), click() (light switch), squeak(), scurry(), stomp(), boingy hat.
B=.5;D_=28.0;S=Song(D_,B,17);p=S.put
SW=2/3
def at_(b): i=int(b);x=b-i;return (i+(SW if abs(x-.5)<.01 else x))*B     # off beats are swung
def vib(m,d=1.1):t=T(d);w=2*np.pi*f(m)*t;return fade((np.sin(w)+.28*np.exp(-9*t)*np.sin(4*w)+.06*np.exp(-20*t)*np.sin(9.6*w))*np.exp(-3.6*t)*(1+.22*np.sin(2*np.pi*5.5*t)),.003)
def walk(m,d=.46):
    t=T(d);w=2*np.pi*f(m)*t;return fade((np.sin(w+.6*np.sin(w)*np.exp(-14*t))+.45*np.sin(2*w)*np.exp(-6*t)+.16*np.sin(3*w)*np.exp(-9*t))*np.exp(-3.4*t)+.25*lp(rng.normal(0,1,len(t)),14)*np.exp(-120*t),.004,.05)
def noise(d,k):return lp(rng.normal(0,1,int(d*SR)),k)
def brush(d=.17):t=T(d);return fade((noise(d,2)-noise(d,9))*np.sin(np.pi*t/d)**1.5,.01)*.5
def ride():t=T(.5);return fade(sum(np.sin(2*np.pi*x*t+i) for i,x in enumerate((3170,4230,5410,6780,7930)))*np.exp(-9*t)*.2+np.diff(rng.normal(0,1,len(t)+1))*np.exp(-30*t)*.2,.001)
def snap():t=T(.09);return fade(np.sin(2*np.pi*1750*t)*np.exp(-75*t)+.7*np.diff(rng.normal(0,1,len(t)+1))*np.exp(-60*t),.001)
def wah(m,d=.35,o=1):                                   # muted trumpet, the mouth opens
    t=T(d);w=2*np.pi*np.cumsum(f(m)*(1+.008*np.sin(2*np.pi*6*t)*np.minimum(1,t/.15)))/SR;c=500+1500*np.sin(np.pi*np.minimum(1,t/d*1.1))**1.2*o
    return fade(sum(np.sin(k*w)/k**.35*np.exp(-((k*f(m)-c)/480)**2) for k in range(1,11))*np.sin(np.pi*np.minimum(1,t/d+.12))**.5,.02,.05)*.5
def click(a,g=.4):
    for q,x in((0,2100),(.035,1300)):t=T(.03);p(fade(np.sin(2*np.pi*x*t)*np.exp(-150*t)+.5*rng.normal(0,1,len(t))*np.exp(-260*t),.0005,.005),a+q,g)
def crunch(a,g=.4,pan=0):
    for i in range(7):d=.05+.02*(i%3);t=T(d);p(fade((noise(d,3)*1.4)*np.exp(-45*t),.001,.01),a+i*.026+.004*(i*7%5),g*(1-.09*i),pan)
    p(sweep(260,110,.12,0,12),a,g*.5,pan)
def squeak(a,x=1500,g=.09,pan=0):p(sweep(x,x*1.45,.09,.02,4,.15),a,g,pan);p(sweep(x*1.35,x*1.05,.09,.02,5,.15),a+.10,g*.8,pan)
def scurry(a,n,d,g=.12,p0=0,p1=.6):
    for i in range(n):t=T(.03);p(fade(np.sin(2*np.pi*(900+170*(i%2))*t)*np.exp(-130*t),.001,.005),a+d*i/n,g,p0+(p1-p0)*i/n)
def gasp(a,g=.16):t=T(.32);p(fade((noise(.32,4)-noise(.32,20))*(t/.32)**1.4,.02,.04),a,g*1.5)
CH={'Dm':((38,41,45,48),(65,69,72,76)),'Gm':((43,46,50,46),(65,70,74,77)),'A7':((45,43,40,37),(61,67,70,76)),'E0':((40,43,46,43),(62,67,70,74)),
 'D':((38,42,45,47),(66,69,73,76)),'G':((43,47,50,47),(66,71,74,78)),'A':((45,49,52,49),(67,73,76,79)),'B7':((47,45,42,39),(63,69,72,78))}
def comp(b,ch,n=4,lvl=1):                               # walking bass, snaps on 2 and 4, brushes, ride, short vibes chords
    ba,tr=CH[ch]
    for i in range(n):
        a=(b+i)*B;p(walk(ba[i]),a,.44)
        p(brush(),a,.16,.2);p(ride(),a,.07*lvl,.4)
        if i%2:p(snap(),a,.26,-.25);p(ride(),a+SW*B,.05*lvl,.4)
        if lvl>1:p(kick(),a,.22 if i%2 else .34);(p(clap(),a,.12,.1) if i%2 else None)
    for x in((1.5,) if lvl<2 else(.5,2.5)):
        if x<n:[p(vib(m,.35),at_(b+x)+j*.006,.055*lvl**.5,.3) for j,m in enumerate(tr)]
def tune(b,ns,ins=vib,g=.20,pan=-.12):
    for q,m,*d in ns:p(ins(m,*(d or ())),at_(b+q),g,pan)
def tip(b,n,m0=50):                                     # tiptoe pizzicato while the children guess
    for i in range(n):p(pluck((m0,m0+3,m0+7,m0+6)[i%4],.3),at_(b+i*.5),.20,.25*(-1)**i)
# 0-0.5 cookie glint, 0.5-2 dark
for i,m in enumerate((74,78,81,86)):p(vib(m,.8),i*.09,.15)
click(.5,.45)
for i,m in enumerate((38,39,38,37)):p(walk(m,.4),.62+i*.33,.34)
for i,a in enumerate((.80,1.05,1.30)):crunch(a,.42,.15*(-1)**i)
squeak(.62,1500,.05);squeak(1.55,1600,.08,.2);p(sweep(300,900,.4,0,2),1.6,.10,.4);scurry(1.7,9,.35,.16,0,.8);click(2.0,.45)
# 2.0 who ate the cookie: big sting and main theme
for m in(62,65,68,71):p(wah(m,.5),2.02,.10)
gasp(2.0);p(kick(),2.02,.5);p(quack(),2.18,.20,.4);p(quack(),2.53,.18,.4)
TH=[(0,74),(.5,77),(1,76),(1.5,74),(2.5,69),(3,70),(3.5,69)]
comp(4,'Dm');comp(8,'A7',4);tune(5,[(.5,69),(1,74),(1.5,77),(2,76),(2.5,74)],g=.2)
p(sweep(900,260,.42,0,1),4.05,.10);p(boing(),4.42,.26);tune(8,[(1,81,.8),(1.5,80),(2,81),(2.5,86,1.4)],g=.2)
comp(12,'Dm');tune(12,TH,g=.22);tune(12,[(0,62,.25),(1.5,65,.25),(2.5,69,.4)],wah,.07,.25)
for i in range(4):p(brush(.1),5.28+i*.19,.3,.1)
# frog
tip(14,5);p(ribbit(155),6.95,.26,.4);p(ribbit(165),7.25,.22,.4);p(sweep(300,820,.45,0,1),8.0,.16,.3)
t=T(.5);p(fade(np.sin(2*np.pi*(48*t+70*(1-np.exp(-25*t))/25))*np.exp(-8*t),.002),8.5,.8);p(splash(),8.5,.10);p(boing(),8.56,.18)
for m in(64,67,70,73):p(wah(m,.4),8.62,.09)
comp(18,'Gm',2);comp(20,'A7',2);comp(22,'Dm',2) if 0 else None
p(wah(65,.22),9.1,.13);p(wah(64,.22),9.35,.13);p(wah(63,.55),9.6,.15);p(sweep(500,250,.35,0,2),9.02,.10,.4)
comp(20,'Dm',4) if 0 else None
comp(21,'Dm',1);tune(20,[(1,74),(1.5,77),(2,76),(2.5,74),(3,69)],g=.2)
for i in range(4):p(brush(.1),10.12+i*.19,.3,.1)
# duck
for i,b in enumerate((22,24)):[p(walk(m),(b+j)*B,.4) for j,m in enumerate(((43,46),(45,40))[i])]
tip(22,6,53);p(quack(),11.15,.26,.35);p(quack(),11.42,.22,.35);p(sweep(300,560,.3,0,1),12.15,.10,.3)
crunch(12.5,.70,.2);p(kick(),12.5,.4)
for m in(64,67,70,73):p(wah(m,.4),12.62,.09)
comp(26,'Gm',2)
for i in range(3):crunch(13.05+i*.27,.14,.3)
crunch(14.0,.70,.2);p(kick(),14.0,.4);p(sweep(420,120,.18,0,5),14.45,.34,.3)
p(wah(65,.22),14.25,.13);p(wah(64,.22),14.5,.13);p(wah(61,.55),14.75,.15);comp(30,'Dm',2);tune(30,[(.5,69),(1,74),(1.5,77)],g=.2)
for i in range(4):p(brush(.1),15.05+i*.19,.3,.1)
# who is it: bass alone, snaps, giggles under the blanket, vibes climb
for i in range(6):
    b=32+i;p(walk((38,41,45,44,43,45)[i]),b*B,.42);(p(snap(),b*B,.3,-.25) if i%2 else None)
tip(32,9,62)
for a in(16.45,17.0,17.55,17.85,18.15,18.4,18.62):squeak(a,1350+90*(int(a*20)%4),.075,.1)
p(sweep(500,900,.12,0,3),15.95,.1);p(sweep(900,500,.12,0,3),17.4,.08)
for i in range(16):p(brush(.09),17.9+i*.068,.05+.014*i);p(vib((69,71,73,74,76,77,79,80)[i//2],.25),17.9+i*.068,.03+.007*i,.2*(-1)**i)
# mice
p(kick(),19,.5);p(ride(),19,.3)
for i,m in enumerate((62,66,69,74,78,81)):p(vib(m,1.3),19+i*.03,.13,.2-.08*i)
for m in(66,69,74):p(wah(m,.45),19.02,.09)
p(sweep(400,1500,.4,0,1.5),19,.10)
for i,a in enumerate((19.38,19.63,19.88)):p(sweep(500,1100,.12,0,3),a,.13);squeak(a+.06,1700+150*i,.10,(-.4,.4,0)[i])
comp(39,'G',1);comp(40,'D',2);tune(39,[(.5,79),(1,78),(1.5,81),(2,78),(2.5,74)],g=.2)
# sorry: soft and slow
for i,(m,q) in enumerate(((74,0),(73,.75),(71,1.5),(69,2.25))):p(vib(m,1.4),(42+q)*B,.20);p(vib(m-8 if i!=1 else 64,1.4),(42+q)*B,.09,.2)
p(walk(47,.9),21,.36);p(walk(45,.9),22,.36);squeak(21.1,1150,.08);p(sweep(1150,850,.3,.02,2,.15),21.35,.08)
# let's share: swing in D major
comp(45,'D',4,2);tune(45,[(0,74),(.5,78),(1,81),(1.5,83),(2.5,81),(3,86,1.2)],g=.23);tune(45,[(0,66,.25),(1.5,71,.25),(3,74,.4)],wah,.08,.25)
for i in range(7):p(sweep(500+60*i,900+60*i,.14,0,3),22.52+.08*i,.07,.5*np.sin(i*2))
click(24.5,.45)
for i,m in enumerate((38,42,45)):p(walk(m,.35),24.62+i*.29,.34)
for i in range(8):crunch(24.68+i*.10,.36 if i in(1,3,5) else .22,.5*np.sin(i*2.3))
click(25.5,.45)
comp(51,'D',2,2);comp(53,'A',1,2);p(kick(),25.5,.4)
tune(51,[(0,86),(.5,83),(1,81),(1.5,78),(2,79),(2.5,76)],g=.24);tune(51,[(0,74,.25),(1,69,.25),(2,73,.3)],wah,.09,.25)
for i,m in enumerate((50,62,66,69,74,78,86)):p(vib(m,1.6),27.0+i*.02,.13,.2-.06*i)
p(walk(38,.9),27,.45);p(kick(),27,.4);p(ride(),27,.2)
for m in(66,69,74):p(wah(m,.5),27.0,.09)
for a,x in((25.8,1700),(26.2,1900),(26.6,1800)):squeak(a,x,.08,.2)
p(quack(),25.7,.16,.3);p(ribbit(165),26.4,.18,.4)
S.save('e17.wav',.8)
