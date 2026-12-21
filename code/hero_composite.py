import pathlib
from PIL import Image, ImageDraw, ImageFont
PKG=pathlib.Path(__file__).resolve().parent.parent
src=sorted((PKG/"hero_source").glob("*.webp"))[0]
im=Image.open(src).convert("RGB")
W,H=im.size
overlay=Image.new("RGB",(W,H),(18,18,18))
mask=Image.new("L",(W,H),0)
md=ImageDraw.Draw(mask)
for y in range(H):
    a=int(235*max(0,1-y/(H*0.55)))
    md.line([(0,y),(W,y)],fill=a)
im=Image.composite(overlay,im,mask)
d=ImageDraw.Draw(im)
def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try: return ImageFont.truetype(p,sz)
        except: pass
    return ImageFont.load_default()
d.text((60,50),"2,723 complaints Founded",font=font(64),fill=(232,163,23))
d.text((60,140),"of 5,755 with a recorded outcome - 2,232 carry none",font=font(40),fill=(255,255,255))
d.text((60,205),"Denver residential health complaints  |  Machine Readable",font=font(30),fill=(180,220,215))
d.text((60,H-55),"Source: Denver Open Data Catalog, Residential_Health_Complaints (7,987 complaints, pulled 2026-12-21)",font=font(24),fill=(220,220,220))
im.save(PKG/"hero.png")
(PKG/"hero-headline.txt").write_text("2,723 complaints Founded\n")
print("hero",im.size)
