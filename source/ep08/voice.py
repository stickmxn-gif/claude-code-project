# Puts the recorded voice on the cuts. Never changes its speed: only pauses are shortened.
#   python voice.py all.wav                         one file with every line of voice-script.md in story order
#   python voice.py narrator.wav characters.wav     narrator lines, then the 6 character lines
# Writes voice.npy and plan.json, and voice-check.txt with the time found for each line.
# If a line is cut wrongly, fix its start/end in voice-check.txt and run: python voice.py --fix <same files>
import sys,re,os,subprocess,difflib,numpy as np
from plan import SEG,build
SR=48000;MODEL=os.environ.get('WHISPER','small')
def load(p,SR=SR):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
norm=lambda s:re.sub(r'[^\u0e01-\u0e2e\u0e30\u0e32\u0e33\u0e40-\u0e44]','',s)     # consonants and full vowels only
def hear(path):
    """words with times, heard by Whisper on this computer (nothing is uploaded; the model downloads once)"""
    from faster_whisper import WhisperModel
    M=WhisperModel(MODEL,device='cpu',compute_type='int8');s,_=M.transcribe(load(path,16000),language='th',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    return [(w.word,w.start,w.end) for x in s for w in x.words]
def split(x,lines,words):
    """start and end of each line: match the heard letters to the script, then move each cut to the quietest spot nearby"""
    H='';ht=[]
    for w,a,b in words:
        n=norm(w)
        for i in range(len(n)):H+=n[i];ht.append((a+(b-a)*i/len(n),a+(b-a)*(i+1)/len(n)))
    L=[norm(l) for l in lines];S=''.join(L);tm=[None]*len(S)
    for m in difflib.SequenceMatcher(None,S,H,autojunk=False).get_matching_blocks():
        for k in range(m.size):tm[m.a+k]=ht[m.b+k]
    kn=[i for i,v in enumerate(tm) if v];
    if len(kn)<len(S)*.5:sys.exit('the recording does not match the script closely enough; check that every line is there, in order')
    mid=np.interp(np.arange(len(S)),kn,[sum(tm[i])/2 for i in kn])
    n=480;e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));e=np.convolve(e,np.ones(3)/3,'same');loud=np.where(e>np.percentile(e,95)*.06)[0];cut=[loud[0]*.01];p=0
    for l in L[:-1]:
        p+=len(l);c=(mid[p-1]+mid[p])/2;i=np.arange(max(0,int((c-.3)*100)),min(len(e),int((c+.3)*100)));q=i[np.argmin(e[i]/e.max()+.12*np.abs(i*.01-c))];cut.append(q*.01)
    cut.append((loud[-1]+1)*.01);out=[]
    for a,b in zip(cut,cut[1:]):     # trim the silence on both sides
        r=loud[(loud>=a*100)&(loud<b*100)];out.append((r[0]*.01,(r[-1]+1)*.01) if len(r) else (a,b))
    return out
def main():
    a=[x for x in sys.argv[1:] if x!='--fix'];fix='--fix' in sys.argv
    if not a:sys.exit(__doc__ or 'usage: python voice.py all.wav | narrator.wav characters.wav')
    X=[load(p) for p in a];grp=[list(range(len(SEG)))] if len(a)==1 else [[k for k,s in enumerate(SEG) if s[2]=='n'],[k for k,s in enumerate(SEG) if s[2]!='n']]
    pos={}
    if fix:
        for l in open('voice-check.txt',encoding='utf8'):
            q=l.split('\t')
            if len(q)>=4:pos[int(q[0])]=(int(q[1]),float(q[2]),float(q[3]))
    else:
        for f,(x,ks) in enumerate(zip(X,grp)):
            for k,(s,e) in zip(ks,split(x,[SEG[k][3] for k in ks],hear(a[f]))):pos[k]=(f,s,e)
        with open('voice-check.txt','w',encoding='utf8') as o:
            for k in range(len(SEG)):o.write(f'{k}\t{pos[k][0]}\t{pos[k][1]:.2f}\t{pos[k][2]:.2f}\t{SEG[k][3]}\n')
    ref=.1;clip=[]
    for k in range(len(SEG)):
        f,s,e=pos[k];c=X[f][max(0,int((s-.03)*SR)):int((e+.06)*SR)].copy();m=int(.01*SR);c[:m]*=np.linspace(0,1,m);c[-m:]*=np.linspace(1,0,m);clip.append(c)
    for f in set(p[0] for p in pos.values()):      # one gain per file, so the delivery keeps its dynamics
        ks=[k for k in pos if pos[k][0]==f];j=np.concatenate([clip[k] for k in ks]);g=ref/max(1e-4,(j[np.abs(j)>.01]**2).mean()**.5)
        for k in ks:clip[k]*=g
    def level(k,f):
        c=clip[k][int(f/30*SR):int((f+1)/30*SR)];v=(c**2).mean()**.5/(ref*1.5) if len(c) else 0;return 0 if v<.12 else min(1.,float(v))
    T,at=build([len(c)/SR for c in clip],level);y=np.zeros(int((T[-1]+2.4)*SR),np.float32)
    for c,t in zip(clip,at):i=int(t*SR);y[i:i+len(c)]+=c[:len(y)-i]
    np.save('voice.npy',y);print(len(clip),'lines placed; film is now',round(T[-1]+2.4,1),'s. Check voice-check.txt, then: node build.cjs')
if __name__=='__main__':main()
