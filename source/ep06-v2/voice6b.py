import subprocess,numpy as np
def load(p):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
rms=lambda x:max(1e-6,(lambda e:e[e>=e.max()*.02].mean()**.5)((x[:len(x)//960*960].reshape(-1,960)**2).mean(1)))
