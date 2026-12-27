src=open('audio.py').read().split("CH={")[0].replace("D=35.0","D=36.0").replace("B=.625","B=.75").replace("default_rng(3)","default_rng(8)")
exec(src)
CH={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'A':(45,[60,64,69]),'F':(41,[60,65,69]),'E':(40,[59,64,67])}
prog=['C','F','C','A','F','G','E','C','F','G','A','C']
mel=[[79,None,76,74,72,None,None,None],[77,None,76,72,69,None,None,None],[72,74,76,None,79,None,76,None],[81,None,79,76,72,None,76,None],[77,79,81,None,84,None,81,None],[79,None,74,76,77,None,74,None],[76,None,79,83,None,79,76,None],[84,None,79,None,76,79,84,None],[81,None,77,None,72,None,69,None],[79,None,77,None,74,None,71,None],[72,None,76,None,69,None,72,None],[67,None,64,None,72,None,None,None]]
for b,ch in enumerate(prog):
    t0=b*3;ba,tr=CH[ch];soft=1 if b<9 else .75
    for i,n in enumerate(mel[b]):
        if n:put(bell(n,1.8),t0+i*.375,.17*soft,.15);put(marimba(n-12),t0+i*.375,.12*soft,-.2)
    put(bass(ba+12,1.6),t0,.28);put(bass(ba+12,1.2),t0+1.5,.18)
    arp=[tr[0],tr[1],tr[2],tr[1]]*2
    for i,n in enumerate(arp):put(pluck(n,1.1),t0+i*.375,.13*soft,.25 if i%2 else -.25)
    if 2<=b<8:
        for i in range(4):put(shak(),t0+i*.75+.375,.07,.3)
t=T(36.);pad=sum(np.sin(2*np.pi*f(n)*t+i)*(.6+.4*np.sin(.7*t+i)) for i,n in enumerate((48,55,60)));put(pad,0,.012)
for i,a in enumerate((6,9,12,15,18)):
    put(sweep(350,1500,1.3,.02,1.2,.1),a,.10)
    for q in range(12):put(bell(84+[0,2,4,7,9][q%5],.5),a+.1+q*.1,.03,-.5+q*.09)
    n=[72,74,76,79,84][i]
    for d in(0,4,7):put(bell(n+d),a+1.5+d*.01,.13)
    put(boing_:=sweep(170,380,.3,.08,7),a,.18);put(bell(n,.9),21+i*.75,.2);put(bell(n+12,.7),21+i*.75,.07)
put(spray(.7),8.9,.13,.3);put(splash(),8.95,.14,.3)
for a in(14.75,15.1):put(quack(),a,.24,.3)
put(ribbit(150),11.75,.2,-.3);put(ribbit(210),11.88,.2,-.3)
put(sweep(1300,350,1.,0,.8,.1),16.6,.10);put(sweep(170,380,.3,.08,7),17.6,.22)
for i,n in enumerate((72,76,79,84,88)):put(bell(n),24.9+i*.09,.10)
for a in(26.6,29.8):put(sweep(330,190,.9,.01,1.5,.2),a,.13)
x=np.stack([L[:N],R[:N]],1);e=np.zeros_like(x)
for d,g in((.041,.22),(.083,.17),(.137,.13),(.211,.09)):k=int(d*SR);e[k:]+=x[:-k,::-1]*g
x=x+e;q=int(2*SR);x[-q:]*=np.linspace(1,0,q)[:,None];x=np.tanh(x/np.abs(x).max()*1.6)*.72
w=wave.open('b.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
