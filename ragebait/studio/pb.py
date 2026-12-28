import pcv
from pcv import *
s=C.ImageSurface(C.FORMAT_RGB24,1080,1080);c=C.Context(s)
c.set_source_rgb(*BLUE);c.paint();c.move_to(0,1080);c.line_to(0,640);c.line_to(1080,440);c.line_to(1080,1080);c.close_path();c.set_source_rgb(*ORA);c.fill()
line(c,[(-20,644),(1100,436)],22,W1)
c.save();c.translate(540,310);c.rotate(-.184);word1(c,"PRO",0,0,250,W1,.13);c.restore()
c.save();c.translate(540,785);c.rotate(-.184);word1(c,"CONTRA",0,0,190,W1,.13,maxw=780);c.restore()
el(c,540,540,96,96,INK);el(c,540,540,82,82,W1);word1(c,"?",540,540,130,INK,0)
s.write_to_png("Profilbild-Pro-Contra.png")
