from synth import *
# Snow plow polka: 150 bpm, F major, plucked lead, sleigh bells; free fall part without drums.
S=Song(26,.4);p=S.put;_=None;B=.4
#      0-1.6 burst | 1.6 .. 8 push | 8-9.6 strain | 9.6 uh-oh | 11.2 roll | 12.8 | 14.4 sky | 16 land | 17.6 .. party | 22.4 lump | 24
P_=['F','BB','C','F','BB','C','F','C','D','BB','C','F','F','BB','C','F']
mel=[[77,_,81,84,89,_,84,_],[82,_,86,82,77,_,74,_],[79,82,84,_,82,79,76,_],[77,_,81,_,84,81,77,_],[82,84,86,_,89,_,86,_],[_]*8,[_]*8,[84,82,79,82,84,88,84,79],
 [86,81,77,81,86,89,86,81],[_]*8,[_]*8,[77,_,81,_,84,_,89,_],[89,88,89,84,81,84,89,_],[86,84,82,86,84,_,79,_],[_]*8,[77,81,84,81,89,_,_,_]]
st_=[2,2,2,2,2,1,0,2,2,0,0,1,2,2,0,2]
S.band(P_,mel,st_,lead=lambda n:pluck(n,.5)*1.25+np.pad(marimba(n,.4),(0,int(.5*SR)-int(.4*SR)))*.6)
def sleigh(g):t=T(.11);return sum(np.sin(2*np.pi*q*t+q) for q in(4300,5170,6230,7010))*np.exp(-34*t)*.12*g
for b,s in enumerate(st_):
    if s==2:
        for i in range(8):p(sleigh(.9 if i%2==0 else .5),b*1.6+i*.2,.6,.3)
low=lambda a,m,g=.5:(p(kick(),a,g),p(bass(m,.8),a,g))
def snow(a,g=.4,d=.6,k=12):p(fade(lp(rng.normal(0,1,int(d*SR)),k)*np.exp(-5*T(d)/d),.008),a,g*2)
def motor(a,b,g):                                       # soft engine
    d=b-a;t=T(d);x=lp(np.sign(np.sin(2*np.pi*46*t+2*np.sin(2*np.pi*1.3*t))),70)+.3*np.sin(2*np.pi*92*t);p(fade(x,.1,.3),a,g)
def scrape(a,b,g):t=T(b-a);p(fade(lp(rng.normal(0,1,len(t)),4)*(.7+.3*np.sin(2*np.pi*5*t)),.1,.2),a,g)
motor(0,10.3,.10);scrape(.4,8.8,.05);motor(18.0,19.4,.09)
snow(.28,.75,1.1);low(.3,36,.9);p(sweep(300,900,.35,.02,2),.0,.2)
beep=lambda a,d=.13,g=.13:p(fade(np.sin(2*np.pi*440*T(d))+np.sin(2*np.pi*554*T(d))+.4*np.sin(2*np.pi*880*T(d)),.01,.04),a,g)
beep(1.2);beep(1.42,.26)
def hopon(a,n,pan):snow(a,.35,.4,8);p(sweep(300,1000,.5,.02,1.2,.1),a+.05,.2,pan);p(boing(),a+.65,.35,pan);[p(bell(n+q,1),a+.65+.07*i,.1,pan) for i,q in enumerate((0,4,7))]
hopon(4.05,77,-.1);hopon(5.75,79,.2);hopon(7.45,81,-.2)
for q in(0,.13):p(ribbit(150),4.8+q,.3)
p(quack(),6.8,.36,.3);p(quack(),8.2,.4,-.2)
for a,m in((3.0,41),(5.0,38),(7.3,34)):low(a,m,.7)
p(fade(sweep(90,60,1.3,.12,.3,.6),.1,.3),8.7,.3)            # truck strains
for i in range(4):p(marimba(72-i,.4),9.35+.2*i,.22)
p(marimba(60,.6),10.2,.25);p(sweep(200,420,1.1,.01,.2,.2),10.1,.12)
for i in range(int(2.6/.1)):p(bass(29+(i%2)*3,.12),11.1+.1*i,.28);
scrape(11,13.6,.10);p(quack(),11.0,.35,-.2)
p(sweep(250,1300,.8,0,.6,.15),13.5,.28);snow(13.7,.4,.8)
for i in range(18):p(bell([65,69,72,77,81,84,81,77,72][i%9]+(12 if i>8 else 0),1.6),14.0+.11*i,.11,-.4+.045*i)
for n in(53,57,60):p(fade(np.sin(2*np.pi*f(n)*T(2.1)),.4,.5),13.95,.06)
p(quack(),14.65,.3,.4);p(sweep(1500,300,.62,.02,.5,.15),15.93,.26)
snow(16.55,1.0,1.3,14);low(16.55,31,1.0);p(boing(),16.6,.3)
for i,n in enumerate((65,69,72,77,81,84,89)):p(bell(n,1.6),17.0+.07*i,.12,-.3+.1*i)
p(quack(),18.55,.35,.4);beep(18.9);beep(19.1,.22)
p(sweep(300,800,.4,0,1.5,.1),19.55,.18,-.3);p(boing(),20.15,.3,-.3)
for i in range(3):p(clap(),20.4+.8*i,.3);p(clap(),20.6+.8*i,.25)
for i in range(6):p(marimba(84+i%2,.15),21.7+.12*i,.10,-.4)
p(sweep(1300,350,.4,0,.6,.1),22.45,.24,-.3);snow(22.85,.8,.7);p(boing(),22.88,.45,-.3);p(marimba(53,.5),22.86,.4)
p(marimba(72,.3),23.1,.2);p(marimba(77,.3),23.25,.2)
def giggle(a,m,g,pan=0):
    for q in range(4):p(sweep(f(m)*(1.12-.04*q),f(m)*(.9-.03*q),.1,0,5,.4),a+.14*q,g,pan)
giggle(23.45,79,.2,-.3);giggle(23.6,72,.18,.1);giggle(24.2,77,.16,.2);giggle(24.35,83,.14,-.2);p(quack(),23.65,.3,.4);p(quack(),24.45,.28,.4)
for n in(65,69,72,77,84,89):p(bell(n,1.5),24.9,.10)
S.save('e10.wav')
