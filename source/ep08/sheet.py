import sys,glob
from PIL import Image
n=int(sys.argv[1]);C=sys.argv[3:];w=216;im=Image.new('RGB',(w*n*2,384*((len(C)+1)//2)))
for i,c in enumerate(C):
    for j in range(n):
        try:im.paste(Image.open(f'q/{c}_{j}.jpg').resize((w,384)),((i%2)*n*w+j*w,i//2*384))
        except Exception as e:print(c,j,e)
im.save(sys.argv[2])
