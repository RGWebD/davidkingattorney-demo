import sys
from PIL import Image
f,tag,step,scale=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4])
im=Image.open(f); W,H=im.size; n=(H+step-1)//step
for i in range(n):
    c=im.crop((0,i*step,W,min(H,(i+1)*step)))
    if scale!=1: c=c.resize((int(W*scale),int(c.height*scale)))
    c.save(f'/workspace/davidking/shots/{tag}_{i}.png')
print(n)
