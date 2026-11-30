#!/usr/bin/env python3
"""Static site generator: David A. King, Attorney at Law demo (RGWebD). Facts + sources: data.py / ../notes.md.
Usage: python3 build.py [outdir]"""
import json, shutil, sys, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
GEN=Path(__file__).parent; sys.path.insert(0,str(GEN))
from common import *
from p_home import home
from p_estate import estate
from p_business import business
from p_re import realestate
from p_rest import about, reviews, contact, notfound
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else GEN.parent/'site'
if OUT.exists():
    for p in OUT.iterdir():
        if p.name=='.git': continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()
OUT.mkdir(exist_ok=True)
A=OUT/'assets'; (A/'img').mkdir(parents=True); (A/'fonts').mkdir()
for f in (GEN/'img').glob('*.webp'): shutil.copy(f,A/'img'/f.name)
for f in (GEN/'fonts').glob('*.woff2'): shutil.copy(f,A/'fonts'/f.name)
css=''.join((GEN/'src'/n).read_text()+'\n' for n in ['faces.css','s1.css','s2.css','s3.css','s4.css'])
(A/'styles.css').write_text(css)
shutil.copy(GEN/'src'/'script.js',A/'script.js')
for f in ['logo-h-dark-on-light.svg','logo-h-light-on-dark.svg','emblem.svg','emblem-light.svg','favicon.svg','logo-stacked.svg']: shutil.copy(GEN/'brand'/f,A/f)
shutil.copy(GEN/'brand'/'favicon.ico',OUT/'favicon.ico'); shutil.copy(GEN/'brand'/'fav-180.png',OUT/'apple-touch-icon.png'); shutil.copy(GEN/'brand'/'fav-512.png',A/'icon-512.png')
# OG image: entry photo + logo panel
og=Image.new('RGB',(1200,630),(20,48,42)); ph=Image.open(GEN/'img'/'office-entry.webp').convert('RGB')
W,H=ph.size; cw=int(H*520/630); ph=ph.crop(((W-cw)//2,0,(W-cw)//2+cw,H)).resize((520,630),Image.LANCZOS); og.paste(ph,(680,0))
dr=ImageDraw.Draw(og); SF='/usr/share/fonts/truetype/sand-box/google/'
def tf(p,sz,var=None):
    f=ImageFont.truetype(p,sz)
    if var:
        try: f.set_variation_by_axes(var)
        except Exception: pass
    return f
fc=tf(SF+'Cinzel/Cinzel-VariableFont_wght.ttf',76,[700]); fc2=tf(SF+'Cinzel/Cinzel-VariableFont_wght.ttf',30,[600]); fs=tf(SF+'Libre Franklin/LibreFranklin-VariableFont_wght.ttf',27,[500])
mk=Image.open(GEN/'brand'/'fav-512.png').convert('RGBA').resize((120,120)); og.paste(mk,(60,60),mk)
dr.text((60,220),'DAVID A. KING',font=fc,fill=(245,238,225)); dr.text((64,312),'ATTORNEY AT LAW',font=fc2,fill=(229,205,147))
dr.text((64,400),'Business & estate planning law',font=fs,fill=(220,228,222)); dr.text((64,442),'1416 Kingsley Ave · Orange Park, FL',font=fs,fill=(220,228,222)); dr.text((64,500),f'★ {RATING} · {NREV} Google reviews · {PHONE}',font=fs,fill=(229,205,147))
og.save(A/'og-image.jpg',quality=86)
lw=re.search(r'width="(\d+)" height="(\d+)"',(GEN/'brand'/'logo-h-light-on-dark.svg').read_text()).groups()
pages={'index.html':home(),'estate-planning.html':estate(),'business.html':business(),'real-estate.html':realestate(),'about.html':about(),'reviews.html':reviews(),'contact.html':contact(),'404.html':notfound()}
for n,h in pages.items():
    h=h.replace('width="300" height="59"',f'width="{lw[0]}" height="{lw[1]}"')
    (OUT/n).write_text(h)
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n# Design preview: pages carry noindex.\nSitemap: '+BASE+'sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if n=="index.html" else n}</loc></url>' for n in pages if n!='404.html')+'</urlset>\n')
areas='\n'.join(f'- {t}: {d}' for _,t,d in AREAS)
(OUT/'llms.txt').write_text(f'''# {NAME}
> Business and estate planning law office of attorney David A. King, {ADDR}. Practicing in Orange Park since 1986. Design preview by RGWebD (not the official website).

- Phone: {PHONE} · Fax: {FAX} · Email: {EMAIL}
- Hours: Monday–Friday 9:00 AM–5:00 PM; closed Saturday and Sunday. Phones answered at lunchtime; evening appointments available upon request.
- Google Business Profile: {GBP} (rated {RATING} from {NREV} Google reviews)
- Current website: {OLD_SITE}
- The Florida Bar: David Albert King, Bar #{BAR_NO}, member in good standing ({BAR_URL})
- Accessibility (Google): {", ".join(ACCESS)}

## Areas of practice
{areas}

## Background (from his website)
- B.S. Business Administration, The Ohio State University, 1975, cum laude; J.D., Florida State University, 1981.
- Opened his Orange Park office in 1986 after relocating from Dayton, Ohio.
- President, Clay County Bar Association (1989–1990, 2011); Legal Counsel, Clay County Chamber of Commerce (1987–2005, 2011–2013).
- Author of the bills behind Florida Statutes 201.02(7) (HB 153, law May 30, 1997) and HB 791 (law in 2001; his site lists F.S. 222.25(3)).

## Pages
- {BASE}: Home
- {BASE}estate-planning.html: Wills, trusts, gifting, advance directives
- {BASE}business.html: Entity formation, purchase or sale of a business, franchises
- {BASE}real-estate.html: Commercial real estate and 1031 exchanges (45/180-day periods)
- {BASE}about.html: Biography, timeline, the laws he helped write
- {BASE}reviews.html: Google reviews
- {BASE}contact.html: Phone, email, hours, directions, map

{DISCLAIMER}
''')
(OUT/'.nojekyll').write_text('')
print('built',OUT)
