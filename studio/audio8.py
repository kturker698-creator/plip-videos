from synth import *
S=Song(42,.5);p=S.put;_=None
#    0-2     walk in  | eggs: low = big, high = small | hatch | big dino | steps | slide | roar gag | hug
S.band(['A','C','F','G','A','C','F','D','F','C','A','F','C','G','F','C','A','G','C','F','C'],
[[69,_,72,74,76,_,74,72],[76,79,_,76,72,_,_,_],[_]*8,[_]*8,[_]*8,[79,_,84,_,88,86,84,_],[_]*8,[_]*8,[_,_,77,_,81,84,_,81],[84,_,79,76,79,_,_,_],
 [_]*8,[_]*8,[_]*8,[_,79,83,86,79,_,83,86],[84,81,77,81,84,86,88,_],[79,_,84,88,91,_,88,84],[_]*8,[_]*8,[_]*8,[84,_,_,79,81,_,_,_],[79,_,76,_,72,_,_,_]],
 [1,2,1,1,0,1,0,0,2,2,1,1,1,2,2,2,0,0,0,3,3])
def tom(m,d=.35):
    t=T(d);fr=f(m)*(1+.5*np.exp(-28*t));return fade(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-9*t),.003)
for b in(0,1,2,3,5,8,9,13,14,15):                             # hand drums, own groove of this episode
    for q,(n,g) in {0:(45,.42),.75:(52,.26),1.5:(52,.30),2:(45,.36),2.5:(57,.24),3:(52,.30),3.5:(57,.2)}.items():p(tom(n),b*2+q*.5,g,-.25 if n>50 else 0)
low=lambda m,a,g=.5:(p(marimba(m,1.0),a,g),p(bass(m-12,.7),a,g*.9),p(tom(38,.5),a,g*.8))
high=lambda m,a,g=.16:(p(bell(m,.8),a,g,.3),p(marimba(m,.3),a,g*.6,.3))
for a,m in((4.7,45),(5.0,45),(5.3,52)):low(m,a)                # BIG egg
for a,m in((6.65,88),(6.9,88),(7.15,95)):high(m,a)             # small egg
def crack(a,g=.4,pan=0):
    for q,z in((0,1),(.06,.6),(.11,.8)):p(clap(),a+q,g*z,pan);p(sweep(1500,500,.05,0,20),a+q,g*.4*z,pan)
for i in range(4):p(marimba(48+i%2,.3),8.4+.15*i,.25,-.3)
crack(9.2,.3,-.3);crack(9.6,.35,-.3);crack(10.0,.4,-.3)
for i in range(8):p(marimba(50+i%2,.25),9.3+.15*i,.12+.02*i,-.3)
pop=lambda a,g=.4,pan=0:(p(sweep(250,1100,.12,0,6),a,g,pan),p(clap(),a,g,pan))
def peep(a,g=.2,k=1,pan=0):p(sweep(1100*k,1700*k,.09,0,3,.1),a,g,pan);p(sweep(1700*k,1300*k,.09,0,3,.1),a+.09,g,pan)
pop(10.5,.6,-.2);p(boing(),10.7,.35,-.2)
for a in(11.2,11.55,11.75):peep(a,.17,1,-.3)
p(sweep(420,980,.55,.02,1,.1),12.7,.2,-.1);p(boing(),13.3,.3)
for i in range(4):p(sweep(500+90*i,900+90*i,.2,0,6),13.1+.45*i,.2,.3);p(marimba(72+3*i,.3),13.5+.45*i,.2,.3)
crack(13.95,.2,.3);crack(14.4,.3,.3);crack(14.75,.35,.3)
pop(15.0,.6,.3)
p(fade(sweep(140,1300,1.05,.02,.15,.35),.02,.1),15.0,.32,.2)    # the neck grows and grows
low(41,16.15,.75);p(boing(),16.2,.5);p(kick(),16.15,.8);p(sweep(1200,300,.5,.02,1,.1),16.5,.18,.2)
for a,m in((17.0,53),(17.15,57),(17.3,60)):low(m,a,.3)
p(quack(),17.85,.4,.3);peep(18.1,.12)
for i in range(3):                                             # BIG steps
    a=20.0+i;p(sweep(200,330,.5,0,1.5,.2),a-.62,.16);p(kick(),a,1.0);p(tom(33,.8),a,.9);p(bass(29+2*i,1.0),a,.6)
    for q in range(4):p(boing(),a+.05+.03*q,.12,-.4+.25*q)
    p(quack(),a+.25,.25,.4)
