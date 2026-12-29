from synth import *
# Farm hoedown: 133 bpm, G major, banjo rolls and washboard; tiptoe plucks while we guess. Reusable: banjo(), oink(), moo(), crow(), trumpet(), whistle().
B=.45;S=Song(27,B);p=S.put;_=None
def banjo(m,d=.32):x=pluck(m,d);t=T(d)[:len(x)];return x*np.exp(-7*t)*1.5+np.pad(np.diff(x),(0,1))*.5
P_=['G','G','G','D','D','G','C','D','C','A','D','G','C','D','G'];FULL=(2,5,8,11,12,13,14)
mel={2:[79,_,83,86,_,83,79,_],5:[83,86,_,88,86,_,83,79],8:[84,_,88,84,91,_,88,_],11:[67,_,71,_,74,79,83,86],12:[88,_,84,88,_,84,79,76],13:[78,81,_,84,81,78,74,_],14:[79,83,86,83,91,_,_,_]}
TRI['D']=(50,[62,66,69])
for b,ch in enumerate(P_):
    a=b*4*B;ba,tr=TRI[ch]
    if b in FULL:
        r=[tr[0],tr[2],tr[0]+12,tr[1],tr[2],tr[0]+12,tr[1],tr[2]]
        for i in range(16):
            if b==14 and i>9:break
            p(banjo(r[i%8]),a+i*B/4,.20 if i%4 else .27,.25)
        for i,n in enumerate(mel[b]):
            if n:p(marimba(n,.5),a+i*B/2,.24,-.15);p(pluck(n,.4),a+i*B/2,.17,-.15)
        for i in range(4):
            if b==14 and i>2:break
            p(bass(ba+(0,7)[i%2] if ba<50 else ba-(0,5)[i%2],.42),a+i*B,.42);p(kick(),a+i*B,.36);p(clap(),a+i*B+B/2,.16,-.2);p(shak(),a+i*B+B/4,.10,.35);p(shak(),a+i*B+3*B/4,.10,.35)
    else:                                               # tiptoe
        q=[tr[0]-12,tr[2]-12,tr[1],tr[2]-12]
        for i in range(8):
            p(pluck(q[i%4]+(12 if i%2 else 0),.18),a+i*B/2,.26,-.2 if i%2 else .2)
            if i%2==0:p(bass(ba if ba<50 else ba-12,.2),a+i*B/2,.24)
            p(marimba(96 if i%2 else 91,.06),a+i*B/2,.07,.4)
def voice(f0,d,forms,g=1.,n=26):                        # f0: array; soft sung tone with formants
    ph=2*np.pi*np.cumsum(f0)/SR;x=0
    for k in range(1,n):
        fr=k*f0;x=x+np.sin(k*ph)/k**.7*sum(w*np.exp(-((fr-c)/bw)**2) for c,bw,w in forms)
    return x*g
def oink(a,g=.5,pan=.2):
    for q,d,k in((0,.13,1.0),(.17,.16,1.25)):
        t=T(d);f0=(150+70*k*np.sin(np.pi*t/d))*(1+.10*np.sign(np.sin(2*np.pi*46*t)));x=voice(f0,d,((650,260,1),(1500,350,.7)))+.25*lp(rng.normal(0,1,len(t)),6);p(fade(x*np.sin(np.pi*t/d)**.6,.008,.03),a+q,g*.5,pan)
def moo(a,d=1.1,g=.4,pan=.2):
    t=T(d);u=t/d;f0=(125+35*np.sin(np.pi*np.minimum(1,u*1.3)))*(1+.006*np.sin(2*np.pi*5.5*t));o=np.clip((u-.12)/.25,0,1)
    x=voice(f0,d,((280,110,1),))*(1-o*.6)+voice(f0,d,((480,190,1),(900,250,.5)))*o;p(fade(x*np.sin(np.pi*u)**.4,.06,.2),a,g,pan)
