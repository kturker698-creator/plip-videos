from synth import *
# Lullaby in 6/8, one bar = 2 s, eighth = 1/3 s. Soft: music box, warm pads, brushed "ch-ch" of the train.
S=Song(42,.5);p=S.put;_=None;E8=1/3
def box_(m,d=2.2):
    t=T(d);w=f(m)*2*np.pi*t;return fade(np.exp(-2.6*t)*np.sin(w)+.28*np.exp(-5*t)*np.sin(2*w)+.16*np.exp(-9*t)*np.sin(3.99*w),.003,.2)
def pad(m,d=2.4):
    t=T(d);x=sum(np.sin(2*np.pi*f(m)*k*(1+q)*t)/k**2.2 for k in(1,2,3) for q in(-.0015,.0017));return fade(x,.5,.8)
CHD={'G':(43,[59,62,67]),'C':(48,[60,64,67]),'D':(50,[57,62,66]),'Em':(40,[59,64,67]),'Am':(45,[60,64,69]),'Bm':(47,[59,62,66])}
prog=['G','G','C','G','Em','C','D','G','C','Bm','Am','D','G','Em','C','D','G','C','D','G','G']
mel=[[74,_,_,79,_,78],[74,_,_,71,_,_],[72,_,76,79,_,76],[74,_,_,_,71,74],[76,_,74,71,_,67],[72,_,_,76,_,74],[69,_,72,78,_,76],[74,_,_,71,_,74],
 [79,_,76,72,_,76],[78,_,74,71,_,_],[72,_,71,69,_,72],[74,_,_,_,_,_],[_,_,_,71,_,74],[79,_,_,76,_,71],[72,_,_,76,_,72],[74,_,_,69,_,_],
 [71,_,_,74,_,79],[76,_,_,72,_,_],[69,_,72,74,_,78],[79,_,74,71,_,74],[79,_,_,_,_,_]]
for b,ch in enumerate(prog):
    a=b*2;ba,tr=CHD[ch];g=.8 if b in(11,12) or b>17 else 1
    for n in tr:p(pad(n),a,.030*g,-.1)
    p(bass(ba if ba>42 else ba+12,1.7),a,.30*g);p(bass((ba if ba>42 else ba+12)+7,.9),a+1,.14*g)
    for i in range(6):p(pluck(tr[(0,1,2,1,2,1)[i]],1.1),a+i*E8,.075*g,.28 if i%2 else -.28)
    for i,n in enumerate(mel[b]):
        if n:p(box_(n),a+i*E8,.21*g,-.05);p(box_(n+12,1.4),a+i*E8+.012,.035*g,.3)
def chuff(g):x=lp(rng.normal(0,1,int(.17*SR)),7);t=T(.17)[:len(x)];return fade(x*np.exp(-20*t),.012,.03)*g
for s0,s1 in((3.4,5.4),(9.4,11.4),(15.4,17.4),(21.6,33.2)):
    a=np.ceil(s0/E8)*E8
    while a<s1:
        k=min(1,(a-s0)/1+.3,(s1-a)/1.2+.25);i=round(a/E8);p(chuff(.62 if i%3==0 else .34),a,k*(.55 if a>22 else .8),.1);a+=E8
def toot(a,d,g=.12):
    t=T(d);x=sum(np.sin(2*np.pi*fr*t*(1+.002*np.sin(9*t)))+.2*np.sin(4*np.pi*fr*t) for fr in(f(67),f(71),f(74)));n=lp(rng.normal(0,1,len(t)),5)*.35
    p(fade((x+n)*(.85+.15*np.sin(2*np.pi*6*t)),.07,.16),a,g)
toot(3.45,.36);toot(3.95,.75);toot(24.0,.16,.03);toot(24.3,.3,.028)
soft=lambda:sweep(190,340,.28,.08,7)
def poof(a,g=.4):p(fade(lp(rng.normal(0,1,int(.5*SR)),16)*np.exp(-8*T(.5)),.01),a,g*2)
def slide_(a,x,y,d,g=.11):p(sweep(x,y,d,.0,1.6,.08),a,g)
# berry and pillow
slide_(6.05,350,700,.55);poof(6.65,.25);slide_(6.95,380,900,.6);poof(7.6,.5);p(soft(),7.6,.3);p(soft(),8.22,.18)
for i,n in enumerate((91,88,86,83,79)):p(box_(n,1.2),7.75+.16*i,.06,.3-.12*i)
# duck and blanket
slide_(12.0,330,760,.6);poof(12.65,.2);slide_(12.7,400,1200,.42,.08);slide_(13.1,900,420,.6,.07);poof(13.7,.45)
for i in range(4):p(marimba(55+i,.2),13.85+.12*i,.10)
p(soft(),14.35,.3);p(quack(),14.45,.42,.2);p(quack(),14.77,.34,.2)
# frog and teddy
slide_(18.0,330,800,.6);p(soft(),18.65,.25);slide_(18.95,260,520,.62);poof(19.6,.5);p(boing(),19.6,.28);slide_(19.62,420,1000,.7,.10);p(soft(),20.35,.3)
for a in(20.6,):p(ribbit(150),a,.26,.2);p(ribbit(205),a+.13,.26,.2)
# lake: whale breath and bubbles
for a in(23.0,25.6):
    t=T(1.9);p(fade((np.sin(2*np.pi*np.cumsum(88+26*np.sin(np.pi*t/1.9))/SR)+.4*np.sin(4*np.pi*np.cumsum(88+26*np.sin(np.pi*t/1.9))/SR))*np.sin(np.pi*t/1.9)**2,.1,.2),a,.17,-.2)
for a in(23.6,24.7,25.3,26.2):p(sweep(500,1100,.1,0,6),a,.10,-.3)
def yawn(a,k=1,g=.10):
    t=T(.85);u=t/.85;fr=k*(330+190*np.sin(np.pi*u**.7)-90*u);ph=2*np.pi*np.cumsum(fr)/SR;p(fade((np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.sin(np.pi*u)**.8,.08,.15),a,g)
for a,k in((26.85,1.15),(28.75,.85),(30.65,.7),(34.6,1)):
    yawn(a,k)
for a,n in((27.65,83),(29.55,79),(31.45,74),(36.85,71)):p(box_(n,1.6),a,.10);p(box_(n-5,1.6),a+.14,.09)   # lamp goes out
toot(33.0,.3,.035);p(chuff(1),33.5,.6);poof(33.7,.3)
def baa(a,g=.1):
    t=T(.5);ph=2*np.pi*np.cumsum(370-40*t)/SR;x=sum(np.sin(k*ph)/k for k in range(1,7));p(fade(x*(.65+.35*np.sin(2*np.pi*8.5*t))*np.sin(np.pi*t/.5)**.5,.04,.12),a,g)
baa(1.5,.07);baa(34.9,.09)
for i in range(8):p(box_(91-[0,3,5,8,12,15,17,20][i],1),35.0+.12*i,.045,.3-.08*i)
poof(36.0,.4)
for i,n in enumerate((67,71,74,79,83,91)):p(box_(n,2.6),40+.13*i,.10,-.3+.12*i)
S.save('e9.wav',1.4)
