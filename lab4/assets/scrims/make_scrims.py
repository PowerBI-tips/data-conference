# Builds the Lab 4 scrim backgrounds (1920x1080) from src-dark.jpg.
# Run from this folder: python3 make_scrims.py (needs Pillow).
from PIL import Image, ImageDraw, ImageOps
W,H=1920,1080; M=40; G=24; HEADER=90; R=12; A=204; S=2
src=ImageOps.fit(Image.open('src-dark.jpg').convert('RGB'),(W,H),Image.LANCZOS)
L,T,Rt,B=M,HEADER,W-M,H-M  # content area
cw,ch=Rt-L,B-T
def cols(n,x0,x1):
    w=(x1-x0-G*(n-1))/n
    return [(round(x0+i*(w+G)),round(x0+i*(w+G)+w)) for i in range(n)]
layouts={
 'scrim-kpi-main':[(a,T,b,T+180) for a,b in cols(4,L,Rt)]+[(L,T+180+G,Rt,B)],
 'scrim-three-columns':[(a,T,b,B) for a,b in cols(3,L,Rt)],
 'scrim-single-panel':[(L,T,Rt,B)],
 'scrim-third-two-thirds':[(L,T,L+605,B),(L+605+G,T,Rt,B)],
}
outs={}
for name,boxes in layouts.items():
    ov=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(ov)
    for x0,y0,x1,y1 in boxes:
        d.rounded_rectangle((x0*S,y0*S,x1*S-1,y1*S-1),radius=R*S,fill=A)
    mask=ov.resize((W,H),Image.LANCZOS)
    img=src.copy(); img.paste(Image.new('RGB',(W,H),'white'),(0,0),mask)
    img.save(name+'.png',optimize=True); outs[name]=img
    print(name,[(x0,y0,x1-x0,y1-y0) for x0,y0,x1,y1 in boxes])
# preview sheet
tw,th,p=900,506,30
sheet=Image.new('RGB',(2*tw+3*p,2*th+3*p+40),(30,30,30)); d=ImageDraw.Draw(sheet)
for i,(n,img) in enumerate(outs.items()):
    x=p+(i%2)*(tw+p); y=p+(i//2)*(th+p+20)
    sheet.paste(img.resize((tw,th),Image.LANCZOS),(x,y)); d.text((x,y+th+4),n+'.png',fill='white')
sheet.save('preview-sheet.png')
