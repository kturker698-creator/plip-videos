from synth import *
# Garbage truck ska: 144 bpm, B flat major, off-beat organ and guitar, walking bass, trombone lead, bin-lid percussion.
# Reusable: organ(), skank(), bone() (trombone with slide), lid19() (metal clang), rim(), diesel(), beep19(), rumble19(), burp(), squeaky(), scrub19().
B=5/12;BAR=4*B;S=Song(16*BAR,B,19);p=S.put
def noise(d,k):return lp(rng.normal(0,1,int(d*SR)),k)
def organ(m,d=.13):t=T(d);return fade(sum(np.sin(2*np.pi*f(m)*h*t)*g for h,g in((1,1),(2,.7),(3,.35),(4,.3),(8,.12)))*(1+.15*np.sin(2*np.pi*6.5*t)),.005,.03)*.4
def skank(a,tr,g=.13):
    for n in tr:p(organ(n),a,g,.3);p(pluck(n+12,.12),a+.004,g*.9,-.3)
def bone(m,d=.3,slide=0):                            # trombone, slide = start offset in semitones
    t=T(d);fr=f(m)*2**(slide*np.exp(-14*t)/12)*(1+.006*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.2));w=2*np.pi*np.cumsum(fr)/SR
    e=np.minimum(1,t/.035)*np.exp(-1.3*t);return fade(sum(np.sin(k*w)/k*(.55+.33*e)**k for k in range(1,12))*e,.008,.05)*.55
def lid19(g=1,x=1):
    t=T(.35);return fade(sum(np.sin(2*np.pi*q*x*t)*np.exp(-k*t) for q,k in((523,12),(1187,16),(1741,20),(2630,26),(3307,30)))*.25+np.diff(rng.normal(0,1,len(t)+1))*np.exp(-60*t)*.25,.001)*g
def rim():t=T(.06);return fade(np.sin(2*np.pi*820*t)*np.exp(-70*t)+np.sin(2*np.pi*1650*t)*np.exp(-90*t)*.5,.001)
def snr():t=T(.16);return fade(np.diff(rng.normal(0,1,len(t)+1))*np.exp(-24*t)*.45+np.sin(2*np.pi*195*t)*np.exp(-26*t)*.5,.001)
def diesel(a,d,g,f0=55,f1=75):
    t=T(d);fr=np.linspace(f0,f1,len(t));w=2*np.pi*np.cumsum(fr)/SR;p(fade((np.sin(w)+.6*np.sin(2*w)+.4*np.sin(3*w)+.25*np.sin(5*w))*(.75+.25*np.sin(w/4))*.5,.15,.25),a,g)
def beep19(a,g=.2):t=T(.24);p(fade(np.sin(2*np.pi*988*t)+.25*np.sin(2*np.pi*1976*t),.01,.03),a,g,-.1)
def rumble19(a,d,g):
    t=T(d);x=noise(d,90)*6+np.sin(2*np.pi*(48+10*np.sin(2*np.pi*3*t))*t)*.6;p(fade(x*(.5+.5*np.sin(2*np.pi*9*t))*(.3+.7*t/d),.1,.05),a,g)
def burp(a,d=1.0,g=.5):                              # big friendly burp
    t=T(d);fr=(105-45*t/d+14*np.sin(2*np.pi*4*t))*(1+.10*np.sin(2*np.pi*23*t));w=2*np.pi*np.cumsum(fr)/SR;x=0
    for k in range(1,22):
        q=k*fr;x=x+np.sin(k*w)/k**.5*(np.exp(-((q-430)/190)**2)+.6*np.exp(-((q-900)/260)**2)+.25)
    p(fade(x*(.65+.35*np.sign(np.sin(2*np.pi*23*t)))*(1-.5*t/d),.02,.18)*.4,a,g)
def squeaky(a,g=.16,pan=0,hi=1):p(sweep(900*hi,1500*hi,.09,.02,2,.3),a,g,pan);p(sweep(1400*hi,1000*hi,.10,.02,2,.3),a+.10,g*.8,pan)
def scrub19(a,g=.2):
    for q in range(2):t=T(.12);p(fade(np.diff(rng.normal(0,1,len(t)+1))*np.sin(np.pi*t/.12)**2,.01),a+q*.125,g*(1-.3*q),-.25)
