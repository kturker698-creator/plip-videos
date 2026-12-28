# reusable Pro/Contra video. Data at the top, everything else stays.
import sys,random,math
A=sys.argv[:];sys.argv=["x"]
import run
from draw import *
from pizza import rr,line,INK
BLUE=(.20,.55,1);ORA=(1,.55,.12);W1=(1,1,1);GOLD=(1,.82,.20)
def eye(c):
    c.move_to(-86,0);c.curve_to(-40,-66,40,-66,86,0);c.curve_to(40,66,-40,66,-86,0);c.close_path();c.set_source_rgb(1,1,1);c.fill();el(c,0,0,38,38,(.25,.50,.75));el(c,0,0,18,18,INK);el(c,-10,-12,9,9,(1,1,1))
    c.save();c.rotate(-.5);rr(c,-104,-17,208,34,17);c.set_source_rgb(.96,.80,.62);c.fill();rr(c,-24,-17,48,34,3);c.set_source_rgb(.99,.90,.78);c.fill();c.restore()
def dust(c):
    for x,y,r in((-50,14,36),(-14,-20,46),(38,-6,42),(66,22,28),(4,26,38)): el(c,x,y,r,r,(.66,.68,.74))
    for i in range(16): el(c,-78+11*i,54+16*S(i*2.3),5+2*S(i),5+2*S(i),(.80,.82,.88))
def paw(c):
    el(c,0,30,46,38,(1,1,1))
    for x,y,r in((-58,-10,-.4),(-22,-46,-.1),(22,-46,.1),(58,-10,.4)): el(c,x,y,19,26,(1,1,1),1,r)
def rocket(c):
    c.save();c.rotate(.45);line(c,[(0,20),(0,104)],8,(.80,.62,.40));rr(c,-24,-44,48,82,8);c.set_source_rgb(.90,.20,.24);c.fill()
    for y in(-22,6): c.rectangle(-24,y,48,12);c.set_source_rgb(1,.86,.3);c.fill()
    c.move_to(-32,-42);c.line_to(0,-94);c.line_to(32,-42);c.close_path();c.set_source_rgb(1,.86,.30);c.fill();c.restore()
    for i in range(7): a=i*.9+.3;el(c,82*math.cos(a),82*S(a),6,6,(1,.9,.5))
def crate(c):
    rr(c,-76,-56,152,120,8);c.set_source_rgb(.62,.42,.24);c.fill()
    for y in(-56,-14,28): rr(c,-76,y,152,36,5);c.set_source_rgb(.74,.52,.30);c.fill()
    word1(c,"?",0,4,112,W1)
def euro(c):
    el(c,5,8,78,78,(.60,.42,.05));el(c,0,0,78,78,(1,.80,.22));el(c,0,0,62,62,(.98,.70,.12));word1(c,"€",0,2,96,W1,0)
Q=("BÖLLER","VERBIETEN?")
HEAD="Böller verbieten?";SHORT=(("775 Augenverletzungen","2.170 Tonnen Feinstaub","Panik bei Tieren"),("Tradition und Freiheit","Sorge: Schwarzmarkt","200 Mio. € Umsatz"))
ARG=[(0,eye,"775 Augenverletzungen","letztes Silvester","Quelle: Dt. Ophthalmologische Gesellschaft, 2025/26"),
     (1,rocket,"Tradition und","persönliche Freiheit","Argument: Bundesverband Pyrotechnik (BVPK)"),
     (0,dust,"Rund 2.170 Tonnen","Feinstaub im Jahr","Quelle: Umweltbundesamt, Feuerwerk gesamt"),
     (1,crate,"Mehr illegale Böller","vom Schwarzmarkt","Warnung: Verband der pyrotechnischen Industrie"),
     (0,paw,"Panik bei Haustieren","und Wildtieren","Quelle: Umweltbundesamt"),
     (1,euro,"Über 200 Mio. € Umsatz","hängen im Jahr daran","Angabe: Bundesverband Pyrotechnik (BVPK)")]
