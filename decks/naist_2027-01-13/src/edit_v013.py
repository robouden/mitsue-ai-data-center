#!/usr/bin/env python3
"""v0.13: closing slide: remove Osaka University logo (Tanaka: not permitted); re-space remaining logos."""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.12.pptx"))
s = p.slides[17]
w0, h0 = Image.open(os.path.join(H, "img", "logo_osaka.png")).size
pics = sorted([x for x in s.shapes if x.shape_type == 13 and x.top/914400 > 7.5], key=lambda x: x.left)
osaka = [x for x in pics if abs(x.width/x.height - w0/h0) < .02]
assert len(osaka) == 1
osaka[0]._element.getparent().remove(osaka[0]._element)
rest = [x for x in pics if x is not osaka[0]]
tot = sum(x.width/914400 for x in rest); gap = (18.0 - tot) / (len(rest) + 1); x0 = 1.0 + gap
for x in rest:
    x.left = Inches(x0); x0 += x.width/914400 + gap
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.13.pptx"))
