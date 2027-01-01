import json,numpy as np
from one import N,T
from score import load
def spans(f,lines,full):
    al=json.load(open(f'w/{f}.json'))['alignment'];tx=''.join(al['characters']);st=al['character_start_times_seconds'];en=al['character_end_times_seconds'];p=0;o=[]
    for l in lines:k=tx.index(l,p);p=k+len(l);o.append((st[k],en[p-1]))
    return o
def f0(x):
    q=x[:len(x)//160*160];F=[]
    for k in range(0,len(x)-800,160):
        s=x[k:k+800]
        if (s**2).mean()**.5<.02:continue
        s=s-s.mean();a=np.correlate(s,s,'full')[799:];m=a[36:180].argmax()+36
        if a[m]>.5*a[0]:F.append(16000/m)
    return np.median(F) if len(F)>4 else np.nan
if __name__=="__main__":
    for t in range(4):
        x=load(f'w/n{t}.mp3');S=spans(f'n{t}',N,0);P=np.array([f0(x[int(a*16000):int(b*16000)]) for a,b in S]);Lv=np.array([20*np.log10((x[int(a*16000):int(b*16000)]**2).mean()**.5) for a,b in S]);R=np.array([len(l)/(b-a) for l,(a,b) in zip(N,S)]);st=12*np.log2(P/np.nanmedian(P))
        print(t,'pitch sd %.2f st max %.1f | level sd %.1f | rate %.1f sd %.1f'%(np.nanstd(st),np.nanmax(abs(st)),Lv.std(),R.mean(),R.std()),np.round(st,1).tolist(),'gaps',[round(S[i+1][0]-S[i][1],2) for i in range(21)])
    from gen import L
    import g3
    P=[];
    for i,k in enumerate([6,4,4,6,4,4,6,8,6,6,6,4,8,6,6,4,4,8,6,4,6]):P.append(f0(load(f'p/{i}_0_{k}.mp3')))
    P=np.array(P);print('old pitch sd %.2f st'%np.nanstd(12*np.log2(P/np.nanmedian(P))))
