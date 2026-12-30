from synth import *
# Truck wash funk: 120 bpm, A mixolydian, slap bass, clav and brass stabs; ice cream bell tune at the reveal.
# Reusable: slap(), clav(), brass(), hat(), snare(), scrub(), water(), blow(), splat(), pop(), horn2().
B=.5;S=Song(25,B,13);p=S.put
def saw(m,d,n=14,b=.8,det=0):
    t=T(d);w=2*np.pi*f(m+det)*t;return sum(np.sin(k*w)/k*b**k for k in range(1,n))
def slap(m,d=.22,g=1):t=T(d);return fade((saw(m,d,16,.86)*np.exp(-9*t)+.9*np.sin(2*np.pi*f(m)*t)*np.exp(-5*t)),.003)*g
def clav(m,d=.12):t=T(d);x=saw(m,d,20,.95);return fade((x-np.roll(x,int(SR/f(m)*.3)))*np.exp(-20*t),.002)*.5
def brass(ns,d=.3):
    t=T(d);x=0
    for n in ns:
        for q in(-.06,.06):x=x+saw(n,d,12,.80,q)
    return fade(x*np.minimum(1,t/.03)*np.exp(-3*t),.01,.06)/len(ns)*.5
def hat(d=.05):return shak(d)
def snare():
    t=T(.18);return fade(np.diff(rng.normal(0,1,len(t)+1))*np.exp(-22*t)*.45+np.sin(2*np.pi*190*t)*np.exp(-26*t)*.5,.001)
def noise(d,k):return lp(rng.normal(0,1,int(d*SR)),k)
def scrub(a,g=.2,pan=0):
    for q in range(2):t=T(.12);p(fade(np.diff(rng.normal(0,1,len(t)+1))*np.sin(np.pi*t/.12)**2,.01),a+q*.125,g*(1-.3*q),pan)
def water(a,d,g=.3):t=T(d);p(fade(noise(d,4)*(.8+.2*np.sin(2*np.pi*7*t)),.25,.4),a,g)
def blow(a,d,g=.4):t=T(d);x=noise(d,22);p(fade(x*(.75+.25*np.sin(2*np.pi*5*t))*2+.05*np.sin(2*np.pi*np.cumsum(180+90*np.minimum(1,t/.8))/SR),.3,.4),a,g,.3)
def splat(a,g=.5):p(fade(noise(.28,12)*np.exp(-13*T(.28))*2,.002),a,g);p(sweep(260,70,.2,.1,9),a,g*.8)
def bpop(a,x=700,g=.12,pan=0):p(sweep(x,x*2.1,.06,0,8,.1),a,g,pan)
def horn2(a,g=.2):
    for q in(0,.2):p(brass((69,73),.15),a+q,g,.2)
CHD={'A':(45,(61,64,67)),'D':(38,(60,62,66)),'E':(40,(59,62,68)),'G':(43,(59,62,67))}
RIFF=[(0,0),(.75,0),(1,12),(1.5,7),(2,0),(2.5,10),(3,12),(3.5,7)]
def groove(bar,ch,lvl):
    a=bar*4*B;ba,tr=CHD[ch]
    for q,n in RIFF:p(slap(ba+n if ba+n<58 else ba+n-12),a+q*B,.30 if lvl>1 else .27)
    for q in(.5,1.25,1.75,2.5,3.25,3.75):
        for n in tr:p(clav(n),a+q*B,.10,.3)
    if lvl:
        for i in range(8):p(hat(),a+i*B/2,.10 if i%2==0 else .17,.35)
    if lvl>1:
        for i in range(4):p(kick(),a+i*B,.42)
        p(snare(),a+B,.24);p(snare(),a+3*B,.24)
        for q in(0,1.5):p(brass([n+12 for n in tr],.16),a+q*B,.15,-.25)
def tune(bar,ns,snd=marimba,g=.22,pan=-.12):
    for q,n in ns:p(snd(n),bar*4*B+q*B,g,pan)
