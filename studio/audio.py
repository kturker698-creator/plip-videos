import numpy as np, wave
SR=44100;D=35.0;N=int(SR*D);L=np.zeros(N+SR*3);R=L.copy();B=.625;rng=np.random.default_rng(3)
def put(x,t,g=1,pan=0):
    i=int(t*SR);n=min(len(x),len(L)-i)
    if n>0:L[i:i+n]+=x[:n]*g*(1-max(0,pan));R[i:i+n]+=x[:n]*g*(1+min(0,pan))
T=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def fade(x,a=.004,r=.03):
    k=int(a*SR);q=int(r*SR);x=x.copy();x[:k]*=np.linspace(0,1,k);x[-q:]*=np.linspace(1,0,q);return x
def marimba(m,d=.7):
    t=T(d);w=f(m)*2*np.pi*t;return fade(np.exp(-6*t)*np.sin(w)+.35*np.exp(-16*t)*np.sin(4*w)+.1*np.exp(-30*t)*np.sin(10*w))
def bell(m,d=1.4):
    t=T(d);w=f(m)*2*np.pi*t;return fade(np.exp(-3.2*t)*(np.sin(w)+.4*np.sin(2*w)+.18*np.exp(-5*t)*np.sin(5.4*w)))
def pluck(m,d=.8):
    n=int(SR/f(m));b=rng.uniform(-1,1,n);b=(b+np.roll(b,1))/2;o=np.empty(int(d*SR));
    for i in range(0,len(o),n):
        k=min(n,len(o)-i);o[i:i+k]=b[:k];b=.496*(b+np.roll(b,1))
    return fade(o,.002)
def bass(m,d=.5):
    t=T(d);w=f(m)*2*np.pi*t;return fade(np.exp(-4*t)*(np.sin(w)+.3*np.sin(2*w)),.006)
def kick():
    t=T(.22);return fade(np.sin(2*np.pi*(50*t+90*(1-np.exp(-30*t))/30))*np.exp(-14*t))
def shak(d=.07):
    t=T(d);x=np.diff(rng.normal(0,1,len(t)+1));return fade(x*np.exp(-50*t),.002,.01)*.4
def clap():
    t=T(.16);x=np.diff(rng.normal(0,1,len(t)+1));return fade(x*np.exp(-26*t),.001)*.5
def sweep(a,b,d,wob=0,dec=4,h=.25):
    t=T(d);fr=a*(b/a)**(t/d)*(1+wob*np.sin(2*np.pi*22*t));p=2*np.pi*np.cumsum(fr)/SR;return fade((np.sin(p)+h*np.sin(2*p))*np.exp(-dec*t),.006)
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def splash():
    t=T(.7);return fade(lp(rng.normal(0,1,len(t)),9)*np.exp(-7*t),.004)*1.4+np.pad(sweep(300,900,.25),(0,len(t)-int(.25*SR)))*.5
def spray(d):
    t=T(d);return fade(lp(rng.normal(0,1,len(t)),5)*(.7+.3*np.sin(2*np.pi*9*t)),min(.08,d*.2),min(.25,d*.6))*.6
def quack():
    t=T(.2);p=2*np.pi*np.cumsum(330-120*t/.2)/SR;x=sum(np.sin(k*p)/k**.6*np.exp(-((k*280-1150)/650)**2) for k in range(1,14));return fade(x*np.sin(np.pi*t/.2)**.5,.01)*.45
def ribbit(a):
    t=T(.2);p=2*np.pi*a*t;x=sum(np.sin(k*p)/k for k in range(1,8));return fade(x*(.5+.5*np.sign(np.sin(2*np.pi*38*t)))*np.sin(np.pi*t/.2),.01)*.5
