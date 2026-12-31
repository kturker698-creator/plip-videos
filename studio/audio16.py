from synth import *
# Pirate shanty in 6/8, D major, bars of 1 second: accordion, low whistle, stomps, oom-pah bass. The digging is a joke with silence, then the island laughs.
# Reusable: accordion(), whistle6(), stomp(), tomd() (frame drum), laugh() (ha ha voice), coins(), rumble(), dighit(), scritch().
S=Song(25,.5,16);p=S.put;E=1/6
def saw(m,d,n=12,b=.8,det=0):
    t=T(d);w=2*np.pi*f(m+det)*t;return sum(np.sin(k*w)/k*b**k for k in range(1,n))
def accordion(m,d=.3):
    t=T(d);x=saw(m,d,11,.86,-.07)+saw(m,d,11,.86,.08)+.5*saw(m+12,d,6,.7);return fade(x*np.minimum(1,t/.025)*(.8+.2*np.exp(-6*t)),.012,.05)*.28
def whistle6(m,d=.3):
    t=T(d);ph=2*np.pi*np.cumsum(f(m)*(1+.006*np.sin(2*np.pi*6*t)*np.minimum(1,t/.15)))/SR
    return fade(np.sin(ph)+.18*np.sin(2*ph)+.03*lp(rng.normal(0,1,len(t)),3),.02,.05)*.5
def tomd(m=43,g=1):
    t=T(.35);fr=f(m)*(1+.5*np.exp(-30*t));return fade(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-9*t)+.12*rng.normal(0,1,len(t))*np.exp(-60*t),.002)*g
def stomp():return kick()+.0
def formant(f0,d,F):                                 # one voiced syllable
    t=T(d);p0=2*np.pi*np.cumsum(f0*(1.12-.30*t/d))/SR;x=0
    for k in range(1,26):
        fk=k*f0;a=sum(g*np.exp(-((fk-c)/w)**2) for c,w,g in F)
        if fk<9000 and a>1e-3:x=x+a*np.sin(k*p0)
    h=lp(rng.normal(0,1,len(t)),4)*np.exp(-45*t)*.5
    return fade(x*np.sin(np.pi*np.minimum(1,t/d)**.6)+h,.008,.03)
HA=[(750,220,1),(1200,260,.6),(2600,400,.2)];HEE=[(330,140,1),(2300,420,.55),(3000,420,.3)]
def laugh(a,f0,n,gap=.2,g=.4,F=HA,pan=0,drop=.96):
    for i in range(n):p(formant(f0*drop**i*(1.06 if i%2 else 1),gap*.72,F),a+i*gap,g*(1 if i else 1.1),pan)
def noise(d,k):return lp(rng.normal(0,1,int(d*SR)),k)
def dighit(a):p(fade(np.diff(rng.normal(0,1,int(.13*SR)+1))*np.exp(-32*T(.13))*.7,.001),a,.5);p(tomd(38),a,.6)
def scritch(a,g=.16,pan=0):t=T(.09);p(fade(np.diff(rng.normal(0,1,len(t)+1))*np.sin(np.pi*t/.09)*(.6+.4*np.sign(np.sin(2*np.pi*70*t))),.004),a,g,pan)
def rumble(a,d,g=.6):t=T(d);p(fade(noise(d,160)*7*(.8+.2*np.sin(2*np.pi*9*t)),.2,.4),a,g)
def coins(a,n,sp=.07,g=.05):
    for i in range(n):p(bell(98+(i*5)%14,.35),a+i*sp,g,.6*np.sin(i*2.1))
CHD={'D':(38,(62,66,69)),'G':(43,(62,67,71)),'A':(45,(61,64,69)),'BM':(47,(62,66,71)),'EM':(40,(64,67,71))}
def band(b,ch,l=2):
    ba,tr=CHD[ch]
    p(bass(ba,.42),b,.42);p(bass(ba+7 if ba<45 else ba-5,.42),b+.5,.36)
    if l:
        for q in(2,5):
            for n in tr:p(accordion(n,.13),b+q*E,.11,.25)
            p(shak(),b+q*E,.18,.35)
        for q in(1,4):
            for n in tr:p(pluck(n,.2),b+q*E,.05,-.3)
    if l>1:
        p(kick(),b,.42);p(kick(),b+.5,.30);p(clap(),b+.5,.20,-.2);p(tomd(50),b+5*E,.16,.2)
def tune(b,ns,snd=accordion,g=.36,pan=-.12,up=0):    # (slot, note, length in slots)
    for q,n,l in ns:p(snd(n+up,l*E*.92),b+q*E,g,pan)
