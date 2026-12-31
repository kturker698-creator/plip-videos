from synth import *
# Castle dance that turns into a lullaby: 100 bpm, 4/4, G major with a flat 7th. Lute, recorder, hand drum, little jingles.
# Reusable: lute(), rec() (recorder), drum18() (hand drum), jing() (jingles), scrubs(), yawnbig(), gargle(), blurp(), snore18(), ting().
D=26.4;B=.6;S=Song(D,B);p=S.put
def lute(m,d=1.1):
    n=int(SR*d);N=int(SR/f(m));b=lp(rng.uniform(-1,1,N),3);b=b-b.mean();o=np.zeros(n);o[:N]=b
    i=N
    while i<n:
        k=min(N,n-i);prev=o[i-N:i-N+k];pr2=np.concatenate([[o[i-N-1] if i>N else 0],prev[:-1]]);o[i:i+k]=.996*(.62*prev+.38*pr2);i+=N
    return fade(o/np.abs(o).max(),.002,.12)
def rec(m,d):
    t=T(d);w=2*np.pi*np.cumsum(f(m)*(1-.02*np.exp(-30*t)+.004*np.minimum(1,t/.3)*np.sin(2*np.pi*5.2*t)))/SR
    return fade(np.sin(w)+.10*np.sin(2*w)+.16*np.sin(3*w)+.05*np.sin(5*w)+.07*lp(rng.normal(0,1,len(t)),4)*np.exp(-9*t),min(.03,d*.2),min(.09,d*.35))
def drum18(g=1):t=T(.3);return fade(np.sin(2*np.pi*np.cumsum(88+70*np.exp(-35*t))/SR)*np.exp(-13*t)+.12*lp(rng.normal(0,1,len(t)),6)*np.exp(-40*t),.002,.05)*g
def jing():t=T(.16);return fade(sum(np.sin(2*np.pi*q*t) for q in(5230,6710,7920,8840))*np.exp(-30*t)*.25,.002,.04)
def noise(a,d,g,k,pan=0,sh=.7):t=T(d);p(fade(lp(rng.normal(0,1,len(t)),k)*np.sin(np.pi*(t/d)**sh),.02,.05),a,g,pan)
def scrubs(a,g=.12,pan=0):
    t=T(.13);x=np.diff(rng.normal(0,1,len(t)+1));p(fade(lp(x,2)*np.sin(np.pi*t/.13),.01,.03),a,g,pan)
def ting(a,m=98,g=.1,pan=0):
    t=T(1.1);w=f(m)*2*np.pi*t;p(fade(np.exp(-4.5*t)*(np.sin(w)+.4*np.sin(2.76*w)*np.exp(-6*t)),.002,.2),a,g,pan)
def blurp(a,m,g=.14,pan=0):p(sweep(f(m)*.75,f(m)*1.5,.07,0,2),a,g,pan)
CH={'G':(43,[55,59,62]),'C':(48,[55,60,64]),'F':(41,[53,57,60]),'D':(50,[54,57,62]),'Em':(40,[55,59,64]),'Am':(45,[57,60,64])}
def bar(b,n,full=1,g=1):
    a=b*4*B;ba,tr=CH[n]
    if full==0:                                       # lullaby picking
        p(bass(ba if ba>42 else ba+12,2),a,.22*g)
        for i in range(8):p(lute([ba+12,tr[0]+12,tr[1]+12,tr[2]+12][(0,1,2,3,2,1,2,1)[i]],1.4),a+i*B/2,.12*g,(-.2,.2)[i%2])
        return
    for i in range(4):
        p(bass((ba,ba+7)[i%2] if ba+7<54 else ba,.4),a+i*B,.26*g);p(drum18(),a+i*B,(.34,.18)[i%2]*g)
        if full>1:p(drum18(.6),a+i*B+B*.75,.18*g)
        p(jing(),a+i*B+B/2,.05*g,.4)
        for q,m in enumerate(tr):p(lute(m+12,.6),a+i*B+B/2+.012*q,.10*g,.25)
        p(lute(ba+12,.8),a+i*B,.16*g,-.2)
def tune(b,ns,g=.15,v='rec',o=0):
    for q,n,l in ns:
        if v!='lute':p(rec(n+o,l*B*.95),b*4*B+q*B,g,-.05)
        p(lute(n+o,.9),b*4*B+q*B,g*(.6 if v!='lute' else 1.2),-.15)
