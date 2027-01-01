# EP.4 score, one mood per shot, synthesised in code
import numpy as np
from music import *
def none(k,T):pass
def robbed(k,T):
    for i,m in enumerate([64,60,57,56,57,52]):k.add(.15+i*.42,pluck(m,.5,.6),.6)
    for i in range(int(T/.84)+1):k.add(.15+i*.84,tuba([33,32][i%2],.22),.45)
def busy(k,T):
    b=.115;mel=[60,64,67,72,71,67,64,62]
    for i in range(int(T/b)):
        k.add(i*b,pluck(mel[i%8]+(12 if i//8%2 else 0),.2,.5),.4)
        if i%4==0:k.add(i*b,kick(.2),.4)
        if i%4==2:k.add(i*b,noise(.07,3000,50),.1)
def smug(at):
    def fn(k,T):
        for i in range(8):
            if i*.13<at:k.add(i*.13,tuba(36+i%2,.1),.35)   # drum-roll style build
        for d in(0,.16,.32):k.add(at+d*1.0,strings([60,64,67,72],.22 if d<.3 else 1.2),.8)
        for i,m in enumerate([72,76,79,84,79,84]):k.add(at+.5+i*.14,pluck(m,.4,.6),.5)
    return fn
def frozen(k,T):
    k.add(0,strings([57,64,71],T),.4)
    for i,m in enumerate([88,84,83,81,76,83,81,88,84,83]):k.add(.1+i*.36,piano(m,1.2),.32)
def chase(k,T):
    b=.15;mel=[69,72,76,72,68,71,76,71]
    for i in range(int(T/b)):
        if i%2==0:k.add(i*b,tuba([33,40,32,40][i//2%4],.13),.55);k.add(i*b,kick(.15),.4)
        else:
            for m in(57,60,64):k.add(i*b,pluck(m,.12),.2)
            k.add(i*b,noise(.04,5000,70),.08)
        k.add(i*b,pluck(mel[i%8]+(i//16)*1,.2,.65),.5)
def tender(k,T):
    ch=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65)];b=.3;mel=[76,0,79,0,74,0,79,0,72,0,76,0,72,0,69,0]
    for i in range(int(T/b)):
        c=ch[i//4%4]
        if i%4==0:k.add(i*b,piano(c[0],1.6),.5);k.add(i*b,strings(c[1:],b*4.3),.35)
        k.add(i*b,piano(c[1+i%3],1),.25)
        if mel[i%16]:k.add(i*b,piano(mel[i%16],1.4),.5)
# traditional bridal chorus (Wagner, 1850, public domain), played too slowly and tired
BR=[(67,1),(72,.75),(72,.25),(72,2),(67,1),(74,.75),(71,.25),(72,2)]
def bridal(k,T,b=.36,bend=0):
    t=0;i=0
    while t<T:
        m,d=BR[i%8];det=-.35*(t/T)
        for q in(m,m-12,{71:62,74:65}.get(m,64),{71:55,74:59}.get(m,60)):k.add(t,organ(q+det,d*b*.98),.2)
        if d>=1:k.add(t,tuba(36,.3),.35)
        t+=d*b;i+=1
def stop(at):
    def fn(k,T):
        class K:  # tune slows down like a dying record
            def add(s,t,x,g=1.):
                if t<at:k.add(t,x[:max(1,int((at-t)*SR))],g)
        bridal(K(),at,.4)
        n=int(max(.1,T-at-.4)*SR);t=np.arange(n)/SR;k.add(at+.4,np.sin(2*np.pi*46*t)*np.linspace(.1,1,n),.5)
    return fn
def dread(k,T):
    k.add(.25,strings([33,34,45],T,.01),.8)
    for i in range(int(T/.62)):k.add(.3+i*.62,kick(.4,38),.8);k.add(.46+i*.62,kick(.3,34),.5)
    k.add(T-1.0,strings([81,82,87,88],1.0,.015),.35)