def crow(a,g=.3,pan=.15):
    for q,d,x,y in((0,.13,520,640),(.17,.09,600,640),(.28,.15,640,760),(.46,.62,900,560)):
        t=T(d);u=t/d;f0=(x+(y-x)*u**1.6)*(1+.018*np.sin(2*np.pi*11*t)*(d>.3));w=voice(f0,d,((1000,500,1),(2300,700,.6)),n=9);p(fade(w*np.sin(np.pi*u)**.35,.015,.06),a+q,g,pan)
def trumpet(a,d=.9,g=.26,pan=.1):
    t=T(d);u=t/d;f0=(330+230*np.sin(np.pi*u**.7))*(1+.02*np.sin(2*np.pi*24*t));p(fade(voice(f0,d,((900,600,1),(2000,800,.5)),n=12)*np.sin(np.pi*u)**.4,.03,.12),a,g,pan)
def whistle(a,x,y,d,g=.12,pan=0):p(sweep(x,y,d,0,1.5,.08),a,g,pan)
def hay(a,g=.4,d=.5):p(fade(np.diff(rng.normal(0,1,int(d*SR)+1))*np.exp(-7*T(d)),.008),a,g*.45)
def ding(a,ns,g=.11):[p(bell(n,1.2),a+.06*i,g,-.2+.1*i) for i,n in enumerate(ns)]
whistle(0,500,1100,.22,.2);p(boing(),.05,.28)
for i in range(6):p(marimba(84-i%2*3,.07),.8+.133*i,.10,-.3)
whistle(2.0,500,1300,.25,.18);p(boing(),2.4,.35);oink(2.15);oink(2.95)
whistle(3.55,350,1200,.35,.18);hay(3.6);ding(3.62,(79,83,86));p(boing(),4.12,.4,.1);oink(4.5,.42)
for a in(5.1,5.45,5.8,10.65,11.0,11.3,16.05,16.4,16.7):p(marimba(72,.12),a,.12);p(kick(),a+.1,.16)
for i in range(3):whistle(6.35+.9*i,900,1300,.14,.07,-.2)
moo(7.5,1.05,.42);hay(8.95,.3,.7);whistle(9.0,1200,500,.42,.14,-.1);ding(9.05,(83,86,91));p(boing(),9.42,.4,-.2);moo(9.75,.8,.30)
hay(10.1,.25,.5);whistle(10.1,600,1500,.35,.12,-.2)
for i in range(4):hay(11.75+.33*i,.16,.12)
for i in range(6):p(marimba(76+i,.1),13.2+.18*i,.10,.2)
hay(14.35,.35);crow(14.5,.42);p(boing(),14.45,.3);whistle(14.5,1100,350,.75,.12,-.3);p(boing(),15.36,.35,-.3)
ding(17.2,(91,95),.08);ding(18.35,(88,86),.08)
for q in(0,.13,.26):whistle(18.75+q,2300,2700,.07,.05,-.2)
for i in range(8):p(kick(),19.1+.085*i,.28+.03*i)
p(clap(),19.8,.5);hay(19.8,.6,.8);p(sweep(140,50,.6,0,4),19.8,.6);p(bass(31,1),19.8,.5);whistle(19.85,300,1500,.4,.16)
whistle(21.0,500,1200,.4,.16);p(clap(),21.3,.3);ding(21.35,(79,83,86,91));trumpet(21.7,.8,.34)
p(quack(),23.2,.36,.2);p(ribbit(150),22.85,.3);whistle(23.0,400,1200,.4,.16);p(boing(),23.45,.3);trumpet(23.4,.5,.22)
ding(23.85,(79,83,86,91,95));p(quack(),24.7,.3,.2);oink(24.95,.38,-.3);moo(25.25,.6,.26,.3);crow(24.05,.18)
for n in(67,71,74,79,83,91):p(bell(n,1.5),26.1,.09)
p(kick(),26.1,.4)
S.save('e11.wav')
