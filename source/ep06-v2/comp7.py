import json,subprocess,sys,numpy as np
from PIL import Image
D=json.load(open('t6.json'));N=D['c'][-1];C=json.load(open('caps.json'));E=int(2.2*30);FM=json.load(open('fm.json'));cl=lambda x:min(1,max(0,x))
back=lambda x:1+2.7*(cl(x)-1)**3+1.7*(cl(x)-1)**2
I={q['f']:Image.open(q['f']).convert('RGBA') for q in C};e=[Image.open(f'cap/e{k}.png').convert('RGBA') for k in(0,1)]
def put(im,c,y,k):
    s=.84+.16*back(k);q=c if k>=1 else c.resize((round(1080*s),round(360*s)),Image.BILINEAR);im.paste(q,(540-q.width//2,round(y-200*s)),q)
a,b=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for n in range(a,min(b,N+E)):
    if n<N:
        im=Image.open(f'f3/{FM[n]:04d}.jpg').convert('RGB')
        for q in C:
            if q['a']<=n<q['b']:put(im,I[q['f']],q['y'],(n-q['a']+1)/5)
    else:
        im=Image.new('RGB',(1080,1920),'#0d0b16');h=(n-N)/30
        if h>.2:put(im,e[0],900,(h-.2)/.2)
        if h>.8:put(im,e[1],1040,(h-.8)/.2)
    p.stdin.write(im.tobytes())
p.stdin.close();p.wait()