for i in range(24):                                            # small steps
    m=[84,86,88,91,88,86,84,79][i%8];p(marimba(m,.2),22.6+.125*i,.20,.35*(-1)**i);p(shak(),22.6+.125*i,.22,-.35*(-1)**i)
    if i%4==0:p(bell(m,.5),22.6+.125*i,.06)
for j,a in enumerate((26.35,27.4,28.45,29.5)):                 # up to the head and down the slide
    p(sweep(300,1000,.5,.02,1.2,.12),a,.2,.3);p(boing(),a+.58,.25,.3);p(sweep(1500,360,1.1,.03,.6,.12),a+.62,.24,.1);p(sweep(400,900,.35,0,1.5,.1),a+1.78,.13,-.3);p(boing(),a+2.3,.3,-.3+.25*j)
peep(28.7,.14,1,-.3);p(quack(),30.75,.4,.1)
p(fade(lp(rng.normal(0,1,int(.9*SR)),6)*np.linspace(0,1,int(.9*SR))**1.5,.02,.05),32.35,.35,-.2)   # big breath in
p(sweep(130,260,.85,0,.1,.3),32.35,.16,-.2)
peep(33.4,.17,.8);peep(33.85,.17,.8)                           # ...and a tiny peep
p(marimba(64,.4),34.6,.2);p(marimba(63,.4),34.85,.2)
p(fade(lp(rng.normal(0,1,int(1.0*SR)),3)*np.linspace(0,1,int(1.0*SR))**1.5,.02,.05),34.65,.22)
p(sweep(400,900,1.0,.01,.05,.1),34.65,.12)
def roar(d=1.5):
    t=T(d);u=t/d;fr=(150+75*np.sin(np.pi*u**.7))*(1+.05*np.sin(2*np.pi*27*t));ph=2*np.pi*np.cumsum(fr)/SR
    x=sum(np.sin(k*ph)/k**.7*np.exp(-((k*170-700)/750)**2) for k in range(1,16));n=lp(rng.normal(0,1,len(t)),8)
    return fade((x*.42*(.75+.25*np.sin(2*np.pi*27*t))+n*.35)*np.sin(np.pi*u**.6)**.5,.08,.3)
p(roar(),35.7,.55);p(kick(),35.72,.7);p(tom(36,.8),35.72,.6);p(fade(lp(rng.normal(0,1,int(1.6*SR)),14),.2,.7),35.8,.35)
for i in range(3):p(sweep(500+150*i,1500,.7,.03,1,.1),35.85+.07*i,.09,-.4+.4*i)
def giggle(a,m,g,pan=0):
    for q in range(4):p(sweep(f(m)*(1.12-.04*q),f(m)*(.9-.03*q),.1,0,5,.4),a+.14*q,g,pan)
giggle(37.55,76,.22,-.3);giggle(37.7,84,.16,.1);giggle(38.2,79,.2,.3);giggle(38.35,62,.3,-.1);giggle(38.7,86,.14,.2);p(quack(),38.05,.35,.4)
for i in range(4):p(tom(48+3*i),37.5+.25*i,.25)
for i in range(12):p(bell(60+[0,4,7,9][i%4]+12*(i//4),1.6),39.3+.1*i,.08,-.4+.07*i)
low(48,40.0,.35);p(sweep(420,280,.9,.02,.8,.3),39.4,.14,-.1);peep(40.7,.1)
for n in(60,64,67,72,76,84):p(bell(n,2),41.0,.09)
S.save('e8.wav')
