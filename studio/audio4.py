src=open('audio.py').read().split("CH={")[0].replace("D=35.0","D=38.4").replace("B=.625","B=.6").replace("default_rng(3)","default_rng(44)")
exec(src)
CH={'G':(43,[62,67,71]),'C':(48,[60,64,67]),'D':(50,[62,66,69]),'E':(40,[59,64,67]),'A':(45,[61,64,67])}
prog=['G','C','D','G','E','C','D','D','G','C','G','D','E','C','D','G'];_=None
mel=[[79,_,_,78,79,_,83,_],[84,_,83,_,79,_,_,_],[81,_,_,79,78,_,74,_],[79,_,83,_,86,_,_,_],
 [83,83,_,79,76,_,79,_],[84,84,_,79,76,_,_,_],[78,81,_,86,_,81,_,78],[74,_,76,_,78,_,81,_],
 [83,_,86,_,91,_,_,_],[88,_,84,_,79,_,84,_],[86,_,83,_,79,83,86,_],[90,_,86,_,81,_,_,_],
 [88,_,_,_,83,_,_,_],[84,_,_,_,88,_,_,_],[86,_,85,_,86,_,90,_],[91,_,86,83,91,_,_,_]]
for b,ch in enumerate(prog):
    t0=b*4*B;ba,tr=CH[ch];quiet=b in(12,13);full=b>=2 and not quiet
    for i,n in enumerate(mel[b]):
        sw=.06 if i%2 else 0
        if n:
            put((bell if quiet else marimba)(n),t0+i*B/2+sw,.17 if quiet else .27,-.12)
            if 8<=b<12 or b>=14:put(bell(n),t0+i*B/2+sw,.08,.3)
    if quiet:
        for i,n in enumerate(tr*2):put(pluck(n,1),t0+i*.4,.10,.2)
        put(bass(ba,1.4),t0,.3);continue
    for i in range(4):
        put(bass(ba if i%2==0 else ba+7,.35),t0+i*B,.36 if full else .22)
        if i%2:
            for q,n in enumerate(tr):put(pluck(n,.3),t0+i*B+q*.006,.13,.25);put(pluck(n,.25),t0+(i-1)*B+B/2+.06,.05,.25)
        if full:
            put(shak(),t0+i*B+B/2+.06,.16,.35);put(shak(),t0+i*B,.06,.35)
            if i%2==0:put(kick(),t0+i*B,.34)
            else:put(clap(),t0+i*B,.16,-.2)
boing=lambda:sweep(170,420,.32,.1,6)
put(sweep(500,900,.12,0,2),2.2,.14);put(spray(.9),5.9,.22);put(splash(),6.85,.18)
put(sweep(420,620,.3,0,1,.3),7.02,.12);put(spray(.18),7.33,.5);put(sweep(900,300,.18,0,4,.5),7.33,.25)
for a in(8.15,9.2):
    for q in range(5):put(sweep(380+60*q,300+60*q,.09,0,6),a+.08*q,.16)
for a in(10.2,10.8,11.4):put(sweep(300,700,.3,0,2),a-.42,.11);put(clap(),a+.08,.4);put(sweep(300,140,.14,0,9),a+.12,.3)
for i in range(12):put(spray(.16),12.6+.3*i,.16,.2 if i%2 else -.2)
put(sweep(120,130,2.4,.02,.4,.5),17.4,.05)
for i in range(8):put(sweep(1500,1400,.03,0,20),17.4+.3*i,.10)
put(bell(96,2),19.8,.30);put(bell(91,2),19.95,.2)
for i,a in enumerate((21,21.6,22.2)):put(sweep(900,300,.3,0,1,.1),a-.32,.07);put(sweep(150,75,.18,0,9),a,.45);put(boing(),a+.04,.2)
put(sweep(300,900,.7,.02,1,.1),23.3,.10)
for i in range(26):put(bell(84+[0,2,4,7,9][(i*3)%5]+12*(i%2),.4),24+.075*i,.05,-.4+.03*i)
for i in range(7):put(sweep(400+60*i,700+60*i,.07),26.2+.08*i,.14)
for i,a in enumerate((27,27.6,28.2)):put(bell([79,83,86][i]),a,.2);put(spray(.15),a+.25,.10)
for n in(67,71,74,79,83,86,91):put(bell(n),29.75,.10);put(marimba(n),29.75,.10)
put(clap(),29.75,.4)
for a in(30.05,30.4,36.1):put(quack(),a,.30,.3)
for i in range(6):put(bell(79+[0,4,7,12,16,19][i]),32.5+.16*i,.08)
put(spray(.75),34.2,.32,.25);put(sweep(600,250,.6,.02,1.5,.1),34.3,.06)
put(sweep(400,1300,.3,0,1),34.8,.12)
for a in(35.1,35.5,35.9,36.6,37.2):put(clap(),a,.22);put(sweep(200,1500,.12,0,3),a,.07)
for n in(79,83,86,91):put(bell(n),37.2,.10)
x=np.stack([L[:N],R[:N]],1);e=np.zeros_like(x)
for d,g in((.031,.15),(.057,.11),(.093,.07)):k=int(d*SR);e[k:]+=x[:-k,::-1]*g
x=x+e;q=int(.7*SR);x[-q:]*=np.linspace(1,0,q)[:,None];x=np.tanh(x/np.abs(x).max()*1.7)*.80
w=wave.open('d.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
