from synth import *
# mock-elegant cooking show waltz-swing; every crime gets a sour note
S=Song(23,.5,9);p=S.put
def reed(m,d=.5,vib=.006):
    t=T(d);fr=f(m)*(1+vib*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.2));ph=2*np.pi*np.cumsum(fr)/SR
    return fade(sum(np.sin(k*ph)/k**1.5 for k in(1,2,3,4,5))*np.exp(-1.1*t),.03,.08)
prog=[(48,[64,67,72]),(45,[64,67,72]),(50,[65,69,72]),(43,[65,67,71])]
mel=[(0,76),(1,79),(1.5,78),(2,79),(3,72),(4,76),(5,74),(5.5,73),(6,74),(7,69),(8,77),(9,81),(9.5,80),(10,81),(11,74),(12,79),(13,77),(14,74),(15,71)]
mute=lambda a:any(x<=a<y for x,y in((18.55,20.2),))
for bar in range(11):
    ba,tr=prog[bar%4];a=bar*2
    for i in range(4):
        q=a+i*.5
        if mute(q):continue
        p(bass(ba+(0,7,12,7)[i] if ba<48 else ba+(0,-5,0,-5)[i],.4),q,.36)
        for z,n in enumerate(tr):p(pluck(n,.3),q+.25+z*.006,.12,.25)
        p(shak(),q+.25,.16,.35);p(shak(),q+.42,.09,.35)
        if i%2:p(clap(),q,.10,-.2)
for rep in range(3):
    for b,n in mel:
        a=rep*8+b*.5
        if a<22.4 and not mute(a):p(reed(n,.42),a,.10,-.15);p(bell(n+12,.5),a,.035,.2)
def scrape(d,g,a,rate=17):
    t=T(d);x=np.diff(rng.normal(0,1,len(t)+1));x=lp(x,3)*(.55+.45*np.sin(2*np.pi*rate*t));p(fade(x,.05,.08),a,g)
def sour(a,g=.15):
    for n in(58,59,64):p(reed(n,.75,.02),a,g)
    p(sweep(300,140,.6,.03,2),a+.05,g*.8)
whoosh=lambda a,g=.25:p(fade(lp(rng.normal(0,1,int(.35*SR)),6)*np.sin(np.pi*T(.35)/.35)**2,.02),a,g)
whoosh(.55);whoosh(4.5,.18);scrape(2.5,.5,1.9);sour(3.35)
whoosh(5.6,.18);scrape(1.6,.5,6.0,21);sour(8.05);p(sweep(200,520,.3,0,4),7.9,.3);whoosh(8.8)
scrape(.35,.5,10.6,24);scrape(.3,.5,11.05,24);p(sweep(300,900,.5,0,2),11.7,.2);p(bell(88),12.45,.22);p(bell(93),12.55,.16)
for i,n in enumerate((67,66,65,64)):p(reed(n-5,.34 if i<3 else .9,.02),12.75+.26*i,.13)
def squirt(d):
    t=T(d);x=lp(rng.normal(0,1,len(t)),10)*2.2;bub=np.sin(2*np.pi*np.cumsum(95+45*np.sin(2*np.pi*6.5*t)+25*np.sin(2*np.pi*11*t))/SR);return fade(x*(.5+.5*np.sin(2*np.pi*13*t))+.6*np.sign(bub)*.35,.05,.15)
for a,d in((14.3,.7),(15.1,.5),(15.7,1.2)):p(squirt(d),a,.42)
for i in range(16):p(kick(),17.55+i*.065,.14+.022*i)
whoosh(18.65,.5);p(splash(),19.1,1.3);p(kick(),19.1,1.3);p(clap(),19.1,.9);p(sweep(150,45,.6,0,4),19.1,.8)
for i in range(5):p(sweep(900-90*i,300,.09,0,9),19.35+.12*i,.12,(-1)**i*.4)
p(bell(84,2),20.3,.25);p(bell(88,2),20.34,.2);p(bell(91,2),20.38,.2)
for n in(60,64,67,72):p(reed(n,.5),22.45,.08);p(pluck(n,.5),22.45,.16)
S.save('p.wav',.8)
