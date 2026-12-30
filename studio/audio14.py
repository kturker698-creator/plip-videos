from synth import *
# Steel pan calypso: 120 bpm, D major. Groove from reveal to spout, tiptoe and rising pan roll while the children guess.
# Reusable: pan_() (steel pan), roll(), conga(), wood(), cowbell(), slurp(), gulp(), sparkle(), rumble(), geyser().
B=.5;S=Song(26,B,14);p=S.put
def pan_(m,d=.9):
    t=T(d);w=2*np.pi*f(m)*t;return fade(np.exp(-5.5*t)*np.sin(w+.25*np.sin(w*2)*np.exp(-20*t))+.42*np.exp(-7*t)*np.sin(2.005*w)+.20*np.exp(-11*t)*np.sin(3.01*w)+.10*np.exp(-24*t)*np.sin(4.2*w),.003)
def roll(m,a,d,g0,g1,pan=0,v=.0625):
    n=int(d/v)
    for i in range(n):p(pan_(m,.22),a+i*v,g0+(g1-g0)*i/n,pan)
def conga(x=210):t=T(.2);return fade(np.sin(2*np.pi*(x*t+30*(1-np.exp(-40*t))/40))*np.exp(-17*t)+.2*lp(rng.normal(0,1,len(t)),4)*np.exp(-90*t),.001)
def wood(x=950):t=T(.07);return fade(np.sin(2*np.pi*x*t)*np.exp(-60*t),.001)
def cowbell():t=T(.2);return fade((np.sign(np.sin(2*np.pi*560*t))+np.sign(np.sin(2*np.pi*845*t)))*np.exp(-20*t),.001)*.35
def noise(d,k):return lp(rng.normal(0,1,int(d*SR)),k)
def slurp(a,d,g=.2):
    t=T(d);fr=240+150*t/d+30*np.sin(2*np.pi*13*t);w=np.sin(2*np.pi*np.cumsum(fr)/SR)
    p(fade((w*.6+noise(d,8)*.8)*(.55+.45*np.sign(np.sin(2*np.pi*15*t))*np.minimum(1,t/.1)),.04,.05),a,g)
def gulp(a,g=.4):p(sweep(420,120,.16,0,6),a,g);p(sweep(180,300,.10,0,9),a+.15,g*.6)
def geyser(a,d=1,g=.3):t=T(d);p(fade(noise(d,4)*np.exp(-2.2*t)*(.8+.2*np.sin(2*np.pi*11*t)),.02,.2),a,g);p(sweep(200,900,.35,.03,2),a,g*.7)
def sparkle(a,n,d,g=.06,up=True):
    sc=[74,76,78,81,83,86,88,90,93,95,98]
    for i in range(n):k=int(i/n*8)+(i*5)%3;p(bell(sc[k if up else 10-k],.5),a+d*i/n,g,.6*np.sin(i*2.1))
CHD={'D':(38,(62,66,69)),'G':(43,(62,67,71)),'A':(45,(61,64,69)),'B':(47,(62,66,71))}
def groove(a,ch,beats=2,lvl=2):
    ba,tr=CHD[ch]
    for q in np.arange(0,beats,2):
        for x,n in((0,0),(.75,7),(1.5,12 if ba<43 else 0)):p(bass(ba+n,.4),a+(q+x)*B,.36)
        for x in(.5,1.5):
            for i,n in enumerate(tr):p(pluck(n,.3),a+(q+x)*B+i*.008,.13,.3)
        for i in range(4):p(shak(),a+(q+i*.5)*B,.17 if i%2 else .10,.4)
        for x,h in((0,190),(.75,260),(1.25,260),(1.5,200)):p(conga(h),a+(q+x)*B,.22,-.35)
        if lvl>1:p(kick(),a+q*B,.36);p(kick(),a+(q+1)*B,.30);p(clap(),a+(q+1)*B,.16,-.1);p(cowbell(),a+(q+1.5)*B,.06,.4)
def tune(a,ns,g=.24):
    for q,n in ns:p(pan_(n),a+q*B,g,-.12);p(pan_(n-3 if n%12 in(9,2,7) else n-4,.5),a+q*B+.01,g*.35,.25)