pop_=lambda a,x=600,g=.15:p(sweep(x,x*2.1,.06,0,8,.1),a,g)
CH={'BB':(46,(58,62,65)),'EB':(39,(58,63,67)),'F':(41,(57,60,65)),'GM':(43,(58,62,67)),'CM':(36,(55,60,63))}
WALK=dict(BB=(0,4,7,9),EB=(0,4,7,9),F=(0,4,7,10),GM=(0,3,7,10),CM=(0,3,7,10))
def bar(b,ch,lv=2,clang=1):
    a=b*BAR;r,tr=CH[ch]
    for i,n in enumerate(WALK[ch]):
        p(bass(r+n if r+n>36 else r+n+12,.34),a+i*B,.34)
        skank(a+i*B+B/2,tr,.12 if lv>1 else .08)
        if lv:p(shak(),a+i*B+B/2,.12,.35)
    if lv>1:
        for i in(0,2):p(kick(),a+i*B,.36)
        for i in(1,3):p(snr(),a+i*B,.22);p(rim(),a+i*B+B*.75,.10,-.3)
        if clang:
            for q,x in((.5,1),(1.5,1.25),(2.5,1),(3,1.25),(3.5,1.5)):p(lid19(1,x),a+q*B,.07,.4)
def lead(b,ns,g=.24):
    for q,n,d,sl in ns:p(bone(n,d*B*.92,sl),b*BAR+q*B,g,-.1)
H1=[(0,65,.5,0),(.5,65,.5,0),(1,67,.5,0),(1.5,70,1,-2),(3,67,.5,0),(3.5,65,.5,0)]
H2=[(0,67,.5,0),(.5,70,.5,0),(1,72,1,-2),(2.5,70,.5,0),(3,67,1,0)]
H3=[(0,65,.5,0),(1,69,.5,0),(1.5,72,.5,0),(2,75,1,-2),(3,72,.5,0),(3.5,69,.5,0)]
bar(0,'BB',1);lead(0,[(0,70,.5,-3),(.5,69,.5,0),(1,68,.5,0),(1.5,67,.5,0)],.22)
bar(1,'GM',1);lead(1,[(0,62,1,-2),(1,61,1,0),(2,60,1.6,0)],.2)
p(kick(),2*BAR,.3)                                     # stop!, reversing
for b in(3,):bar(b,'F',1)
lead(3,[(1,65,.5,0),(1.5,67,.5,0),(2,69,.5,0),(2.5,70,.5,0),(3,72,1,-2)],.2)
bar(4,'F',1);lead(4,[(0,69,.5,0),(.5,72,1,-2),(2,69,.5,0),(2.5,65,1,0)],.2)
bar(5,'BB');lead(5,H1);bar(6,'EB');lead(6,H2);bar(7,'F');lead(7,H3)
for i in range(8):p(pluck((70,70,73,70,69,69,72,69)[i],.14),8*BAR+i*B/2,.24,.1);p(rim(),8*BAR+i*B/2,.08,.3)
for i in range(4):p(bass((46,49,45,41)[i],.2),8*BAR+i*B,.28)
bar(9,'BB');lead(9,[(0,74,.5,-4),(.5,74,.5,0),(1,70,.5,0),(1.5,67,.5,0),(2,70,1,0),(3,65,1,0)])
for i in range(10):p(kick(),10*BAR+i*(1.08/10),.10+.022*i)
bar(11,"EB",1);lead(11,[(1,67,.5,0),(1.5,70,.5,0),(2,74,1.5,-3)],.2)
bar(12,"CM",1);lead(12,[(0,63,1,0),(1,62,1,0),(2,61,1,0),(3,60,1,0)],.2)
for b,ch in((13,'F'),):bar(b,ch,2,0);lead(b,[(0,65,.5,0),(.5,69,.5,0),(1,72,.5,0),(1.5,69,.5,0),(2,65,.5,0),(2.5,69,.5,0),(3,72,.5,0),(3.5,75,.5,0)],.2)
bar(14,'BB')
lead(14,H1)
for q,n in((0,82),(1,86),(1.5,89),(2.5,86),(3,84)):p(bell(n,.6),14*BAR+q*B,.10,.3)
a=15*BAR;skank(a+B/2,CH['EB'][1]);skank(a+B*1.5,CH['F'][1]);p(bass(39,.3),a,.34);p(bass(41,.3),a+B,.34)
lead(15,[(0,67,.5,0),(.5,70,.5,0),(1,72,.5,0),(1.5,69,.5,0),(2,70,1.9,-3)]);p(bass(46,.8),a+2*B,.4);p(kick(),a+2*B,.4);p(lid19(1,1.25),a+2*B,.18,.3);p(snr(),a+2*B,.25)
for n in(58,62,65):p(organ(n,.7),a+2*B,.12)
for i,n in enumerate((82,86,89,94)):p(bell(n,.9),a+2*B+i*.07,.08,.3)
# effects
p(sweep(180,420,.9,.02,1,.3),.0,.10);p(quack(),.15,.34,-.3);p(quack(),.5,.30,-.3)
p(sweep(1100,420,.55,.02,1.5,.2),.72,.15);p(lid19(1,.9),1.22,.22);pop_(1.27,300,.3);p(quack(),1.45,.4,-.3);p(lid19(1,.7),1.66,.34);p(kick(),1.66,.4);p(quack(),1.9,.38,-.3)
diesel(2.3,1.3,.26,50,120)
p(quack(),3.18,.5,-.3);p(quack(),3.5,.5,-.3);p(quack(),3.82,.42,-.3);p(sweep(1700,1100,.35,.02,1.2,.2),3.62,.09,.5)
diesel(4.0,1.6,.20,85,52)
for a in(4.1,4.6,5.1):beep19(a)
pop_(5.75,420,.18);p(boing(),5.8,.16,.3);p(ribbit(160),6.15,.28,-.2);t=T(.4);p(fade(noise(.4,6)*np.exp(-5*t),.02),5.5,.16)
p(sweep(160,330,.9,.01,.6,.3),4.15*BAR,.13);p(lid19(1,.6),7.6,.16)
for i,(T0,x) in enumerate(((5*BAR,1),(6*BAR,1.2),(7*BAR,1.4))):
    p(sweep(420*x,1000*x,.38,.01,1.2,.2),T0,.14);p(lid19(1,.8+.2*i),T0+.87,.18,-.35);p(boing(),T0+.88,.15,-.35)
