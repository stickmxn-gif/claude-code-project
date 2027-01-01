from gen import *
import os
J2=[(i,j,t) for t in(0,1) for i in range(23) for j in range(len(L[i])) if not os.path.exists(f"p/{i}_{j}_{t}.mp3")]
with TP(2) as p:
    for r in p.map(tts,J2):print(*r,flush=True)
