import numpy as np
from cons import spans
from one import N
from score import load
for t in range(4):
    x=load(f'w/n{t}.mp3');S=spans(f'n{t}',N,0)
    for i in(11,15):
        a,b=S[i];o=[]
        for k in range(int(a*16000),int(b*16000)-800,640):
            s=x[k:k+800]
            if (s**2).mean()**.5<.02:o.append(0);continue
            s=s-s.mean();c=np.correlate(s,s,'full')[799:];m=c[36:180].argmax()+36;o.append(int(16000/m) if c[m]>.45*c[0] else -1)
        print(t,N[i],round(b-a,2),o)
