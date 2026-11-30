import json, math
from html import escape as e
from pathlib import Path
from PIL import Image
from data import *
GEN=Path(__file__).parent
BASE='https://rgwebd.github.io/davidkingattorney-demo/'
REPO='/davidkingattorney-demo/'
DIM={}
def dims(n):
    if n not in DIM: DIM[n]=Image.open(GEN/'img'/f'{n}.webp').size
    return DIM[n]
def pic(n,alt,cls='',eager=False,attrs=''):
    w,h=dims(n); c=f' class="{cls}"' if cls else ''
    load='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="assets/img/{n}.webp" width="{w}" height="{h}" alt="{e(alt)}"{c} {load} decoding="async" {attrs}>'
P={'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
'pin':'<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
'arrow':'<path d="M5 12h14M13 5l7 7-7 7"/>','clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>','handshake':'<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
'moon':'<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>','shield':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
'doc':'<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>','fax':'<path d="M6 9V2h12v7"/><rect x="2" y="9" width="20" height="9" rx="2"/><path d="M6 14h12v8H6z"/>',
'g':'<path d="M21.8 12.2c0-.7-.1-1.4-.2-2H12v3.9h5.5a4.7 4.7 0 0 1-2 3.1v2.6h3.3c1.9-1.8 3-4.4 3-7.6z"/><path d="M12 22c2.7 0 5-.9 6.7-2.4l-3.3-2.6c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3v2.6A10 10 0 0 0 12 22z"/><path d="M6.4 13.9a6 6 0 0 1 0-3.8V7.5H3a10 10 0 0 0 0 9z"/><path d="M12 6c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3 7.5l3.4 2.6C7.2 7.8 9.4 6 12 6z"/>',
'ext':'<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'}
def ic(n,cls=''): return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
NAV=[('index.html','Home'),('estate-planning.html','Estate Planning'),('business.html','Business Law'),('real-estate.html','Real Estate & 1031'),('about.html','About'),('reviews.html','Reviews'),('contact.html','Contact')]
def stars(v): return f'<span class="stars" style="--v:{v}" role="img" aria-label="{v} out of 5 stars"><i></i></span>'
def status_chip(): return '<span class="status" data-status><span class="dot"></span><span class="txt">Mon–Fri 9 AM–5 PM</span></span>'
def call_btn(cls='',txt=None,attrs='data-mag'): return f'<a class="btn {cls}" href="{TEL}" {attrs}>{ic("phone")}{txt or "Call "+PHONE}</a>'
def req_btn(cls='ghost',txt='Request a call',topic=None):
    q=f'?topic={topic}' if topic else ''
    return f'<a class="btn {cls}" href="contact.html{q}#request">{ic("mail")}{txt}</a>'
def gbp_link(txt='Find us on Google',cls='gbp'): return f'<a class="{cls}" href="{GBP}" target="_blank" rel="noopener">{ic("g")}{txt}</a>'
def chip(t,href=None):
    if href: return f'<a class="chip src" href="{href}" target="_blank" rel="noopener">{t}</a>'
    return f'<span class="chip src">{t}</span>'
FROM_SITE=lambda: chip('From his website',OLD_SITE)
def rating_chip(): return f'<a class="rating" href="{GBP}" target="_blank" rel="noopener" aria-label="Rated {RATING} out of 5 from {NREV} Google reviews. See our Google reviews">{stars(RATING)}<b>{RATING}</b> {NREV} Google reviews</a>'
def ring_svg():
    cx,cy=260,260; n=15; span=math.pi/n; gap=.03; out=[]
    def pt(r,a): return cx+r*math.cos(a),cy+r*math.sin(a)
    for i in range(n):
        a1=math.pi+i*span+gap/2; a2=math.pi+(i+1)*span-gap/2; key=i==n//2
        r1,r2=(236,262) if key else (238,256)
        if key: a1-=.02; a2+=.02
        x1,y1=pt(r2,a1);x2,y2=pt(r2,a2);x3,y3=pt(r1,a2);x4,y4=pt(r1,a1)
        fill='#C8A45C' if key else ('#9C3F2E' if i%2 else '#B65340')
        out.append(f'<path style="--i:{abs(i-n//2)}" d="M{x1:.1f} {y1:.1f}A{r2} {r2} 0 0 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{r1} {r1} 0 0 0 {x4:.1f} {y4:.1f}Z" fill="{fill}"/>')
    return f'<svg class="ring" viewBox="0 -16 520 280" aria-hidden="true">{"".join(out)}</svg>'
def fan_svg():
    cx,cy=236,236; out=[]
    for k in range(1,8):
        a=math.pi+k*math.pi/8; x1,y1=cx+50*math.cos(a),cy+50*math.sin(a); x2,y2=cx+228*math.cos(a),cy+228*math.sin(a)
        out.append(f'<line style="--i:{k}" pathLength="1" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#E5CD93" stroke-width="2.5" stroke-opacity=".55"/>')
    out.append(f'<path style="--i:0" pathLength="1" d="M{cx-150} {cy}A150 150 0 0 1 {cx+150} {cy}" fill="none" stroke="#E5CD93" stroke-width="2" stroke-opacity=".45"/>')
    return f'<svg class="fan" viewBox="0 0 472 472" aria-hidden="true">{"".join(out)}</svg>'
def arch(img,alt,cap=None,ar='4/5',op='50% 50%',eager=False):
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="archf" style="--ar:{ar};--op:{op}">{ring_svg()}<div class="ph">{pic(img,alt,eager=eager)}{fan_svg()}</div><div class="sill"></div><div class="sill2"></div>{c}</figure>'
