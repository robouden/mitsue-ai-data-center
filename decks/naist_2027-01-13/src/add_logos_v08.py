#!/usr/bin/env python3
"""v0.8: v0.7 + more trees, OMU and NAIST logos on the closing slide."""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.7.pptx"))
s = p.slides[-1]
r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(7.75), Inches(18.0), Inches(1.35))
r.fill.solid(); r.fill.fore_color.rgb = RGBColor(255, 255, 255)
r.line.color.rgb = RGBColor.from_string("A9843C"); r.line.width = Pt(1)
# (file, height in inches, tuned for equal visual weight)
logos = []
for f, h in (("logo_moretrees.png", .75), ("logo_omu.png", .62), ("logo_naist.png", .85)):
    path = os.path.join(H, "img", f); w, ih = Image.open(path).size
    logos.append((path, .84 * h * w / ih, .84 * h))
gap = (18.0 - sum(l[1] for l in logos)) / 4
assert gap > .2, gap
x = 1.0 + gap
for path, w, h in logos:
    s.shapes.add_picture(path, Inches(x), Inches(7.75 + (1.35 - h) / 2), Inches(w), Inches(h))
    x += w + gap
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.8.pptx"))
