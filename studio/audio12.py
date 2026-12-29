from synth import *
# Underwater lullaby: 80 bpm, E flat major, kalimba and glass pads. The seven socks climb the scale 1-7 and stop on the leading tone;
# the missing 8th note only sounds when the octopus gets its hug. Reusable: kal() (kalimba), pad(), bub(), shiver(), snore(), whalesong().
D=27;B=.75;S=Song(D,B);p=S.put;_=None
def kal(m,d=1.5):
    t=T(d);w=f(m)*2*np.pi*t;return fade(np.exp(-3.4*t)*np.sin(w)+.22*np.exp(-9*t)*np.sin(2*w)+.16*np.exp(-26*t)*np.sin(5.9*w)+.02*rng.normal(0,1,len(t))*np.exp(-220*t),.002,.2)
def pad(m,d=3.4):
    t=T(d);x=sum(np.sin(2*np.pi*f(m)*k*(1+q)*t+k)/k**2.4 for k in(1,2,3) for q in(-.0016,.0019));return fade(x,min(.6,d*.3),min(1.0,d*.4))
CH={'Eb':(39,[58,63,67]),'Bb':(46,[58,62,65]),'Cm':(48,[60,63,67]),'Ab':(44,[60,63,68]),'Gm':(43,[58,62,67]),'Fm':(41,[60,65,68]),'Bb7':(46,[56,62,65])}
def ch(n,a,d,g=1,arp=True):
    ba,tr=CH[n]
    for m in tr:p(pad(m,d*1.2),a,.034*g,-.1)
    p(bass(ba if ba>40 else ba+12,min(1.8,d)),a,.30*g)
    if arp:
        for i in range(int(round(d/(B/2)))):p(kal(tr[(0,1,2,1)[i%4]],.9),a+i*B/2,.065*g,.3 if i%2 else -.3)
def tune(a,ns,g=.24,step=B/2):
    for i,n in enumerate(ns):
        if n:p(kal(n),a+i*step,g,-.05);p(bell(n+12,.9),a+i*step+.01,.025*g/.24,.3)
def bub(a,g=.10,pan=0,x=420,y=1100):p(sweep(x,y,.11,0,7),a,g,pan)
def pops(a,n=5,g=.07):[bub(a+.07*i+.02*(i%2),g,(-.3,.3)[i%2],380+90*i,900+160*i) for i in range(n)]
def shiver(a,d,g=.11):
    i=0;q=0
    while q<d:p(marimba((99,95)[i%2],.05),a+q,g*(.6+.4*np.sin(q*9)),(-.2,.2)[i%2]);q+=.062;i+=1
def swish(a,d=.5,g=.3):t=T(d);p(fade(lp(rng.normal(0,1,len(t)),12)*np.sin(np.pi*t/d)**1.5,.02,.05),a,g)
def snore(a,g=.11,k=1):
    t=T(.75);u=t/.75;ph=2*np.pi*np.cumsum(k*(260+90*np.sin(np.pi*u)))/SR;p(fade((np.sin(ph)+.3*np.sin(2*ph))*(.7+.3*np.sin(2*np.pi*17*t))*np.sin(np.pi*u),.05,.1),a,g,.15);p(sweep(900,420,.42,.0,3,.05),a+.85,g*.45,.15)
def whalesong(a,d,x,y,g=.10,pan=-.2):t=T(d);u=t/d;ph=2*np.pi*np.cumsum(x+(y-x)*np.sin(np.pi*u*.8)+4*np.sin(2*np.pi*4.5*t))/SR;p(fade((np.sin(ph)+.3*np.sin(2*ph)+.1*np.sin(3*ph))*np.sin(np.pi*u)**.8,.1,.3),a,g,pan)
# cold feet
ch('Cm',0,1.5);ch('Gm',1.5,1.5);tune(0,[79,_,75,_,74,75,74,70],.22);shiver(0,.7);shiver(1.0,.55,.08);shiver(1.8,.5,.07)
swish(2.0,.8,.35);pops(2.35)
ch('Ab',3,1.5);ch('Bb7',4.5,.75);tune(3,[72,_,75,_,80,_],.20)
p(sweep(180,420,.35,.03,3),3.4,.16,-.3)
for i,n in enumerate((75,79,82,87,91)):p(bell(n,1.3),3.55+.07*i,.055,-.3)
# seven socks climb the scale
SCALE=[63,65,67,68,70,72,74]
for i,(n,h) in enumerate(zip(SCALE,('Eb','Bb','Eb','Ab','Gm','Ab','Bb7'))):
    a=5.25+.75*i;ch(h,a,.75,1.1);p(kal(n+12,1.6),a,.34);p(kal(n,1.6),a,.22);p(bell(n+24,.8),a,.03,.3);swish(a-.5,.45,.26);p(sweep(210+14*i,330+20*i,.13,0,9),a,.22);bub(a+.05,.05,.3)
    p(kal(CH[h][1][2]+12,.8),a+B/2,.11,.2)
for i,n in enumerate((82,79,74)):p(kal(n,.8),10.125+.0+.12*i,.10,.2)
# where is number 8?
for i,n in enumerate((62,_,65,_,68,_)):
    if n:p(kal(n),10.6+i*B/2,.18);p(bass(46,.5),10.6+i*B/2,.16)
for i in range(6):p(marimba(55+(i%2)*3,.06),10.9+.1*i,.09,-.4)
pops(11.45,6);p(boing(),11.5,.13,-.3);bub(12.35,.09,-.3)
# somebody sleeps in sock 8
for m in(56,63,68):p(pad(m,4.6),12.8,.026)
snore(13.05);snore(15.9,.05,1.2)
ch('Ab',14.25,1.5,.8);ch('Eb',15.75,1.5,.8);p(sweep(420,900,.22,0,4),14.32,.13);tune(14.625,[84,_,82,80,79,_,75],.17)
t=T(.8);u=t/.8;p(fade(np.sin(2*np.pi*np.cumsum(620+330*np.sin(np.pi*u**.7)-120*u)/SR)*np.sin(np.pi*u),.06,.15),15.3,.085,.15)
ch('Fm',17.25,1.125);ch('Bb7',18.375,1.125);tune(17.25,[77,_,80,_,77,74],.22);swish(18.75,.7,.32)
# the 8th note
ch('Eb',19.5,1.5,1.35);p(kal(87,2.2),19.5,.36);p(kal(75,2.2),19.5,.26);p(bell(99,1.6),19.5,.035);p(bass(39,1.6),19.5,.25)
for i,n in enumerate((75,79,82,87,91)):p(bell(n,1.5),19.52+.09*i,.05,.3)
tune(20.25,[82,_,84,82],.22);ch('Ab',21,1.5,1.0);tune(21,[80,_,79,77],.21)
# good night
ch('Eb',22.5,1.5,.85);tune(22.5,[79,_,75,_],.19);ch('Bb7',24,.75,.75);tune(24,[77,74],.17);ch('Eb',24.75,2.25,.75,False);tune(24.75,[75,_,70,_,75],.17)
for i in range(3):p(kal((63,67,70)[i],1.4),24.75+.375*i,.06)
whalesong(22.2,1.7,150,215);whalesong(24.5,2.0,175,125,.09,.1)
t=T(1);u=t;p(fade(np.sin(2*np.pi*np.cumsum(300+150*np.sin(np.pi*u**.7)-80*u)/SR)*np.sin(np.pi*u),.08,.2),21.9,.08)
for i,n in enumerate((87,82,79,75)):p(bell(n,1.6),25.9+.13*i,.022,.3)
S.save('e12.wav',1.5)
