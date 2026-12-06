#!/usr/bin/env python3
"""v0.12: closing slide: OMU logo -> Osaka University logo (Tanaka, Dome); add Inochi Forum logo."""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.11.pptx"))
s = p.slides[17]
pics = sorted([x for x in s.shapes if x.shape_type == 13 and x.top/914400 > 7.5], key=lambda x: x.left)
omu = pics[1]; assert abs(omu.width/omu.height - 2393/204) < .3
omu._element.getparent().remove(omu._element)
keep = [(x, x.width/914400, x.height/914400) for x in (pics[0], pics[2], pics[3])]
def dims(f, h):
    w, ih = Image.open(os.path.join(H, "img", f)).size; return h*w/ih, h
new = [("logo_osaka.png",)+dims("logo_osaka.png", .72), ("logo_inochi.png",)+dims("logo_inochi.png", .95)]
tot = sum(k[1] for k in keep) + sum(n[1] for n in new)
gap = (18.0 - tot) / 6
if gap < .2:
    sc = (18.0 - 6*.2) / tot; gap = .2
else: sc = 1
order = [("pic", keep[0]), ("new", new[0]), ("pic", keep[1]), ("new", new[1]), ("pic", keep[2])]
x0 = 1.0 + gap
for kind, it in order:
    if kind == "pic":
        x, w, h = it; w *= sc; h *= sc
        x.left = Inches(x0); x.top = Inches(7.75 + (1.35-h)/2); x.width = Inches(w); x.height = Inches(h)
    else:
        f, w, h = it; w *= sc; h *= sc
        s.shapes.add_picture(os.path.join(H, "img", f), Inches(x0), Inches(7.75 + (1.35-h)/2), Inches(w), Inches(h))
    x0 += w + gap
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.12.pptx"))
