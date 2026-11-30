"""Photo prep: old-site photos (Wayback) -> upscaled WebP. Blur ADT yard sign on entry photo."""
from PIL import Image, ImageFilter, ImageDraw
from pathlib import Path
SRC=Path(__file__).parent.parent/'old'; OUT=Path(__file__).parent/'img'; OUT.mkdir(exist_ok=True)
def up(im,f=2):
    im=im.resize((im.width*f,im.height*f),Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
def fblur(im,box,r=10,feather=6):
    b=im.filter(ImageFilter.GaussianBlur(r)); m=Image.new('L',im.size,0)
    ImageDraw.Draw(m).rounded_rectangle(box,radius=8,fill=255); m=m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(b,im,m)
e=Image.open(SRC/'Building_Pics008.jpg').convert('RGB')
e=fblur(e,(116,278,142,302),r=8,feather=4); e=fblur(e,(116,278,142,302),r=8,feather=4)
up(e).save(OUT/'office-entry.webp',quality=86)
w=Image.open(SRC/'Building_Pics010.jpg').convert('RGB')
w=w.crop((40,0,690,425))  # trim distant parked car at far left
up(w).save(OUT/'office-street.webp',quality=86)
s=Image.open(SRC/'Building_Pics007.jpg').convert('RGB'); up(s).save(OUT/'office-sign.webp',quality=86)
p=Image.open(SRC/'DK_WEB_PIC.JPG').convert('RGB'); up(p).save(OUT/'david-king.webp',quality=88)
for f in sorted(OUT.glob('*.webp')): print(f.name,Image.open(f).size)
