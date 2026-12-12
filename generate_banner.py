from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random

W,H=900,310
OUT=Path(__file__).parent/'assets'
OUT.mkdir(exist_ok=True)
# Local fonts used for rendering only; fonts are not distributed.
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
DISPLAY='/usr/share/fonts/truetype/lato/Lato-Heavy.ttf'
if not Path(DISPLAY).exists(): DISPLAY=BOLD
fonts={}
def f(size,weight='mono'):
    k=(size,weight)
    if k not in fonts: fonts[k]=ImageFont.truetype({'mono':FONT,'bold':BOLD,'display':DISPLAY}[weight],size)
    return fonts[k]
BG=(10,15,25); GRID=(19,29,43); INK=(234,245,252); MUTED=(142,166,190); CYAN=(66,220,226); GREEN=(109,232,165); PURPLE=(166,151,255); AMBER=(255,190,100)
scenes=[
 ('01 / IDENTITY','AB A A N'.replace(' ',''),'SAP ABAP Developer','Enterprise systems. Personal automations.','abaan0@github:~$ whoami',CYAN),
 ('02 / AUTOMATION','BUILD. AUTOMATE.','Make repetitive work disappear.','Python  /  APIs  /  Telegram bots','abaan0@github:~$ run --automations',GREEN),
 ('03 / ENGINEERING','KEEP BUILDING.','From ideas to working software.','SAP ABAP  /  Java  /  Web development','abaan0@github:~$ git status',PURPLE),
]
random.seed(13)
particles=[(random.randrange(20,W-20),random.randrange(42,H-22),random.random()) for _ in range(35)]
def frame(scene,t,global_t):
    section,headline,subtitle,body,command,accent=scenes[scene]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    # low-contrast engineering grid and moving scan line
    for x in range(0,W,32):d.line((x,36,x,H-16),fill=GRID)
    for y in range(36,H-16,32):d.line((0,y,W,y),fill=GRID)
    for x,y,p in particles:
        b=0.5+0.5*math.sin(global_t*1.9+p*6.28); d.point((x,y),fill=tuple(int(23+v*b*.28) for v in accent))
    d.rounded_rectangle((1,1,W-2,H-2),radius=14,outline=(39,62,79),width=2)
    d.rectangle((2,2,W-3,35),fill=(18,25,38));d.line((2,35,W-3,35),fill=(42,61,78))
    for i,c in enumerate(((245,110,117),(245,188,92),(103,219,152))):d.ellipse((17+17*i,13,25+17*i,21),fill=c)
    d.text((W//2,18),'abaan0 / developer workspace',font=f(12),fill=MUTED,anchor='mm')
    d.text((W-17,18),'● ONLINE',font=f(11,'bold'),fill=GREEN,anchor='rm')
    d.text((26,54),section,font=f(14,'bold'),fill=accent)
    # headline reveal using horizontal clipping, not unstable per-character layout
    title=Image.new('RGB',(580,65),BG);td=ImageDraw.Draw(title)
    td.text((0,2),headline,font=f(49 if scene==0 else 40,'display'),fill=INK)
    # background transparent compositing via glyph mask
    mask=Image.new('L',title.size);md=ImageDraw.Draw(mask);md.text((0,2),headline,font=f(49 if scene==0 else 40,'display'),fill=255)
    reveal=min(1,max(0,(t+0.12)/0.55));clip=int(title.width*reveal)
    im.paste(title.crop((0,0,clip,65)),(26,77),mask.crop((0,0,clip,65)))
    d=ImageDraw.Draw(im)
    d.text((27,141),subtitle,font=f(19,'bold'),fill=accent)
    d.text((27,175),body,font=f(13),fill=MUTED)
    # terminal output block
    d.rounded_rectangle((24,209,558,264),radius=7,fill=(13,21,33),outline=(38,60,75))
    typed=command[:max(0,int((t-.1)*46))]
    d.text((38,219),typed,font=f(13),fill=accent)
    if int(global_t*2)%2==0:
        x=38+d.textlength(typed,font=f(13));d.rectangle((x+2,220,x+8,233),fill=accent)
    result=['> SAP / ABAP / automation','> workflows ready','> next project: in progress'][scene]
    if t>.9:d.text((38,243),result,font=f(12),fill=MUTED)
    # right panel, each scene unique
    d.rounded_rectangle((585,51,873,264),radius=10,fill=(12,20,32),outline=(43,63,84))
    d.text((600,63),['SYSTEM MAP','WORKFLOW ENGINE','BUILD PIPELINE'][scene],font=f(11,'bold'),fill=MUTED)
    if scene==0:
        cx,cy=729,160
        for rad in (31,58,82):d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline=(35,65,81),width=1)
        for i,(rad,label) in enumerate([(82,'SAP'),(58,'ABAP'),(31,'DEV')]):
            a=global_t*(.72+i*.19)+i*2.15
            x,y=cx+math.cos(a)*rad,cy+math.sin(a)*rad
            d.ellipse((x-5,y-5,x+5,y+5),fill=accent)
        d.rounded_rectangle((cx-25,cy-16,cx+25,cy+16),radius=6,fill=(25,64,79),outline=CYAN)
        d.text((cx,cy),'DEV',font=f(13,'bold'),fill=INK,anchor='mm')
        d.text((600,242),'SAP  ·  ABAP  ·  APIs',font=f(12),fill=MUTED)
    elif scene==1:
        nodes=[(647,117,'INPUT'),(810,117,'API'),(647,202,'PYTHON'),(810,202,'BOT')]
        edges=[(0,1),(0,2),(1,3),(2,3)]
        for j,(a,b) in enumerate(edges):
            x,y,_=nodes[a];xx,yy,_=nodes[b];d.line((x,y,xx,yy),fill=(43,92,77),width=2)
            u=(global_t*.63+j*.22)%1;px=x+(xx-x)*u;py=y+(yy-y)*u;d.ellipse((px-4,py-4,px+4,py+4),fill=GREEN)
        for x,y,l in nodes:
            d.rounded_rectangle((x-43,y-18,x+43,y+18),radius=6,fill=(20,44,43),outline=(63,113,88));d.text((x,y),l,font=f(12,'bold'),fill=INK,anchor='mm')
        d.text((600,242),'TRIGGER  >  PROCESS  >  SEND',font=f(10),fill=MUTED)
    else:
        stages=[('01','DESIGN'),('02','BUILD'),('03','TEST'),('04','SHIP')]
        for i,(n,l) in enumerate(stages):
            y=91+i*39;progress=min(1,max(0,(t-i*.37)*2));d.text((600,y+5),n,font=f(12),fill=MUTED);d.text((628,y+5),l,font=f(12,'bold'),fill=INK)
            d.rounded_rectangle((700,y+4,854,y+16),radius=4,fill=(30,40,60))
            if progress>0:d.rounded_rectangle((700,y+4,700+int(154*progress),y+16),radius=4,fill=PURPLE)
        d.text((600,247),'LEARN  /  ITERATE  /  IMPROVE',font=f(10),fill=MUTED)
    # bottom nav and slide progress
    for i in range(3):
        x=26+i*45;d.rounded_rectangle((x,287,x+37,291),radius=2,fill=accent if i==scene else (41,56,73))
    d.text((W-26,289),'0'+str(scene+1)+' / 03',font=f(12),fill=MUTED,anchor='rm')
    return im

fps=12; per=42
frames=[frame(s,i/fps,(s*per+i)/fps) for s in range(3) for i in range(per)]
# One stable palette minimizes flicker and file size.
palette=frames[30].quantize(colors=160,method=Image.Quantize.MEDIANCUT)
for i in (per+30,per*2+30):
    pass
# Build palette from keyframes of all three scenes.
contact=Image.new('RGB',(W,H*3))
for s in range(3):contact.paste(frames[s*per+30],(0,s*H))
palette=contact.quantize(colors=192,method=Image.Quantize.MEDIANCUT)
q=[x.quantize(palette=palette,dither=Image.Dither.NONE) for x in frames]
q[0].save(OUT/'profile-motion.gif',save_all=True,append_images=q[1:],duration=83,loop=0,optimize=True,disposal=1)
frames[30].save(OUT/'profile-still.png',optimize=True)
contact.save(OUT.parent/'preview.png',optimize=True)
print('Rendered',len(frames),'frames')