# 0 yawn, stinky
u=T(1.75);q=u/1.75;ph=2*np.pi*np.cumsum(150+190*np.sin(np.pi*q**.75)**1.3+6*np.sin(2*np.pi*6*u))/SR
y=sum(np.sin(k*ph)*(1/k)*(np.exp(-((k*250-650)/600)**2)+.25) for k in range(1,9));p(fade(y*np.sin(np.pi*q**.8),.06,.3),.02,.20);noise(.35,1.3,.22,8)
p(bass(43,1.5),0,.25)
for i,m in enumerate((67,65,62,59)):p(lute(m,.8),1.68+.15*i,.20)
for i in range(3):p(sweep(240-20*i,150,.18,.03,3,.5),1.8+.3*i,.10,(-.3,.3,0)[i])
# 1 did you brush? oops
tune(1,[(1.35,67,.4),(1.8,71,.4),(2.25,74,.8)],.17);p(lute(55,1.2),3.2,.2)
for i in range(3):p(marimba(60-i*2,.15),4.1+.16*i,.14)
# 2 toothpaste gag
bar(2,'G',1);tune(2,[(0,79,.5),(.5,78,.5),(1,76,.5)],.13);p(sweep(300,900,.5,0,1.5),5.35,.13,-.4);p(boing(),5.98,.20,-.4)
noise(6.02,.4,.34,4,-.2,.35);p(sweep(500,180,.3,.05,2,.5),6.02,.13,-.2);p(sweep(400,900,.35,0,1.5),6.78,.10,.2)
# 3-5 brushing dance
bar(3,'G',2);bar(4,'F',2);bar(5,'C',2)
tune(3,[(0,79,1),(1,81,.5),(1.5,83,.5),(2,81,.5),(2.5,79,.5),(3,74,1)])
tune(4,[(0,77,1),(1,79,.5),(1.5,81,.5),(2,79,.5),(2.5,77,.5),(3,72,1)])
tune(5,[(0,76,.5),(.5,79,.5),(1,84,.5),(1.5,79,.5),(2,81,.5),(2.5,83,.5),(3,84,.5),(3.5,86,.5)])
for i in range(46):
    a=7.4+.15*i
    if a<13.9 and not 9.45<a<9.9:scrubs(a,.11 if i%2 else .15,.25*(-1)**i)
p(sweep(300,700,.3,0,2),9.5,.12)
for a in(8.8,10.4,11.4):p(sweep(700,350,.08,0,4),a,.13,.3)
for i in range(7):p(sweep(480+60*(i%2),620+60*(i%2),.09,.03,2,.35),12.25+.21*i,.11,-.1)          # giggle
# 6 rinse
bar(6,'D',1,.65);p(sweep(300,600,.3,0,2),14.5,.08,.3)
for i in range(15):blurp(15.12+.066*i,60+(i*5)%11,.12,.2*(-1)**i)
noise(16.12,.6,.32,3,-.4,.4);p(sweep(900,300,.45,.1,2,.3),16.12,.07,-.3)
tune(6,[(3.35,81,.3),(3.65,83,.3)],.12)
# 7 shiny
bar(7,'G',2);tune(7,[(0,86,1.5),(1.5,83,.5),(2,84,.5),(2.5,83,.5)],.17)
for a,m in((17.2,98),(17.45,102),(17.7,105),(17.95,107),(18.2,110)):ting(a,m,.07,.3*(-1)**m)
noise(18.8,.42,.16,6,0,1.6)
# 8 minty bubbles
bar(8,'C',1,.6);noise(19.3,1.4,.26,7);tune(8,[(.5,79,1),(1.5,83,.5),(2,84,1.5)],.13)
for i in range(16):blurp(19.4+.11*i,72+(i*7)%17,.055,.4*(-1)**i)
for i,m in enumerate((79,84,88,91,96)):ting(19.75+.15*i,m,.06)
# 9-10 good night
bar(9,'G',0);tune(9,[(0,83,1),(1,81,.5),(1.5,79,.5),(2,76,1),(3,74,1)],.11)
bar(10,'C',0,.9);tune(10,[(0,76,1),(2.2,74,1.6)],.10)
for m in(55,62,67,71):p(lute(m,2),25.8,.10)
for a in(22.9,25.3):noise(a,1.0,.12,20);p(sweep(300,520,1.0,0,1.2,.1),a,.03)
p(sweep(900,1700,.05,0,3),24.6,.17,-.3);p(boing(),25.1,.09,-.2);p(drum18(),25.1,.14)
S.save('e18.wav',1.3)
