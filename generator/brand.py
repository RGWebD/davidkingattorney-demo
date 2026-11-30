"""David A. King, Attorney at Law — new vector mark: the office's brick arch (voussoirs + keystone) over its fanlight window, on a sill.
Wordmark set like the brick monument sign (engraved Roman caps). Text -> paths."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg, math
from PIL import Image
from pathlib import Path
G=Path(__file__).parent; B=G/'brand'; B.mkdir(exist_ok=True)
PINE='#14302A'; PINE2='#1E4237'; BRICK='#9C3F2E'; BRICK2='#B65340'; GOLD='#C8A45C'; GOLD2='#E5CD93'; PAPER='#F5EEE1'; INK='#1A1915'
SF='/usr/share/fonts/truetype/sand-box/google/'
CZ=instantiateVariableFont(TTFont(SF+'Cinzel/Cinzel-VariableFont_wght.ttf'),{'wght':700})
CZ5=instantiateVariableFont(TTFont(SF+'Cinzel/Cinzel-VariableFont_wght.ttf'),{'wght':600})
def text_path(f,s,size,x=0,y=0,track=0):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); sc=size/f['head'].unitsPerEm; d=[]; cx=x
    for ch in s:
        if ch==' ': cx+=size*.3+track; continue
        g=cm[ord(ch)]; pen=SVGPathPen(gs); gs[g].draw(TransformPen(pen,(sc,0,0,-sc,cx,y))); d.append(pen.getCommands()); cx+=f['hmtx'][g][0]*sc+track
    return ' '.join(d),cx-track
def pt(cx,cy,r,a): return cx+r*math.cos(a),cy+r*math.sin(a)
def ring_seg(cx,cy,r1,r2,a1,a2):
    x1,y1=pt(cx,cy,r2,a1);x2,y2=pt(cx,cy,r2,a2);x3,y3=pt(cx,cy,r1,a2);x4,y4=pt(cx,cy,r1,a1)
    return f'M{x1:.1f} {y1:.1f}A{r2} {r2} 0 0 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{r1} {r1} 0 0 0 {x4:.1f} {y4:.1f}Z'
def emblem(brick=BRICK,gold=GOLD,glass=PINE2,mono=None):
    """512 grid. Returns inner svg."""
    cx,cy=256,350; n=11; gap=.035; out=[]
    span=math.pi/n
    for i in range(n):
        a1=math.pi+i*span+gap/2; a2=math.pi+(i+1)*span-gap/2
        if i==n//2:
            # keystone: taller, gold
            out.append(f'<path d="{ring_seg(cx,cy,150,222,a1-.03,a2+.03)}" fill="{mono or gold}"/>')
        else:
            out.append(f'<path d="{ring_seg(cx,cy,150,196,a1,a2)}" fill="{mono or brick}"/>')
    # fanlight
    out.append(f'<path d="M{cx-134} {cy}A134 134 0 0 1 {cx+134} {cy}Z" fill="{glass if not mono else "none"}" stroke="{mono or gold}" stroke-width="10"/>')
    for k in range(1,8):
        a=math.pi+k*math.pi/8; x1,y1=pt(cx,cy,46,a); x2,y2=pt(cx,cy,132,a)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{mono or gold}" stroke-width="8" stroke-linecap="round"/>')
    out.append(f'<path d="M{cx-92} {cy}A92 92 0 0 1 {cx+92} {cy}" fill="none" stroke="{mono or gold}" stroke-width="5" opacity=".75"/>')
    out.append(f'<path d="M{cx-46} {cy}A46 46 0 0 1 {cx+46} {cy}Z" fill="{mono or gold}"/>')
    # sill
    out.append(f'<rect x="40" y="{cy+8}" width="432" height="26" rx="4" fill="{mono or gold}"/>')
    out.append(f'<rect x="78" y="{cy+44}" width="356" height="10" rx="3" fill="{mono or brick}"/>')
    return ''.join(out)
def svg(w,h,inner,vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{inner}</svg>'
EMB_VB='20 110 472 300'   # tight crop of arch+sill
def write(name,s): (B/name).write_text(s)
write('emblem.svg',svg(472,300,emblem(),EMB_VB))
write('emblem-light.svg',svg(472,300,emblem(brick=BRICK2,gold=GOLD2,glass='#21463B'),EMB_VB))
write('emblem-1color.svg',svg(472,300,emblem(mono=INK),EMB_VB))
# wordmark
def word(col1,col2,x0,y0,s1=64,s2=25):
    d1,w1=text_path(CZ,'DAVID A. KING',s1,x0,y0,track=3)
    d2,w2=text_path(CZ5,'ATTORNEY AT LAW',s2,x0+2,y0+44,track=9.2)
    return f'<path d="{d1}" fill="{col1}"/><path d="{d2}" fill="{col2}"/>',max(w1,w2)
def lockup(dark):
    brick,gold,glass=(BRICK2,GOLD2,'#21463B') if dark else (BRICK,GOLD,PINE2)
    w,wd=word(PAPER if dark else PINE, gold if dark else BRICK, 200,92)
    e=f'<g transform="translate(-6,-34) scale(.4)">{emblem(brick,gold,glass)}</g>'
    # rule under name
    return svg(int(wd)+16,150,e+w)
write('logo-h-dark-on-light.svg',lockup(False)); write('logo-h-light-on-dark.svg',lockup(True))
w1,wd=word(INK,INK,200,92); write('logo-h-1color.svg',svg(int(wd)+16,150,f'<g transform="translate(-6,-34) scale(.4)">{emblem(mono=INK)}</g>'+w1))
# stacked
d1,w1=text_path(CZ,'DAVID A. KING',64,0,0,track=3); d2,w2=text_path(CZ5,'ATTORNEY AT LAW',25,0,0,track=9.2)
W=600
st=f'<g transform="translate({(W-472*.9)/2-20*.9},{-110*.9+20}) scale(.9)">{emblem()}</g><path transform="translate({(W-w1)/2},340)" d="{d1}" fill="{PINE}"/><path transform="translate({(W-w2)/2},384)" d="{d2}" fill="{BRICK}"/>'
write('logo-stacked.svg',svg(W,410,st))
# favicon: emblem on pine tile, bolder (fewer rays visible at small size is fine)
fav=f'<rect width="512" height="512" rx="96" fill="{PINE}"/><g transform="translate({30-20*.96:.1f},{(512-300*.96)/2-110*.96:.1f}) scale(.96)">{emblem(BRICK2,GOLD2,"#21463B")}</g>'
write('favicon.svg',svg(512,512,fav))
for s in (16,32,180,512): cairosvg.svg2png(bytestring=svg(512,512,fav).encode(),write_to=str(B/f'fav-{s}.png'),output_width=s,output_height=s)
Image.open(B/'fav-512.png').save(B/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
# presentation sheet
sheet=f'''<rect width="1400" height="900" fill="{PAPER}"/>
<g transform="translate(60,60)">{(B/"logo-h-dark-on-light.svg").read_text().replace('<svg','<svg x="0" y="0"')}</g>
<rect x="0" y="260" width="1400" height="220" fill="{PINE}"/><g transform="translate(60,300)">{(B/"logo-h-light-on-dark.svg").read_text()}</g>
<g transform="translate(60,520)">{(B/"logo-stacked.svg").read_text().replace('width="600" height="410"','width="420" height="287"')}</g>
<g transform="translate(560,540)"><image href="data:image/png;base64,{__import__("base64").b64encode((B/"fav-180.png").read_bytes()).decode()}" width="120" height="120"/>
<image x="150" y="44" href="data:image/png;base64,{__import__("base64").b64encode((B/"fav-32.png").read_bytes()).decode()}" width="32" height="32"/>
<image x="200" y="52" href="data:image/png;base64,{__import__("base64").b64encode((B/"fav-16.png").read_bytes()).decode()}" width="16" height="16"/></g>
<g transform="translate(560,700)">''' + ''.join(f'<rect x="{i*130}" y="0" width="110" height="80" rx="10" fill="{c}" stroke="#0002"/><text x="{i*130}" y="104" font-family="monospace" font-size="15" fill="{INK}">{c}</text>' for i,c in enumerate([PINE,BRICK,GOLD,GOLD2,PAPER,INK])) + '</g>'
write('sheet.svg',svg(1400,900,sheet))
cairosvg.svg2png(bytestring=(B/'sheet.svg').read_bytes(),write_to=str(G.parent/'logo_sheet_v1.png'),output_width=1400)
print('ok')