import json,os;_j=json.load(open(os.environ.get('TL','tl.json')));TS=_j['TS'];TE=_j['TE'];DUR=_j['D'];T0=TS[0];OV=_j['E']-.06-TE;UV=_j['U']-.04-TE
def word1(c,s,x,y,size,col=W1,sw=.15,k=1,maxw=900,bold=1,al=1):
    if k<=.01:return
    c.save();c.select_font_face("Montserrat",0,bold);c.set_font_size(size);w=c.text_extents(s)[4]
    if w>maxw: size*=maxw/w;c.set_font_size(size);w=maxw
    c.translate(x,y);c.scale(k,k);c.move_to(-w/2,size*.36);c.text_path(s);c.set_line_join(1)
    if sw: c.set_line_width(size*sw);c.set_source_rgba(*INK,al);c.stroke_preserve()
    c.set_source_rgba(*col,al);c.fill();c.restore()
def pop(t,a,b=99): return back(P(t,a,a+.22))*(1-sm(P(t,b-.12,b)))
rn=random.Random(8)
FW=[(rn.uniform(90,990),rn.uniform(120,620),rn.uniform(150,270),rn.choice([(1,.45,.45),GOLD,(.45,.75,1),(.60,1,.65),(.90,.60,1)]),.35+i*1.15) for i in range(30)]
ST=[(rn.uniform(0,W),rn.uniform(0,1000),rn.uniform(1,3)) for _ in range(70)]
SKY=[(i*72-10,rn.uniform(70,230)) for i in range(16)]
def bg(c,t):
    lin(c,0,H,(.05,.06,.16),(.10,.09,.20));c.paint()
    for x,y,r in ST: el(c,x,y,r,r,(1,1,1),.35)
    for x,y,R,col,a in FW:
        d=t-a
        if -.5<d<0: u=1+d/.5;line(c,[(x,lerp(1750,y,u)),(x,lerp(1750,y,u)+40)],5,(1,.9,.6),.5)
        elif 0<=d<1.7:
            q=1-math.exp(-3.2*d);al=(1-d/1.7)*.62
            for i in range(18):
                an=i*2*PI/18;dx,dy=math.cos(an)*R*q,S(an)*R*q+60*d*d;line(c,[(x+dx*.82,y+dy*.82),(x+dx,y+dy)],5,col,al)
    for i,(x,h) in enumerate(SKY):
        c.rectangle(x,H-h,74,h);c.set_source_rgb(.04,.04,.10);c.fill()
        for j in range(int(h//46)):
            for q in(14,44):
                if (i*7+j*3+q)%5<2: c.rectangle(x+q,H-h+16+j*46,15,20);c.set_source_rgba(1,.85,.45,.55);c.fill()
def panel(c,y,h,col,lab,act,t,n):
    k=1+.02*act;c.save();c.translate(490,y+h/2);c.scale(k,k);c.translate(-490,-y-h/2)
    rr(c,46,y+10,888,h,34);c.set_source_rgba(0,0,0,.35);c.fill();rr(c,46,y,888,h,34);c.set_source_rgb(*mix((.13,.13,.24),dk(col,.30),.25+.75*act));c.fill_preserve();c.set_line_width(7);c.set_source_rgba(*col,.45+.55*act);c.stroke()
    rr(c,80,y-34,300,76,38);c.set_source_rgb(*mix(dk(col,.45),col,.35+.65*act));c.fill();word1(c,lab,230,y+4,50,W1,0)
    for i in range(3): el(c,790+44*i,y+4,15,15,INK);el(c,790+44*i,y+4,11,11,col if i<n else (.35,.35,.45))
def frame(c,t):
    c.save();bg(c,t)
    # hook
    if t<T0:
        d=P(t,0,.18);sh=16*max(0,1-t/.45);c.translate(sh*S(t*85),sh*S(t*70))
        k=1-sm(P(t,T0-.12,T0));z=1+.02*S(t*5)
        el(c,540,820,560,560,(.10,.12,.30),.55)
        word1(c,"DEUTSCHLAND STREITET:",540,560,56,GOLD,k=k)
        word1(c,Q[0],540,760,230,W1,k=k*z,maxw=940);word1(c,Q[1],540,980,170,W1,k=k*z,maxw=940)
        word1(c,"PRO",235,1210,96,BLUE,k=k);word1(c,"oder",424,1210,48,W1,k=k);word1(c,"CONTRA?",752,1210,94,ORA,k=k);c.restore();return
    word1(c,HEAD,490,235,88,W1,maxw=860)
    i=max(j for j in range(6) if t>=TS[j]) if t<TE else 6;end=t>=TE
    for side,y,col,lab in((0,370,BLUE,"PRO"),(1,1010,ORA,"CONTRA")):
        idx=[j for j in range(6) if ARG[j][0]==side and j<=i];act=1 if end or(i<6 and ARG[i][0]==side) else 0
        if not end and i<6:
            a0=TS[i];act=lerp(1-act,act,sm(P(t,a0,a0+.2))) if i>0 else act*sm(P(t,a0,a0+.2))
        kk=pop(t,T0-.15 if side==0 else T0-.05)
        c.save();c.translate(490,y+200);c.scale(max(.02,kk),max(.02,kk));c.translate(-490,-y-200)
        panel(c,y,400,col,lab,act,t,len(idx))
        if idx and not end:
            j=idx[-1];_,ic,a,b,src=ARG[j];a0=TS[j];k=pop(t,a0+.02);al=.38+.62*act
            c.push_group()
            c.save();c.translate(490,y+118);c.scale(.92*k+.001,.92*k+.001);c.rotate(.05*S(t*3)*act);ic(c);c.restore()
            word1(c,a,490,y+236,68,W1,k=pop(t,a0+.10),maxw=820);word1(c,b,490,y+308,68,W1,k=pop(t,a0+.18),maxw=820)
            word1(c,src,490,y+367,27,(.88,.90,.97),0,k=1 if t>a0+.25 else 0,maxw=830)
            c.pop_group_to_source();c.paint_with_alpha(al)
        elif end:
            mine=[q for q in ARG if q[0]==side];short=SHORT[side]
            for q,s in enumerate(short): word1(c,s,490,y+112+92*q,60,W1,k=pop(t,TE+.1+.1*q),maxw=800)
        c.restore();c.restore()
    # tug bar between the panels: no numbers, it is not a poll
    x=0
    if not end:
        for j in range(i+1): x=lerp(x,(-1 if ARG[j][0] else 1)*150,sm(P(t,TS[j]+.2,TS[j]+.8)))
    else: x=lerp(-150,0,sm(P(t,TE,TE+.5)))+26*S(t*7)*math.exp(-.5*(t-TE))
    x+=6*S(t*11);y=890;rr(c,96,y-26,788,52,26);c.set_source_rgb(*INK);c.fill();c.save();rr(c,104,y-18,772,36,18);c.clip()
    c.rectangle(104,y-18,386+x,36);c.set_source_rgb(*BLUE);c.fill();c.rectangle(490+x,y-18,800,36);c.set_source_rgb(*ORA);c.fill();c.restore();el(c,490+x,y,40,40,INK);el(c,490+x,y,33,33,W1);word1(c,"?",490+x,y,46,INK,0)
    if end and t>TE+OV-.05:
        f=sm(P(t,TE+OV-.05,TE+OV+.15));c.set_source_rgba(.03,.03,.09,.93*f);c.paint()
        word1(c,"Entscheide du!",540,700,150,GOLD,k=pop(t,TE+OV),maxw=900);word1(c,"Und teile es in den",540,890,86,W1,k=pop(t,TE+UV),maxw=880);word1(c,"KOMMENTAREN",540,1010,124,W1,k=pop(t,TE+UV+.55)*(1+.03*S(t*8)),maxw=880)
        word1(c,"PRO",235,1200,100,BLUE,k=pop(t,TE+UV+1.0));word1(c,"oder",424,1200,48,W1,k=pop(t,TE+UV+1.1));word1(c,"CONTRA",735,1200,100,ORA,k=pop(t,TE+UV+1.2))
    c.restore()
if __name__=="__main__": run.main(frame,A)
