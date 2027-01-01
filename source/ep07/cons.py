import json,sys,numpy as np
from one import N
sys.path.insert(0,'../e6b')
from voice6b import load
def f0(x):
    F=[]
    for k in range(0,len(x)-800,160):
        s=x[k:k+800]
        if (s**2).mean()**.5<.02:continue
        s=s-s.mean();a=np.correlate(s,s,'full')[799:];m=a[36:180].argmax()+36
        if a[m]>.5*a[0]:F.append(16000/m)
    return np.median(F) if len(F)>4 else np.nan
for t in(5,):
    x=load(f'w/n{t}.mp3')[::3];al=json.load(open(f'w/n{t}.json'))['alignment'];tx=''.join(al['characters']);st=al['character_start_times_seconds'];en=al['character_end_times_seconds'];p=0;S=[]
    for l in N:k=tx.index(l,p);p=k+len(l);S.append((st[k],en[p-1]))
    P=12*np.log2(np.array([f0(x[int(a*16000):int(b*16000)]) for a,b in S])/200);P-=np.nanmedian(P);print(t,'end %.1f'%S[-1][1],'pitch sd %.2f'%np.nanstd(P),np.round(P,1).tolist())
