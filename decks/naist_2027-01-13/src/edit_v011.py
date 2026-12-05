#!/usr/bin/env python3
"""v0.11: slide 16 CHP row -> SymEnergy/Floyd-bioenergy (+dates); SymEnergy logo added on closing slide."""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.10.pptx"))
def settext(shape, new):
    r = shape.text_frame.paragraphs[0].runs
    r[0].text = new
    for x in r[1:]: x.text = ""
s16 = p.slides[15]
for sh in s16.shapes:
    if sh.has_text_frame:
        t = sh.text_frame.text
        if t == "SymEnergy/Floy-bioenergy": settext(sh, "SymEnergy / Floyd-bioenergy")
        elif t == "to request" and abs(sh.top/914400 - 6.86) < .01: settext(sh, "visited 25 Nov")
s = p.slides[17]
pics = sorted([x for x in s.shapes if x.shape_type == 13 and x.top/914400 > 7.5], key=lambda x: x.left)
path = os.path.join(H, "img", "logo_symenergy.png"); w, ih = Image.open(path).size
nh = .62; nw = nh * w / ih
items = [(x, x.width/914400, x.height/914400) for x in pics]
tot = sum(i[1] for i in items) + nw
scale = min(1, (18.0 - 5 * .35) / tot)
gap = (18.0 - tot * scale) / 5
x0 = 1.0 + gap
for x, wi, hi in items:
    x.left = Inches(x0); x.width = Inches(wi*scale); x.height = Inches(hi*scale)
    x.top = Inches(7.75 + (1.35 - hi*scale) / 2); x0 += wi*scale + gap
s.shapes.add_picture(path, Inches(x0), Inches(7.75 + (1.35 - nh*scale) / 2), Inches(nw*scale), Inches(nh*scale))
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.11.pptx"))