def tease(a,b,m):                                     # tiptoe, then a roll that climbs into the reveal
    n=int(round((b-a)/.25))
    for i in range(n):p(wood(950 if i%2 else 1250),a+i*.25,.13,.3 if i%2 else -.3);(p(pluck((45,49,52,49)[i%4]+12,.2),a+i*.25,.16) if i%2==0 else None)
    d=min(1.0,b-a-.5);roll(m,b-d,d/2,.04,.10,-.2);roll(m+1,b-d/2,d/2,.10,.19,.2)
def reveal(a,big=1):
    for i,n in enumerate((62,66,69,74,78,81)):p(pan_(n+(0 if i<3 else 0),1.2),a+i*.025,.17*big,.2-.08*i)
    p(kick(),a,.45);p(clap(),a,.32);p(bass(38,1),a,.4);sparkle(a+.05,9,.5,.07)
# hook and round 1
tune(0,[(0,74),(.5,78),(1,81),(1.5,78),(2,83),(3,81)],.26);groove(0,'D',2,1);groove(1,'G',1.5,1)
tease(2,4,80)
reveal(4);groove(4,'D');groove(5,'G');groove(6,'A',2,1)
tune(4,[(.5,81),(1,81),(1.5,83),(2,81),(2.5,78),(3,74),(4,79),(4.5,83),(5,81)])
tease(7.25,9,80)
reveal(9);groove(9,'D');groove(10,'G');groove(11,'A',2,1)
tune(9,[(.5,78),(1,81),(1.5,86),(2,83),(2.5,79),(3,83),(4,81),(4.5,85),(5,81)])
tease(12.25,14,80)
reveal(14);groove(14,'D');groove(15,'G',2,1);groove(16,'B',2,1)
tune(14,[(.5,86),(1,85),(1.5,83),(2,81),(2.5,78),(3,74),(4,79),(4.5,78),(5,76)])
# pressure rises under Plip
for i in range(20):p(wood(800+25*i),17.5+i*.125,.06+.004*i,.3*(-1)**i);p(kick(),17.5+i*.125,.05+.009*i)
for i,m in enumerate((69,71,73,74,76,78,79,80)):roll(m,17.5+i*.3,.3,.05+.012*i,.06+.014*i,.3*(-1)**i)
p(sweep(110,420,2.3,.05,.15,.3),17.55,.09)
# reveal of Plip and party
reveal(20,1.25)
for a,ch in((20,'D'),(21,'G'),(22,'D'),(23,'A'),(24,'D')):groove(a,ch)
groove(25,'A',2,1)
tune(20,[(.5,81),(1,86),(1.5,81),(2,83),(2.5,86),(3,88),(3.5,86),(4,90),(4.5,86),(5,81),(5.5,86),(6,88),(6.5,85),(7,81),(7.5,83),(8,86),(9,81),(10,78),(10.5,79),(11,81)],.27)
# effects
for a,b,s in((.15,1.35,1.75),(5.95,6.9,7.2),(10.95,11.9,12.2)):slurp(a,b-a,.15);gulp(b+.05,.34);geyser(s,1,.28);sparkle(s+.2,12,1.0,.045)
slurp(16.35,1.1,.15);gulp(17.45,.4)
for a in(5.75,10.75,15.9):sparkle(a,10,.7,.05,False)
for a in(4.95,9.95,14.95,24.55):p(sweep(520,560,.13,0,2,.6),a+.1,.10,.4);p(sweep(520,560,.16,0,2,.6),a+.28,.10,.4)
for a in(12.5,12.95):p(sweep(420,900,.18,0,4),a,.16,.3)
p(boing(),15.95,.3);p(sweep(300,150,.12,0,8),16.55,.3)
for a in(17.6,18.0,18.4,18.8,19.2,19.5):p(sweep(700,980,.09,.05,5),a,.09)
p(sweep(260,60,.3,0,8),19.88,.6);geyser(19.9,1.6,.42);p(sweep(300,1400,.5,.02,1.2),19.9,.16)
t_=T(4);p(fade(noise(4,5)*.5,.5,.5),20.4,.07)
p(sweep(400,1300,.35,0,1),22.45,.12);p(sweep(1200,400,.35,0,1),22.8,.10)
p(quack(),21.1,.22,.3);p(quack(),21.35,.2,.3);p(ribbit(160),23.3,.24,-.3);p(quack(),4.6,.2,.3);p(ribbit(155),9.9,.24,-.3)
p(sweep(900,300,.6,0,1),24.25,.12);p(boing(),24.88,.28)
S.save('e14.wav')
