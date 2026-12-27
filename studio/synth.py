# from synth import *  ->  S=Song(length, beat, seed); S.band(...); S.put(sound, time, gain, pan); S.save("x.wav")
import numpy as np
_src=open(__file__.replace('synth.py','audio.py')).read().split("CH={")[0].split("def put(")
_head=_src[0].split("SR=44100")[0]
import wave
SR=44100;rng=np.random.default_rng(3)
_body="T=lambda"+("def put("+_src[1]).split("T=lambda",1)[1]
exec(_body)
boing=lambda:sweep(170,420,.32,.1,6)
TRI={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'A':(45,[60,64,69]),'F':(41,[60,65,69]),'D':(50,[62,65,69]),'E':(40,[59,64,67]),'DM':(50,[62,66,69]),'BB':(46,[62,65,70])}
class Song:
    def __init__(s,D,B,seed=3):
        global rng;s.D,s.B=D,B;s.N=int(D*SR);s.L=np.zeros(s.N+4*SR);s.R=s.L.copy()
    def put(s,x,t,g=1,pan=0):
        i=int(t*SR);n=min(len(x),len(s.L)-i)
        if n>0:s.L[i:i+n]+=x[:n]*g*(1-max(0,pan));s.R[i:i+n]+=x[:n]*g*(1+min(0,pan))
    def band(s,prog,mel,style,lead=None):       # style per bar: 0 silent, 1 light, 2 full, 3 dreamy
        B=s.B;lead=lead or marimba
        for b,ch in enumerate(prog):
            t0=b*4*B;ba,tr=TRI[ch];st=style[b]
            if not st: continue
            for i,n in enumerate(mel[b]):
                if n:
                    s.put((bell if st==3 else lead)(n),t0+i*B/2,.16 if st==3 else .27,-.12)
                    if st==2 and b>=len(prog)//2:s.put(bell(n+12),t0+i*B/2,.06,.3)
            if st==3:
                for i in range(8):s.put(pluck(tr[(0,1,2,1)[i%4]],1),t0+i*B/2,.10,.25 if i%2 else -.25)
                s.put(bass(ba+12 if ba<44 else ba,1.8),t0,.28);continue
            for i in range(4):
                s.put(bass(ba+(7 if i%2 else 0),.42),t0+i*B,.38 if st==2 else .22)
                for q,n in enumerate(tr):s.put(pluck(n,.35),t0+i*B+B/2+q*.008,.11,.25)
                if st==2:
                    s.put(kick(),t0+i*B,.38);s.put(shak(),t0+i*B+B/2,.15,.35)
                    if i%2:s.put(clap(),t0+i*B,.18,-.2)
    def save(s,path,wet=1):
        x=np.stack([s.L[:s.N],s.R[:s.N]],1);e=np.zeros_like(x)
        for d,g in((.031,.15),(.067,.12),(.113,.09)):k=int(d*SR);e[k:]+=x[:-k,::-1]*g*wet
        x=x+e;q=int(.7*SR);x[-q:]*=np.linspace(1,0,q)[:,None];x=np.tanh(x/np.abs(x).max()*1.6)*.8
        w=wave.open(path,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
