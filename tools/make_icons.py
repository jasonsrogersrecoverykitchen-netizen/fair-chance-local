#!/usr/bin/env python3
"""Generate the original 'FC' icon set with Pillow (no stock art). Run: python3 tools/make_icons.py"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY=(23,64,95); AMBER=(255,183,3); WHITE=(255,255,255)
FONTS=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
def font(size):
    for f in FONTS:
        if os.path.exists(f): return ImageFont.truetype(f,size)
    return ImageFont.load_default(size)
def draw_icon(size, content_scale, rounded):
    S=size*4  # supersample
    im=Image.new("RGBA",(S,S),NAVY+(255,))
    d=ImageDraw.Draw(im)
    cs=content_scale
    f=font(int(S*0.46*cs/0.8))
    tw=d.textlength("FC",font=f); asc,desc=f.getmetrics(); th=asc+desc
    x=(S-tw)/2; y=(S-th)/2-S*0.05*cs
    d.text((x,y),"FC",font=f,fill=WHITE)
    # amber check-mark bar under the letters
    bw=tw*0.78; by=y+th+S*0.01*cs; bh=S*0.045*cs
    d.rounded_rectangle([(S-bw)/2,by,(S+bw)/2,by+bh],radius=bh/2,fill=AMBER)
    im=im.resize((size,size),Image.LANCZOS)
    if rounded:
        mask=Image.new("L",(size,size),0)
        ImageDraw.Draw(mask).rounded_rectangle([0,0,size-1,size-1],radius=int(size*0.22),fill=255)
        out=Image.new("RGBA",(size,size),(0,0,0,0)); out.paste(im,(0,0),mask); return out
    return im
out=os.path.join(ROOT,"icons"); os.makedirs(out,exist_ok=True)
draw_icon(192,0.8,True).save(os.path.join(out,"icon-192.png"))
draw_icon(512,0.8,True).save(os.path.join(out,"icon-512.png"))
draw_icon(512,0.6,False).save(os.path.join(out,"icon-maskable-512.png"))   # full-bleed, content inside safe zone
draw_icon(192,0.6,False).save(os.path.join(out,"icon-maskable-192.png"))
draw_icon(180,0.8,False).convert("RGB").save(os.path.join(out,"apple-touch-icon.png"))  # iOS rounds it
draw_icon(48,0.8,True).save(os.path.join(out,"favicon-48.png"))
print("icons written to", out)
