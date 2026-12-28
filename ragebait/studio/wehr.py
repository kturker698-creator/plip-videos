# Pro/Contra 2: Wehrpflicht zurück? Overrides texts, icons and background of pcv.py
import sys
_A=sys.argv[:];sys.argv=["x"]
import pcv as V
from pcv import *
A=_A
def helm(c):
    c.move_to(-84,30);c.curve_to(-88,-88,88,-88,84,30);c.close_path();lin(c,-70,30,(.55,.62,.38),(.34,.40,.22));c.fill()
    for x,y,a,b,r in((-36,-20,24,13,.4),(26,-34,26,12,-.3),(44,8,20,10,.2),(-8,10,22,10,0)): el(c,x,y,a,b,(.28,.33,.17),.8,r)
    rr(c,-98,22,196,22,11);c.set_source_rgb(.30,.35,.19);c.fill();c.move_to(-62,44);c.curve_to(-50,96,50,96,62,44);c.set_line_width(9);c.set_source_rgb(.75,.68,.50);c.stroke()
def men(c):
    for x,al in((-66,1),(0,1),(66,.35)):
        el(c,x,-34,24,24,W1,al);c.save();c.rectangle(x-40,-6,80,66);c.clip();el(c,x,60,34,62,W1,al);c.restore()
    word1(c,"?",66,10,70,GOLD)
def pie(col,p):
    def f(c):
        c.new_path();c.arc(0,0,78,0,2*PI);c.set_source_rgba(1,1,1,.28);c.fill();c.move_to(0,0);c.arc(0,0,78,-PI/2,-PI/2+2*PI*p);c.close_path();c.set_source_rgb(*col);c.fill();c.arc(0,0,78,0,2*PI);c.set_line_width(7);c.set_source_rgb(*W1);c.stroke();el(c,0,0,46,46,INK);word1(c,f"{round(p*100)}%",0,0,34,W1,0)
    return f
def grow(c):
    for i,h in enumerate((44,72,104)): rr(c,-78+50*i,66-h,38,h,7);c.set_source_rgb(1,1,1);c.fill()
    line(c,[(-70,-10),(-16,-42),(66,-78)],11,(.45,.95,.5));line(c,[(34,-86),(68,-79),(56,-46)],11,(.45,.95,.5))
V.Q=("WEHRPFLICHT","ZURÜCK?");V.HEAD="Wehrpflicht zurück?"
V.ARG=[(0,helm,"190.900 Soldaten,","260.000 sind das Ziel","Quelle: Verteidigungsministerium, November 2026"),
 (1,euro,"Bis zu 70 Mrd. € Kosten","für die Wirtschaft","Quelle: ifo Institut, 2024, ganzer Jahrgang"),
 (0,men,"Zu wenig Freiwillige?","Das ist die Sorge","Bedenken: Bundeswehrverband, 2025"),
 (1,grow,"Die Truppe wächst","auch ohne Pflicht","Quelle: Verteidigungsministerium, November 2026"),
 (0,pie((.55,.80,1),.54),"54 % der Deutschen","sind dafür","Umfrage: Forsa, Oktober 2025"),
 (1,pie((1,.85,.45),.63),"63 % der 18- bis 29-","Jährigen sind dagegen","Umfrage: Forsa, Oktober 2025")]
V.SHORT=(("260.000 sind das Ziel","Sorge: zu wenig Leute","54 % sind dafür"),("Bis zu 70 Mrd. € Kosten","Truppe wächst schon","63 % der Jungen dagegen"))
rq=random.Random(12);BL=[(rq.uniform(-100,1180),rq.uniform(-100,2000),rq.uniform(90,230),rq.uniform(60,140),rq.uniform(0,3),rq.choice(((.16,.20,.13),(.11,.13,.10),(.20,.23,.14))),rq.uniform(0,6)) for _ in range(46)]
def bg(c,t):
    lin(c,0,H,(.10,.12,.11),(.07,.08,.08));c.paint()
    for x,y,a,b,r,col,p in BL:
        X=x+14*S(t*.5+p);Y=(y-t*16)%2200-140
        el(c,X,Y,a,b,col,.75,r);el(c,X+a*.6,Y+b*.5,a*.6,b*.7,col,.75,r+.6)
    g=C.RadialGradient(540,860,250,540,900,1200);g.add_color_stop_rgba(0,.02,.03,.06,.15);g.add_color_stop_rgba(1,0,0,0,.62);c.set_source(g);c.paint()
V.bg=bg
_f=V.frame
if __name__=="__main__": run.main(V.frame,A)
