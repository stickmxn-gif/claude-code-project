# EP.5 score, one mood per shot, synthesised in code
import sys;sys.path.insert(0,'../e4')
import numpy as np
from music import *
from music4 import none,dread,chase
def wonder(k,T):      # nature-documentary: pad + sparse piano
    k.add(0,strings([45,57,64],T+.5),.45)
    for i,m in enumerate([69,76,74,71,72,64,69,76,74,71]):k.add(.1+i*.55,piano(m,1.6),.42)
def monday(k,T):
    for i,m in enumerate([60,59,57,55,53,52,50,48,47,45,43]):k.add(.05+i*.45,pluck(m,.5,.6),.55);k.add(.05+i*.45,tuba([36,31][i%2],.2),.35)
def dread_up(at):
    def fn(k,T):
        for i in range(int(at/.24)):k.add(i*.24,tuba(33+i//3,.14),.42)
        k.add(at+.35,strings([40,46],max(.5,T-at-.3),.02),.5)   # dazed after the bump
        for i,m in enumerate([67,66,65,64,60]):k.add(at+.75+i*.2,pluck(m,.35,.6),.5)
        for i in range(10):
            if at-.3+i*.03<T:k.add(at-.3+i*.03,pluck(60+i*3,.12,.6),.5)
    return fn
def bossa(k,T,tr=0):  # meeting / elevator lounge
    b=.21;ch=[(57,60,64,67),(50,57,60,65),(55,59,62,65),(48,55,59,64)];mel=[76,0,74,72,0,71,72,0,69,0,72,74,0,76,0,72]
    for i in range(int(T/b)+1):
        c=ch[i//8%4]
        if i%8 in(0,3,4,7):k.add(i*b,tuba(c[0]-12+tr,.16),.35)
        if i%8 in(0,3,6):
            for m in c[1:]:k.add(i*b,pluck(m+tr,.3,.4),.22)
        k.add(i*b,noise(.03,7000,90),.06)
        if mel[i%16]:k.add(i*b,organ(mel[i%16]+tr,.24),.16)
def advert(k,T):      # proud airline jingle
    b=.19;ch=[(60,64,67,72),(65,69,72,77),(67,71,74,79),(60,64,67,76)]
    for i in range(int(T/b)+1):
        c=ch[i//8%4]
        if i%8==0:k.add(i*b,strings(c,b*8.3),.55);k.add(i*b,tuba(c[0]-24,.5),.45)
        if i%2==0:k.add(i*b,kick(.2),.35)
        k.add(i*b,pluck(c[[0,1,2,3,2,1,2,3][i%8]]+12,.3,.5),.38)
def icy(k,T):         # too-sweet music box over a cluster
    k.add(0,strings([45,46,52],T,.008),.5)
    for i,m in enumerate([84,88,91,88,84,83,80]):k.add(i*.24,piano(m,1),.4)
def lift(k,T):        # the world lifts off
    k.add(0,strings([33,40,45],T+.4),.9);n=int(T/.3)
    for i in range(n):k.add(i*.3,kick(.5,36),.35+.5*i/n)
    k.add(T*.4,strings([57,64,69,72],T*.6),.7)
def space(at):
    def fn(k,T):
        k.add(0,strings([69,76,83],at+.2,.006),.35)
        k.add(at,strings([60,64,67,71],T-at+.3),.5)
        for i,m in enumerate([72,76,79,83,84,88]):k.add(at+.05+i*.2,piano(m,1.6),.4)
    return fn
def heaven(at):       # choir-like organ, then the floor goes
    def fn(k,T):
        b=max(.5,at/4)
        for i,c in enumerate([(60,64,67,72),(65,69,72,77),(67,71,74,79),(72,76,79,84)]):
            k.add(i*b,strings(c,b*1.25,.007),.7)
            for m in c[:3]:k.add(i*b,organ(m,b*.98),.13)
        n=int((T-at)/.075)
        for i in range(n):k.add(at+i*.075,pluck(88-i%44,.16,.7),.5);
        for i in range(0,n,2):k.add(at+i*.075,kick(.12),.35)
    return fn
def slowmo(k,T):
    k.add(0,strings([38,45,50],T+.2,.003),.7);t=0;
    while t<T:k.add(t,kick(.6,34),.8);k.add(t+.2,kick(.4,30),.5);t+=.95
    k.add(T-1.2,strings([74,75,81],1.2,.02),.4)
def cheery(stop):
    def fn(k,T):
        b=.15
        for i in range(int(stop/b)):k.add(i*b,pluck([72,76,79,76,74,77,79,83][i%8],.3,.5),.55);(i%2==0) and k.add(i*b,tuba([36,43][i//2%2],.14),.4)
        k.add(stop+.1,strings([40,47,52],max(.4,T-stop)),.5)
    return fn
def calm(k,T):
    k.add(.1,strings([48,55,60],T),.5);k.add(.3,piano(72,2),.5);k.add(.9,piano(67,2),.4)
def admit(at):        # opening tune returns, ends on a wrong-footed plunk
    def fn(k,T):
        k.add(0,strings([45,57,64],at+.3),.4)
        for i,m in enumerate([69,76,74,71,72,64]):
            if i*.5<at:k.add(.05+i*.5,piano(m,1.6),.45)
        k.add(at+1.05,tuba(36,.3),.6);k.add(at+1.05,pluck(72,.4,.6),.6)
    return fn