A1=[(0,74,2),(2,76,1),(3,78,2),(5,81,1)];A2=[(0,83,1),(1,81,1),(2,78,1),(3,81,3)]
A3=[(0,79,2),(2,83,1),(3,81,1),(4,79,1),(5,78,1)];A4=[(0,76,2),(2,73,1),(3,76,2),(5,78,1)]
B1=[(0,81,1),(1,81,1),(2,81,1),(3,78,2),(5,74,1)];B2=[(0,79,1),(1,78,1),(2,76,1),(3,73,1),(4,76,1),(5,69,1)]
END=[(0,76,1),(1,78,1),(2,73,1),(3,74,3)]
# 0: the ship flies over the wave
p(sweep(280,900,.9,.02,.8),0,.10);p(fade(noise(1.0,14)*np.linspace(.2,1,SR)*1.4,.05,.1),0,.30)
for i in range(6):p(tomd(43+i),.0+i*E,.22+.05*i)
tune(0,[(0,69,1),(1,71,1),(2,73,1),(3,74,1),(4,76,1),(5,78,1)],whistle6,.22)
p(splash(),1.0,.62);p(splash(),1.05,.35,.4);p(kick(),1,.5)
for b,ch in((1,'D'),(2,'G'),(3,'A'),(4,'D')):band(b,ch,2)
tune(1,A1);tune(2,A2);tune(4,A2)
for n in(69,73,76,81):p(accordion(n,.75),3,.20)       # LAND HO
tune(3,[(3,81,1),(4,83,1),(5,85,1)])
p(quack(),3.0,.5,.2);p(quack(),3.4,.45,.2);p(splash(),1.75,.12,.3);p(splash(),2.6,.12,.4)
band(5,'BM',2);band(6,'G',2);tune(5,B1);tune(6,A3)
for a,q in((4.55,0),(4.75,1),(4.95,2),(5.1,3)):p(sweep(300+60*q,720+90*q,.3,0,2,.15),a,.13,-.4+.25*q)
for a in(5.15,5.4,5.6,5.85):p(tomd(47),a,.25)
p(splash(),6.1,.10,-.3);p(splash(),6.95,.10,-.4)
# 7-12: tiptoe, dig, giggle
for i,n in enumerate((50,57,54,57)):p(pluck(n,.25),7+i*.25,.20)
dighit(7.5);dighit(8.0)
laugh(8.2,300,4,.2,.26,HEE)
for i,n in enumerate((62,None,61,None,60)):
    if n:p(pluck(n-12,.3),9.1+i*.17,.18)
p(sweep(500,820,.25,.01,2,.1),9.3,.08)
for a in(10,10.25,10.5):dighit(a)
laugh(10.65,150,7,.21,.50,HA,0,.985)
for i in range(18):p(tomd(38+(i%3)),10.65+i*E/2,.16)
for i in range(6):p(pluck(74+(i*3)%7,.2),10.7+i*.25,.08,.4)
rumble(11.9,1.5,.42);p(sweep(70,240,1.0,.02,.5,.4),12.2,.24)
for i in range(12):p(tomd(38+i),12.3+i*E/3*1.05,.08+.016*i)
p(splash(),12.45,.45,-.3);p(splash(),12.85,.6,.3)
# 13: it is a turtle
for n in(50,62,66,69,74):p(accordion(n,.9),13,.24)
band(13,'D',2);p(clap(),13,.3);tune(13,[(3,74,1),(4,78,1),(5,81,1)],whistle6,.30,.1);p(bell(93,1.2),13.0,.10);p(bell(98,1.2),13.08,.08,.3)
band(14,'G',2);tune(14,A2,whistle6,.30,.1);tune(14,A2,accordion,.20)
# 15-17: scratching, faster fiddly tune
for b,ch in((15,'D'),(16,'G'),(17,'A')):
    band(b,ch,2 if b<17 else 1)
for i in range(16):scritch(15.15+i*.15,.24 if i%2 else .17,.2)
tune(15,[(i,n,1) for i,n in enumerate((74,78,76,74,69,74))],accordion,.34);tune(16,[(i,n,1) for i,n in enumerate((79,83,81,79,78,76))],accordion,.34)
tune(17,[(0,78,1),(1,76,1),(2,73,1),(3,69,1)],accordion,.32)
for a in(15.5,16.35,17.1):p(formant(190,.42,HA),a,.20)
p(splash(),15.5,.13,.4);p(splash(),16.1,.13,.4);p(splash(),16.7,.13,.4)
# 17.6-19: where is it going?
p(splash(),17.75,.45,.3)
for i in range(8):p(sweep(500+90*(i*3%5),1300,.07,0,8,.1),17.85+i*.05,.09,.3)
p(splash(),18.2,.5,.3);p(sweep(200,700,.4,.01,1.5,.2),18.15,.14)
for i in range(12):p(tomd(43+i//3),18.5+i*.04,.06+.012*i)
# 19: treasure
for n in(50,57,62,66,69,74,78):p(accordion(n,.8),19,.17)
p(clap(),19,.4);p(kick(),19,.5);coins(19.05,24)
band(19,'D',2);band(20,'A',2);band(21,'D',1)
tune(19,[(2,78,1),(3,81,1),(4,83,1),(5,81,1)],whistle6,.30,.1);tune(19,[(2,78,1),(3,81,1),(4,83,1),(5,81,1)],accordion,.24)
tune(20,A4,whistle6,.30,.1);tune(20,B2,accordion,.24);tune(21,[(0,74,2)],accordion,.3)
# 21.4: the little one
p(sweep(400,1100,.18,0,3,.1),21.42,.25,-.2);p(splash(),21.45,.32,-.2);p(sweep(500,1300,.14,0,3,.1),21.8,.16,-.1)
p(formant(430,.13,HEE),21.95,.22,-.1);p(formant(520,.22,[(350,150,1),(900,250,.6),(2400,400,.2)]),22.12,.24,-.1)
band(22,'G',1);band(23,'A',2);tune(22,A3,marimba,.24,-.1,12);tune(23,END,marimba,.24,-.1,12);tune(23,END,accordion,.26)
p(sweep(320,800,.4,0,2,.15),22.15,.14);p(tomd(50),22.75,.25)
for i in range(7):scritch(22.95+i*.15,.17,-.1)
laugh(23.05,560,7,.17,.20,HEE,-.1,.985)
for n in(50,57,62,66,69,74):p(accordion(n,.5),24,.18)
p(kick(),24,.45);p(clap(),24,.3);p(bell(98,1),24,.09);p(quack(),24.3,.2,.3);p(ribbit(160),24.5,.2,-.3)
S.save('e16.wav')