t=T(.3);p(fade(sum(np.sin(2*np.pi*q*t) for q in(2093,3520))*np.exp(-14*t),.001),6*BAR+.88,.08,-.3)
p(sweep(300,700,.3,0,1,.1),8*BAR,.14);squeaky(8*BAR+.45,.10);p(sweep(500,1200,.5,0,1.2,.1),14.55,.14);p(boing(),15.15,.3,-.1);p(ribbit(150),15.3,.36,-.1);p(ribbit(170),15.9,.30,-.1)
rumble19(10*BAR,1.1,.5);burp(17.75,1.05,.62);p(kick(),17.75,.4);p(sweep(300,1500,.55,.01,.8,.1),17.85,.10);p(sweep(1500,500,.8,.02,.8,.1),18.45,.11)
squeaky(19.3,.24,.2);p(boing(),19.32,.22,.2);p(quack(),19.5,.34,.2);p(quack(),19.85,.3,.2)
p(ribbit(130),20.5,.24,-.2);p(sweep(420,250,.5,.05,1.5,.2),20.45,.12,.4)
p(sweep(400,900,.4,0,1.2,.1),21.3,.12);p(splash(),21.75,.5,-.3)
for i in range(5):scrub19(21.95+.27*i,.20)
for i in range(16):pop_(21.9+i*.23,500+(i*173)%600,.05)
squeaky(22.3,.12,-.2);squeaky(22.9,.12,-.2,1.1)
p(sweep(400,1400,.5,0,1,.1),14*BAR,.13);squeaky(14*BAR+.62,.24,.2,1.15);p(quack(),24.3,.26,.2);p(ribbit(165),24.7,.24,-.2);p(quack(),25.4,.22,.2)
S.save('e19.wav')
