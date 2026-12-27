import sys,os,subprocess,random
A=sys.argv[:];sys.argv=["x"]
import draw as D
from draw import *
sys.argv=A;DUR=36.;B2=.75
awake=D.blink
NAVY=(.06,.08,.26);STAR=(1,.86,.32)
rnd=random.Random(11)
DOTS=[(rnd.uniform(0,W),rnd.uniform(0,1050),rnd.uniform(2,5),rnd.uniform(0,6)) for _ in range(80)]
SKY=[(150,850),(345,785),(540,760),(735,785),(930,850)]
L=[6,9,12,15,18]
def star(c,x,y,r,t,asleep=False,rot=0,glow=1):
    if glow>0:
        g=C.RadialGradient(x,y,r*.5,x,y,r*2.4);g.add_color_stop_rgba(0,1,.9,.5,.5*glow);g.add_color_stop_rgba(1,1,.9,.5,0);c.set_source(g);c.arc(x,y,r*2.4,0,2*PI);c.fill()
    c.save();c.translate(x,y);c.rotate(rot);c.new_path()
    for i in range(10):
        a=-PI/2+i*PI/5;q=r if i%2==0 else r*.6;(c.line_to if i else c.move_to)(q*math.cos(a),q*S(a))
    c.close_path();c.set_line_join(1);c.set_line_width(r*.34);c.set_source_rgb(*STAR);c.stroke_preserve();shade(c,STAR,0,0,r);c.fill()
    D.blink=(lambda *_:.1) if asleep else awake
    face(c,0,-2,r/115,t,x,(0,0),"smile" if asleep else "open");c.restore()
def cap(c,x,y,h,sq,tilt,t):
    c.save();c.translate(x,y-h-150);c.rotate(tilt);c.translate(0,150);c.scale(1+sq,1-sq)
    w=12*S(t*2.2);col=(.45,.40,.88)
    c.move_to(-78,-252);c.curve_to(-60,-340,-10,-400,50,-385);c.curve_to(110,-370,135+w,-320,140+w,-262);c.curve_to(110,-310,85,-320,70,-300);c.curve_to(74,-285,78,-265,78,-252);c.close_path();shade(c,col,0,-320,110);c.fill()
    for a,b in((-20,-318),(30,-345),(35,-285)): el(c,a,b,9,9,STAR)
    el(c,140+w,-250,22,22,(1,1,1));c.set_line_cap(1);c.set_line_width(34);c.set_source_rgb(1,1,1);c.move_to(-72,-250);c.curve_to(-30,-232,30,-232,72,-250);c.stroke();c.restore()
