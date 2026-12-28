from synth import *
import pcv as pc
D=pc.DUR;S=Song(D,.5,8);p=S.put;T0,TE=pc.T0,pc.TE;TS=pc.TS;OV=pc.OV
def tone(m,d,k=4,at=.01):
    t=T(d);return fade(sum(np.sin(2*np.pi*f(m)*i*(1+q)*t)/i**1.3 for i in range(1,k+1) for q in(-.003,.003))*np.exp(-1.2*t),at,.1)
def boom(g,a):p(sweep(120,38,.9,0,4),a,g);p(lp(rng.normal(0,1,int(.6*SR)),25)*np.exp(-7*T(.6))*2,a,g*.7);p(kick(),a,g)
def crackle(a,g=.2):
    return
    for i in range(14):p(clap(),a+.25+rng.uniform(0,.7),g*rng.uniform(.3,1),rng.uniform(-.7,.7))
B=(TE-T0)/round((TE-T0)/.46)                                                          # beat grid follows the cards
boom(1.1,.02);crackle(.02,.25);p(sweep(300,1300,.5,0,1),.0,.0)
p(sweep(200,900,max(.4,T0-1.6),0,.2,.1),1.6,.12)
prog=[40,40,43,38]
n=0;a=T0
while a<TE-.01:
    b=prog[max(j for j in range(6) if a>=TS[j]-.02)%4]
    p(kick(),a,.62);p(bass(b,.4),a,.45);p(bass(b,.25),a+B/2,.26)
    p(shak(),a+B/2,.26,.3);p(shak(),a+B/4,.10,-.3);p(shak(),a+3*B/4,.10,-.3)
    if n%2:p(clap(),a,.36)
    for q,m in enumerate((b+24,b+31,b+36,b+31)):p(pluck(m,.35),a+q*B/4,.13,.35-.23*q)
    a+=B;n+=1
for j in range(6):                                              # both sides get the same loudness, only the pitch direction differs
    a=TS[j];up=j%2==0
    p(fade(lp(rng.normal(0,1,int(.3*SR)),6)*np.sin(np.pi*T(.3)/.3)**2,.02),a-.12,.4)
    for i,m in enumerate((69,76) if up else (76,69)):p(tone(m,.5),a+.04+.11*i,.16)
    boom(.42,a)
p(sweep(180,1100,1.0,0,.2,.1),TE+.1,.16);boom(1.1,TE+OV);crackle(TE+OV,.28)
for m in(57,64,69,73):p(tone(m,2.4),TE+OV,.10)
for i in range(4):p(kick(),TE+OV+.6+.25*i,.5);p(clap(),TE+OV+.85+.25*i,.22)
for m in(57,64,69,76,81):p(tone(m,1.5),TE+OV+2.5,.10)
boom(.8,TE+OV+2.5)
S.save('wehr.wav',.7)
