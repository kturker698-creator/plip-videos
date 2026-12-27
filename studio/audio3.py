src=open('audio.py').read().split("CH={")[0].replace("D=35.0","D=38.4").replace("B=.625","B=.6").replace("default_rng(3)","default_rng(21)")
exec(src)
CH={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'A':(45,[60,64,69]),'F':(41,[60,65,69]),'D':(38,[62,66,69])}
prog=['C','F','G','C','C','F','G','C','A','F','D','G','C','F','G','C']
_=None
mel=[[72,_,72,74,76,_,79,_],[81,_,79,77,76,_,_,_],[74,74,_,74,71,_,74,_],[76,_,79,_,72,_,_,_],
 [72,72,76,72,79,_,76,_],[77,77,81,77,84,_,_,_],[83,_,81,79,77,_,74,_],[79,76,72,76,84,_,_,_],
 [81,_,76,_,81,83,84,_],[84,_,81,_,77,_,81,_],[78,_,81,_,86,_,84,_],[83,_,_,_,79,_,_,_],
 [84,_,84,83,84,_,79,_],[81,84,_,81,77,_,81,_],[79,83,86,83,79,_,83,_],[84,_,79,_,84,_,_,_]]
for b,ch in enumerate(prog):
    t0=b*4*B;ba,tr=CH[ch];full=b>=2
    for i,n in enumerate(mel[b]):
        if n:
            put(marimba(n),t0+i*B/2,.28,-.15);put(pluck(n-12,.5),t0+i*B/2,.10,.15)
            if b>=11:put(bell(n+12),t0+i*B/2,.07,.3)
    for i in range(4):
        put(bass(ba+(7 if i%2 else 0),.45),t0+i*B,.40 if full else .24)
        for q,n in enumerate(tr):put(pluck(n,.35),t0+i*B+B/2+q*.008,.11,.25)
        if full:
            put(kick(),t0+i*B,.40);put(shak(),t0+i*B+B/2,.15,.35);put(shak(),t0+i*B,.07,.35)
            if i%2:put(clap(),t0+i*B,.20,-.2)
def engine(d,a):
    t=T(d);p=2*np.pi*a*t+.6*np.sin(2*np.pi*7*t);x=sum(np.sin(k*p)/k for k in range(1,7))*(.75+.25*np.sin(2*np.pi*13*t));return fade(lp(x,25),.25,.35)
put(engine(2.0,62),4.7,.13,.3);put(engine(1.6,66),11.3,.12,.3);put(engine(1.9,55),12.0,.13,.3);put(engine(1.4,58),16.1,.13,.3);put(engine(1.4,50),16.8,.12,.3);put(engine(1.5,52),25.2,.10,.3)
beep=lambda:fade(np.sin(2*np.pi*1050*T(.16))+.2*np.sin(2*np.pi*2100*T(.16)),.01,.02)
for i in range(5):put(beep(),12.1+i*.32,.10,.2)
for a in(6.6,8.2,9.8):
    put(spray(.3),a+.3,.30,-.3);put(sweep(180,320,.5,.02,1,.4),a+.55,.10);put(spray(.35),a+1.1,.26,-.4);put(sweep(140,70,.2,0,8),a+1.3,.35,-.4);put(sweep(260,620,.22,0,5),a+1.2,.12)
put(spray(1.8),14.1,.30,-.2);put(sweep(170,420,.32,.1,6),16.2,.25)
put(sweep(150,420,.8,.02,.8,.4),18,.10,.3);put(sweep(420,260,.8,.02,1,.3),20.2,.10);put(sweep(130,60,.25,0,8),20.98,.45);put(sweep(420,280,.8,.02,1,.3),22.4,.10);put(sweep(140,64,.25,0,8),23.2,.42)
for a in(24.6,25.2,25.8):
    put(sweep(900,500,.1,0,25,.6),a,.35);put(sweep(170,90,.14,0,14),a,.45);put(bell(88,.4),a,.07)
for i in range(12):put(bell(60+[0,2,4,7,9][i%5]+12*(i//5)),26.25+.07*i,.09,-.4+.07*i)
for i,a in enumerate((27.3,29.1,30.9,32.7)):
    put(sweep(260,560,.4,0,2),a-.72,.12);k=1+.12*i;put(sweep(500*k,1300*k,.5,.02,.6,.1),a,.13);put(sweep(1300*k,420*k,.5,.02,1,.1),a+.48,.13);put(spray(.28),a+1.18,.30,-.3);put(sweep(170,420,.32,.1,6),a+1.3,.28)
for t in(29.3,35.2):put(quack(),t,.28,.3)
for n in(72,76,79,84,88):put(bell(n),37.2,.09)
x=np.stack([L[:N],R[:N]],1);e=np.zeros_like(x)
for d,g in((.031,.15),(.057,.11),(.093,.07)):k=int(d*SR);e[k:]+=x[:-k,::-1]*g
x=x+e;q=int(.7*SR);x[-q:]*=np.linspace(1,0,q)[:,None];x=np.tanh(x/np.abs(x).max()*1.6)*.80
w=wave.open('c.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