def zz(c,x,y,t,ph):
    for i in range(3):
        q=((t*.35+ph+i/3)%1);c.save();c.translate(x+50*q+12*S(q*7),y-150*q);c.select_font_face(D.FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(34+34*q);c.move_to(0,0);c.set_source_rgba(1,1,1,.85*S(PI*q));c.show_text("z");c.restore()
def frame(c,t):
    n=sum(t>=a+1.5 for a in L);lum=sm(P(t,7.5,19.5));D.blink=awake
    D.lin(c,0,1300,mix((.05,.06,.20),(.10,.13,.38),lum),mix((.14,.14,.34),(.36,.32,.66),lum));c.paint()
    for x,y,r,p in DOTS: el(c,x,y,r,r,(1,1,.9),(.15+.6*lum)*(.6+.4*S(t*2+p)))
    # moon
    k=1+.02*S(t*1.5);c.save();c.translate(880,215);c.scale(k,k)
    g=C.RadialGradient(0,0,80,0,0,250);g.add_color_stop_rgba(0,1,.97,.8,.4);g.add_color_stop_rgba(1,1,.97,.8,0);c.set_source(g);c.arc(0,0,250,0,2*PI);c.fill()
    c.arc(0,0,105,0,2*PI);shade(c,(.99,.95,.78),0,0,105);c.fill()
    for a,b,r in((-62,-48,14),(58,-62,10),(66,48,16)): el(c,a,b,r,r,(.93,.87,.66))
    face(c,0,-4,.72,t,.4,(-.4,.7));c.restore()
    for x,y,s,v in[(180,330,.9,5),(620,190,.6,7)]:
        c.push_group();D.cloud(c,(x+v*t+200)%(W+400)-200,y,s,1);c.pop_group_to_source();c.paint_with_alpha(.22)
    HP=[[1150,1060,1170,1080,1140],[1270,1235,1262,1240,1275]]
    D.lin(c,1060,1700,(.20,.36,.46),(.14,.28,.38));D.hill(c,HP[0],0);c.fill()
    D.lin(c,1235,1920,(.24,.46,.46),(.11,.27,.34));D.hill(c,HP[1],0);c.fill()
    PX,PY=790,1640;el(c,PX,PY+6,262,92,(.09,.22,.32));el(c,PX,PY,250,82,(.22,.36,.70));el(c,PX+40,PY-20,70,10,(1,.95,.75),.35)
    for i in range(3):
        q=(t*.3+i/3)%1;c.save();c.translate(PX,PY);c.scale(1,.32);c.arc(0,0,40+190*q,0,2*PI);c.restore();c.set_line_width(4);c.set_source_rgba(1,1,1,.35*(1-q));c.stroke()
    for i,(x,y) in enumerate(D.FL): flower(c,x,y,1,t*.5+20,i)
    # sleep times
    slp=dict(berry=27.2,duck=28,frog=28.7,whale=29.4,plip=31)
    def eyes(who):
        s=t>slp[who];D.blink=(lambda *_:.1) if s else awake;return s
    # star start states
    fall=P(t,16.6,17.6)
    st=[(235,1175+6*S(t*2)),(650,1600+7*S(t*2.2)),(200,1436),(985,1225),(480,lerp(-150,1010,fall*fall))]
    def rest(i):
        if t<L[i] and not(i==4 and t<16.6):
            x,y=st[i];wob=.12*S(t*22) if t>L[i]-.6 else .05*S(t*2+i);star(c,x,y+(18*S(t*3) if i==4 and t>17.6 else 0),62,t,asleep=t<L[i]-.55 and i<4,rot=wob,glow=.5)
    rest(0)
    pop=lambda i:jump(t,L[i]-.05,.7,120)
    s=eyes("berry");berry(c,185,1400,pop(0)+jump(t,22.5,.6,50),t,squash(t,6.65,.15)+(.03*S(t*2) if s else 0),"smile" if s else("open" if 5.9<t<8 or 21<t<25 else "smile"))
    s=eyes("duck");duck(c,900,1400,pop(3)+jump(t,22.5,.6,50),t,squash(t,15.65,.15)+(.03*S(t*2+1) if s else 0),max(S(PI*P(t,a,a+.28)) for a in(14.75,15.1)),0,.6*abs(S(t*13)) if 14.7<t<15.7 else 0)
    rest(3)
    # plip
    s=eyes("plip");h=jump(t,18,.8,190);sq=squash(t,18.8,.2)+squash(t,17.6,.14);arms=.15*S(t*2);m="smile";look=(0,0);tilt=0
    for a in L[:4]:
        if a-.6<t<a+.6: look=[(-1,-.2),(1,.8),(-1,.6),(1,0)][L.index(a)]
        elif a+.6<=t<a+2: look=(0,-1);m="open";arms=1.5
    if 1<t<4.5: look=(0,-1)
    if 4.5<t<5.3: look=(-1,-.4)
    if 16.6<t<17.6: look=(0,-1);m="o";arms=1.9
    elif 17.6<=t<20.5: m="open";arms=2
    if 21<=t<26.5:
        q=(t-21)/B2;h=jump(t,21+int(q)*B2,.6,60) if t<25.5 else 0;m="open";arms=1.8;look=(0,-1)
    if 26.6<t<27.6 or 29.8<t<30.8: m="o";arms=1.2
    if s: sq+=.03*S(t*2);tilt=.05*S(t);arms=-.1;m="smile"
    plip(c,480,1440,h,(.72,.86,1),t,sq,look,m,arms,tilt);cap(c,480,1440,h,sq,tilt,t);rest(4)
    s=eyes("frog");frog(c,200,1660,pop(2)*1.4+jump(t,22.5,.6,50),t,squash(t,12.65,.2)+(.03*S(t*2+2) if s else 0),"smile" if s else("open" if 11.7<t<14 or 21<t<25 else "smile"));rest(2)
    s=eyes("whale");whale(c,PX+30,PY,1,t if not s else t*.5,"smile" if s else("open" if 8.8<t<11 or 21<t<25 else "smile"))
    rest(1)
    if 8.9<t<10:
        for i in range(50):
            u=(t-8.9-.012*i)/.5
            if 0<u<1: r=9+8*S(i*2.3)**2;el(c,PX-20+(i%9-4)*14*u-90*u,PY-165-420*u*(2-u)*.8,r,r,(.6,.82,1),.9*(1-u))
    g=C.LinearGradient(0,960,0,1240);g.add_color_stop_rgba(0,*NAVY,0);g.add_color_stop_rgba(1,*NAVY,.16);c.set_source(g);c.rectangle(0,960,W,960);c.fill()
    # stars in flight / in sky
    for i,a in enumerate(L):
        if t<a: continue
        x0,y0=st[i] if i<4 else(480,1010);x1,y1=SKY[i];u=P(t,a,a+1.5);e=sm(u)
        X=lambda e:(lerp(x0,x1,e)+120*S(PI*e)*(1 if i%2 or i==0 else -1),lerp(y0,y1,e)-160*S(PI*e))
        if u<1:
            for j in range(1,14):
                ee=max(0,e-.03*j);px,py=X(ee);el(c,px+14*S(j*5+t*9),py+14*math.cos(j*4),11*(1-j/14),11*(1-j/14),(1,.95,.6),.8*(1-j/14))
        x,y=X(e);b=squash(t,a+1.5,.35);q=21+i*B2;hi=S(PI*P(t,q,q+.6))
        star(c,x,y-34*hi+5*S(t*1.6+i),68*(1+b+.28*hi),t,asleep=t>32+.3*i,rot=2*PI*sm(u)+.07*S(t*1.3+i),glow=.8+.5*hi)
    V=[(1,.45,.5),(1,.62,.25),(.45,.85,.45),(.38,.68,1),(.72,.52,.98)]
    word(c,"Count the",t,.4,4.6,V,150,430);word(c,"STARS!",t,.9,4.6,[STAR],215,640)
    N=["one","two","three","four","five"]
    for i,a in enumerate(L):
        word(c,str(i+1),t,a+1.5,a+3.6 if i==4 else a+3.25,[V[i]],330,430);word(c,N[i],t,a+1.65,a+3.6 if i==4 else a+3.25,[V[i]],130,590)
        word(c,str(i+1),t,21+i*B2,21+(i+1)*B2+.05,[V[i]],330,470)
    word(c,"5 stars!",t,24.9,28,[STAR],200,500);word(c,"Good night!",t,30.75,36.5,[(1,.9,.55),(.7,.75,1)],170,500)
    for nme,x,y,p in(("berry",235,1190,0),("duck",880,1130,.3),("frog",250,1490,.6),("whale",800,1470,.15),("plip",640,1090,.45)):
        if t>slp[nme]+.4: zz(c,x,y,t,p)
    f=.55*sm(P(t,34.2,36))
    if f>0: c.set_source_rgba(.03,.04,.14,f);c.paint()
if __name__=="__main__":
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    if A[1]=="still":
        for v in A[2:]: frame(c,float(v));s.write_to_png(f"n_{float(v):05.1f}.png")
    else:
        a,b,out=float(A[1]),float(A[2]),A[3]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","tmp_"+out],stdin=subprocess.PIPE)
        for i in range(round(a*30),round(b*30)): frame(c,i/30);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();assert p.wait()==0;os.rename("tmp_"+out,out)