CH={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'A':(45,[60,64,69]),'F':(41,[60,65,69])}
prog=['C','F','C','G','A','F','C','G','F','G','C','F','G','C']
mel=[[72,None,76,None,79,None,76,None],[77,None,74,None,71,None,None,None],
 [76,76,79,None,76,74,72,None],[74,74,79,None,74,None,67,None],[76,None,72,76,81,None,79,None],[77,76,74,72,69,None,72,None],
 [79,79,76,None,79,84,83,None],[81,79,77,74,79,None,None,None],[77,None,81,77,84,None,81,None],[79,77,76,74,79,None,83,None],
 [84,84,79,None,76,79,84,None],[81,None,84,81,77,81,79,None],[79,83,86,83,79,81,83,None],[84,None,79,76,72,None,None,None]]
for b,ch in enumerate(prog):
    t0=b*4*B;ba,tr=CH[ch];bright=b>=2
    for i,n in enumerate(mel[b]):
        if n:
            put(marimba(n),t0+i*B/2,.30 if bright else .20,-.15)
            if b>=10:put(bell(n+12),t0+i*B/2,.07,.3)
    if bright:
        for i in(0,2): put(bass(ba),t0+i*B,.42)
        put(bass(ba+7),t0+3*B,.25)
    for i in range(4):
        if b<13 or i==0:
            for q,n in enumerate(tr): put(pluck(n),t0+i*B+(B/2 if bright else 0)+q*.012,.10 if bright else .06,.2)
    if b>=4 and b<13:
        for i in range(8): put(shak(),t0+i*B/2,.16 if i%2 else .09,.35)
    if b>=6 and b<13:
        for i in range(4): put(kick(),t0+i*B,.42)
    if b>=8 and b<13:
        for i in(1,3): put(clap(),t0+i*B,.22,-.2)
boing=lambda:sweep(170,420,.32,.10,6)
S=.55
put(sweep(1100,300,.45,0,1),0,.16);put(boing(),.4545,S*.7);put(boing(),.9,S*.3)
for i in range(6):put(sweep(500,900,.07),.95+.06*i,.10)
put(sweep(420,250,.5,.02,2),3.0,.16)
put(sweep(1000,260,.4,0,1),5.2,.13);put(boing(),5.6,S*.6);put(boing(),6.0,S*.3)
for k in range(4):put(sweep(300,380,.07),7.05+.11*k,.13)
for t,n in((7.5,76),(12.5,77),(17.5,79),(22.5,84)):
    put(splash(),t,.32);put(boing(),t,S*.5)
    for i,d in enumerate((0,4,7,12)):put(bell(n+d-(12 if n>80 else 0)),t+.06*i,.15,.2-.13*i)
    for q in(1,2):put(sweep(260,620,.25,0,5),t+q*B,.15)
for t in(11.25,11.6,12.55,12.9,26.25,28.75,31.25):put(quack(),t,.42 if t<20 else .22,.3)
for t in(15.2,16.95,18.1):put(sweep(220,700,.4,.04,3),t,.2,-.3)
for t in(16.25,16.55,18.95):put(ribbit(150),t,.33,-.3);put(ribbit(210),t+.13,.33,-.3)
for i in range(8):put(sweep(260+60*(i%3),620,.08),20.45+.11*i,.13,.3)
put(splash(),21.0,.25,.3);put(sweep(180,420,.7,.02,1,.1),21.2,.22,.2);put(spray(1.4),21.92,.20,.1)
for a in(26.8,29.3,31.8):put(spray(.7),a,.10,.3)
for i in range(14):put(bell(60+[0,2,4,7,9][i%5]+12*(i//5)),25+.14*i,.10,-.4+.06*i)
put(sweep(300,1200,.6,0,1),29.84,.14)
for i,n in enumerate((84,79,76,72)):put(bell(n),33.15+i*.16,.14)
x=np.stack([L[:N],R[:N]],1)
e=np.zeros_like(x)
for d,g in((.031,.16),(.057,.12),(.093,.08)):k=int(d*SR);e[k:]+=x[:-k,::-1]*g
x=x+e;q=int(.9*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
x=np.tanh(x/np.abs(x).max()*1.5)*.85
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
