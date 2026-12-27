# shared command line: import run; run.main(frame)   ->  epN.py still 1 2 3   |   epN.py start end out.mp4
import sys,os,subprocess
import cairocffi as C
def main(frame,A,W=1080,H=1920):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    if A[1]=="still":
        for v in A[2:]: frame(c,float(v));s.write_to_png(f"n_{float(v):05.1f}.png")
        return
    a,b,out=float(A[1]),float(A[2]),A[3]
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","tmp_"+out],stdin=subprocess.PIPE)
    for i in range(round(a*30),round(b*30)): frame(c,i/30);s.flush();p.stdin.write(bytes(s.get_data()))
    p.stdin.close();assert p.wait()==0;os.rename("tmp_"+out,out)