groove(0,'A',0);groove(1,'A',1)
for i in(1,3,5,7):p(clap(),i*B,.12,-.2)
for b,ch in((2,'A'),(3,'D'),(4,'A'),(5,'E')):groove(b,ch,2)
tune(2,[(0,76),(.5,73),(1,76),(1.5,78),(2.5,81),(3,79),(3.5,76)]);tune(3,[(0,78),(.5,74),(1,78),(1.5,81),(2.5,84),(3,81),(3.5,78)])
tune(4,[(0,81),(.5,79),(1,76),(1.5,79),(2,81),(3,85),(3.5,83)]);tune(5,[(0,83),(.5,80),(1,76),(1.5,80),(2,83),(2.5,86),(3,88)])
# dryer: tiptoe, then drum roll
for i in range(14):p(slap((45,45,52,45,48,45,49)[i%7],.14),12+i*.25,.22);p(hat(),12+i*.25,.09,.35)
for i in range(16):p(snare(),15.2+i*.05,.05+.010*i);p(kick(),15.2+i*.05,.08+.01*i)
p(sweep(250,1300,.75,.02,.6),15.22,.10)
# reveal
for b,ch in((8,'A'),(9,'D')):groove(b,ch,2)
p(brass((69,73,76,81),.9),16,.42);p(clap(),16,.4);p(bass(33,1),16,.4)
tune(8,[(.5,88),(1,85),(1.5,88),(2,93),(2.5,90),(3,88),(3.5,85)],bell,.17,.1);tune(9,[(0,86),(.5,90),(1,93),(1.5,90),(2,88),(2.5,86),(3,85),(3.5,83)],bell,.17,.1)
groove(10,'A',1)
for i,n in enumerate((69,68,67,66)):p(brass((n,n-5),.2),20.25+i*.22,.24)
for i in range(3):p(slap(33+0*i,.4),22.25+i*.5,.28)
p(clap(),22.5,.12)
tune(11,[(2,76),(2.5,79),(3,81),(3.5,85)],marimba,.25)
for q in(0,.25,.5):p(kick(),23+q,.3)
groove(12,'A',0) if 0 else None
p(brass((69,73,76,81),.5),24,.36);p(kick(),24,.4);p(slap(45,.5),24,.4);p(bell(93,1),24,.12)
# effects
horn2(.02,.22);splat(.72,.55);p(sweep(500,180,.45,.05,2),.3,.10);splat(1.3,.22)
for q in(1.4,1.9):p(sweep(900,1250,.22,.01,3,.6),q,.07,.3)
for a in(2.35,2.6):p(marimba(93,.1),a,.14);p(marimba(97,.1),a+.08,.12)
p(sweep(140,60,.5,.12,2,.6),3.45,.22)
for i in range(9):scrub(4.9+.25*i,.20,.2)
for i in range(26):bpop(4.9+i*.21+.05*np.sin(i*7),500+(i*173)%600,.06,.5*np.sin(i*3))
water(7.95,2.75,.22);p(splash(),8.0,.35);p(sweep(300,620,.5,.03,1),8.2,.14,.2);p(sweep(620,380,.5,.03,1),8.75,.12,.2)
for i,n in enumerate((93,97,100,105)):p(bell(n,.8),10.7+i*.09,.06,.3)
blow(12.0,4.1,.24)
for a,s in((13.75,0),(14.65,1),(16.0,2)):bpop(a,330,.35);splat(a+.02,.3)
p(boing(),13.8,.28);p(quack(),13.95,.42,.2);p(quack(),14.3,.38,.2);p(boing(),14.7,.28,-.2);p(ribbit(150),14.85,.4,-.3);p(ribbit(165),15.05,.36,-.3)
p(quack(),16.55,.26,.2);p(quack(),17.05,.24,.2);bpop(17.1,400,.2);p(sweep(500,1100,.4,0,1.5,.1),17.8,.13);p(bell(88,.6),18.3,.12)
for q in(18.42,18.62):t=T(.12);p(fade(noise(.12,5)*np.exp(-25*t)*1.5,.004),q,.28)
p(sweep(400,1000,.45,0,1.5,.1),19.1,.14);p(boing(),19.6,.2);horn2(19.85,.20);p(quack(),20.45,.26);p(quack(),20.8,.26)
p(splash(),21.15,.6);splat(21.15,.8);splat(21.4,.5);p(sweep(400,60,.8,.08,2),21.3,.25)
for q in(22.7,22.8,22.9):bpop(q,800,.16)
for q in(22.9,23.2):p(sweep(900,1250,.2,.01,3,.6),q,.06,.3)
p(quack(),24.05,.2);p(ribbit(160),24.25,.22,-.3)
S.save('e13.wav')
