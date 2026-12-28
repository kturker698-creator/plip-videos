import numpy as np,soundfile as sf,json
K=1/1.05
SEG=[(.03,1.02),(1.49,2.86),(3.31,3.66),(4.10,7.52),(7.94,8.49),(8.85,11.40),(11.87,12.24),(12.64,16.13),(16.57,17.15),(17.48,20.12),(20.60,20.95),(21.37,23.57),(24.01,24.56),(24.90,28.19),(28.63,29.41),(29.69,31.35)]
x,sr=sf.read("em.wav");t=.12;st=[];o=[]
for i,(a,b) in enumerate(SEG):
    if i==1:t+=.22
    elif i>=2 and i<14:t+=.30 if i%2==0 else .17
    elif i==14:t+=1.15
    elif i==15:t+=.22
    s=x[int(max(0,a*K-.03)*sr):int((b*K+.07)*sr)].copy();n=int(.012*sr);s[:n]*=np.linspace(0,1,n);s[-n*3:]*=np.linspace(1,0,n*3);st.append(t);o.append((t-.03,s));t+=(b-a)*K
D=round(t+1.3,1);L=np.zeros(int(D*sr)+sr)
for a,s in o:i=int(a*sr);L[i:i+len(s)]+=s
L=L[:int(D*sr)];sf.write("voice.wav",L/np.abs(L).max()*.9,sr)
json.dump(dict(TS=[st[i]-.10 for i in range(2,14,2)],TE=st[13]+(28.19-24.90)*K+.08,E=st[14],U=st[15],D=D,st=st),open("tl.json","w"));print(open("tl.json").read())
