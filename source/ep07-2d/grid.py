import sys
from PIL import Image
a=list(map(int,sys.argv[2:]));n=7
im=Image.new('RGB',(n*285,((len(a)+n-1)//n)*507))
for k,i in enumerate(a):im.paste(Image.open(f'o/p{i}.jpg').resize((283,503)),(k%n*285,k//n*507))
im.save(sys.argv[1],quality=90)
