import glob,subprocess,numpy as np
def load(p):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
import re
if __name__!="__main__":glob.glob=lambda *a:[]
for f in sorted(glob.glob('p/*.mp3'),key=lambda f:[int(x) for x in re.findall(r'\d+',f)]):
    if int(f[:-4].split('_')[-1])<4:continue
    x=load(f);q=x[:len(x)//320*320].reshape(-1,320);e=np.sqrt((q**2).mean(1));v=e>e.max()*.06;F=[]
    for k in np.where(e>e.max()*.15)[0]:
        s=x[k*320:k*320+800]
        if len(s)<800:continue
        s=s-s.mean();a=np.correlate(s,s,'full')[799:];m=a[32:200].argmax()+32
        if a[m]>.4*a[0]:F.append(16000/m)
    F=np.array(F) if len(F)>3 else np.array([1,1.]);print(f,'len %.2f speech %.2f  f0 %d spread %.1f st  dyn %.1f dB'%(len(x)/16000,v.sum()*.02,np.median(F),12*np.log2(np.percentile(F,92)/np.percentile(F,8)),20*np.log10(np.percentile(e[v],95)/np.percentile(e[v],25))))
