import json,subprocess,sys
from PIL import Image
T=json.load(open('T.json'));M=json.load(open('meta.json'));FR=[round(t*30) for t in T];N=FR[-1];a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
cur=-1
from PIL import ImageChops
for n in range(a,min(b,N+66)):
    if n>=N:im=Image.new('RGB',(720,1280),'#2A1208') if n<N+6 else E
    if n>=N-1 and 'E' not in globals():E=Image.open('end.png').convert('RGB')
    if n<N:
        k=max(i for i in range(len(M)) if FR[i]<=n)
        if k!=cur:I=Image.open(f'o/n{k}.jpg').convert('RGB');C=Image.open(f'o/c{k}.png').convert('RGBA');cur=k
        u=n-FR[k];L=FR[k+1]-FR[k];z=1+.045*u/L+(.05*(1-min(1,u/5))**2 if M[k].get('hi') else 0)
        w,h=1080/z,1920/z;im=I.transform((720,1280),Image.EXTENT,((1080-w)/2,(1920-h)*.45,(1080+w)/2,(1920-h)*.45+h),Image.BICUBIC);im.paste(C,(0,0),C)
    pr.stdin.write(im.tobytes())
pr.stdin.close();pr.wait()
