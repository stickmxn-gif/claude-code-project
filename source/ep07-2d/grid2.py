import sys
from PIL import Image
o,n,*c=sys.argv[1:];n=int(n);W,H=196,348;per=max(1,10//n)
rows=-(-len(c)//per);im=Image.new('RGB',(per*(n*W+8),rows*(H+6)))
for i,k in enumerate(c):
    for j in range(n):
        im.paste(Image.open(f'q/{k}_{j}.jpg').resize((W-2,H)),((i%per)*(n*W+8)+j*W,(i//per)*(H+6)))
im.save(o,quality=88)
