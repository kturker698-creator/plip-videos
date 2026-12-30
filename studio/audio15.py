from synth import *
# Whispered waltz: 100 bpm, 3/4, D major, harp, celesta and soft flute. The quiet fireworks are air and small bells, never a bang.
# Reusable: harp(), cel() (celesta), flute(), air() (soft whoosh), shh(), rise() (bells that climb), rim().
D=27;B=.6;S=Song(D,B);p=S.put;_=None
def harp(m,d=1.6):
    t=T(d);w=f(m)*2*np.pi*t;return fade(sum(np.exp(-(2.2+1.5*k)*t)*np.sin(k*w)/k**1.5 for k in(1,2,3,4,5)),.003,.2)
def cel(m,d=1.2):
    t=T(d);w=f(m)*2*np.pi*t;return fade(np.exp(-3.6*t)*np.sin(w)+.30*np.exp(-7*t)*np.sin(4*w)+.10*np.exp(-14*t)*np.sin(6.3*w),.002,.15)
def flute(m,d):
    t=T(d);w=2*np.pi*np.cumsum(f(m)*(1+.004*np.minimum(1,t/.4)*np.sin(2*np.pi*4.8*t)))/SR
    return fade(np.sin(w)+.22*np.sin(2*w)+.06*np.sin(3*w)+.05*lp(rng.normal(0,1,len(t)),6),min(.07,d*.25),min(.2,d*.4))
def air(a,d,g=.2,k=9,pan=0):t=T(d);p(fade(lp(rng.normal(0,1,len(t)),k)*np.sin(np.pi*(t/d)**.6),.03,.1),a,g,pan)
def shh(a,d,g=.12):t=T(d);x=np.diff(rng.normal(0,1,len(t)+1));p(fade(lp(x,2)*np.sin(np.pi*(t/d)**.5)**.7,.04,.12),a,g)
def rise(a,ns,s=.06,g=.09):[p(cel(n),a+i*s,g,(-.35,.35)[i%2]) for i,n in enumerate(ns)]
def rim(a,g=.1):p(marimba(86,.07),a,g,.4)
CH={'D':(38,[62,66,69]),'Bm':(47,[59,62,66]),'G':(43,[59,62,67]),'A7':(45,[61,64,67]),'Em':(40,[59,64,67]),'F#m':(42,[61,66,69])}
def bar(b,n,g=1,full=0):
    a=b*3*B;ba,tr=CH[n];p(bass(ba if ba>40 else ba+12,1.2),a,.30*g);p(harp(ba+12),a,.13*g)
    for q in(1,2):
        for i,m in enumerate(tr):p(harp(m,1),a+q*B+.012*i,.075*g,.25)
    if full:
        for i in range(6):p(harp(tr[(0,1,2,1,2,1)[i]]+12,.8),a+i*B/2,.05*g,-.3)
def tune(b,ns,g=.2,v='cel'):                          # (beat, note, length)
    for q,n,l in ns:
        p(cel(n,1.5),b*3*B+q*B,g,-.1)
        if v=='fl':p(flute(n,l*B*1.02),b*3*B+q*B,g*.42,.12)
# hook: a drum roll starts... SHHH!
for i in range(8):p(kick(),.045*i,.16+.03*i);p(clap(),.045*i,.05+.012*i)
p(sweep(300,900,.36,0,1.5),.02,.13);p(sweep(300,150,.12,0,8),.42,.28);shh(.45,.95,.20)
for i,n in enumerate((69,66,62)):p(harp(n,.5),1.2+i*.2,.15)
# baby sleeps
bar(1,'D',.8);tune(1,[(0,78,1),(1,76,.5),(1.5,78,.5),(2,81,1)],.15)
for a in(2.1,5.9,10.0,13.2,16.9,24.9):t=T(.8);p(fade(lp(rng.normal(0,1,len(t)),22)*np.sin(np.pi*t/.8)**2,.05,.1),a,.17,-.1);p(sweep(620,500,.45,0,2,.02),a+.9,.022)
# no boom? idea!
bar(2,'Bm',.8);tune(2,[(0,74,1),(1,73,1),(2,71,1)],.16)
for i,m in enumerate((52,51,50)):p(sweep(f(m)*1.03,f(m)*.97,.4,.01,2,.6),3.75+.45*i,.11,.35)
bar(3,'A7',.95);rise(5.4,(69,73,76,79,81,85,88),.05,.10);tune(3,[(1,81,.5),(1.5,79,.5),(2,76,1)],.19);p(boing(),5.4,.13,-.3)
# puff
bar(4,'D');air(7.55,1.0,.42,5,-.3);rise(8.05,(74,78,81,86,90,93,98),.085,.10);bar(5,'G')
tune(4,[(1.5,78,.5),(2,81,1)],.2,'fl');tune(5,[(0,83,1.5),(1.5,81,.5),(2,79,1)],.2,'fl')
# glow
for i in range(14):p(cel(93+(i*5)%9,.3),10.95+.055*i,.028+.001*i,.4*(-1)**i)
p(sweep(700,1100,.08,0,5),10.95,.12,-.3);bar(6,'Bm');rise(11.55,(71,74,78,83,86,90),.09,.10);bar(7,'Em')
tune(6,[(0,78,.8),(1,74,1),(2,78,1)],.2,'fl');tune(7,[(0,79,1.5),(1.5,78,.5),(2,76,1)],.2,'fl')
# poof
bar(8,'A7',.7);p(sweep(280,820,.42,0,1.5),14.4,.13,.3);p(sweep(130,60,.25,0,9),15.0,.32,.3);air(15.0,1.1,.5,11,.3);rise(15.15,(73,76,81,85,88,93,97),.08,.10)
bar(9,'A7',.9);tune(8,[(1.6,81,.4),(2,85,1)],.2,'fl');tune(9,[(0,88,1),(1,85,.5),(1.5,83,.5),(2,81,1)],.2,'fl');p(sweep(500,300,.3,0,3),17.2,.08,.3)
# finale waltz, still soft
for b,n in enumerate(('D','G','A7')):bar(10+b,n,1.25,1)
tune(10,[(0,86,1),(1,81,.5),(1.5,83,.5),(2,86,1)],.25,'fl');tune(11,[(0,91,1.5),(1.5,90,.5),(2,86,1)],.25,'fl');tune(12,[(0,85,1),(1,88,1),(2,81,1)],.23,'fl')
for a,o in((18,0),(18.25,4),(18.6,7),(20.3,2),(20.6,5),(20.9,9)):air(a,.9,.16,7,(-.4,.4)[o%2]);rise(a+.05,[74+o+q for q in(0,12)],.07,.05)
p(flute(81,.18),18.95,.05);p(sweep(620,980,.35,0,1.2,.05),18.95,.10)
# yawn, good night
t=T(1.1);u=t/1.1;p(fade(np.sin(2*np.pi*np.cumsum(640+300*np.sin(np.pi*u**.7)-140*u)/SR)*np.sin(np.pi*u),.08,.2),22.65,.085)
air(22.4,.8,.12,7,-.4);air(22.6,.8,.12,7,.4)
bar(13,'G',.8);tune(13,[(0,83,1),(1,79,1),(2,78,1)],.17)
p(bass(50,1.8),25.2,.26)
for i,m in enumerate((62,66,69,74)):p(harp(m,2),25.2+.03*i,.09)
tune(14,[(0,74,2)],.17);p(marimba(62,.2),25.32,.30,.35);p(kick(),25.32,.10,.35);rise(25.36,(86,90,93),.09,.05);shh(25.75,.5,.05)
S.save('e15.wav',1.6)
