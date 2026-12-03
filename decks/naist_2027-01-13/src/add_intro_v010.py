#!/usr/bin/env python3
"""v0.10: v0.9 + new slide 8 'Hello! I'm Rob' (clear James->Rob handover, newborn photo). 18 slides."""
import os, re, copy
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.9.pptx"))
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
RN = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
S = list(p.slides)
james, rob_old8, rob9 = S[1], S[7], S[8]
byid = lambda s, i: next(x for x in s.shapes if x.shape_id == i)

new = p.slides.add_slide(james.slide_layout)
for sh in list(new.shapes): sh._element.getparent().remove(sh._element)
tree = new.shapes._spTree
def clone(src_shape):
    el = copy.deepcopy(src_shape._element); tree.append(el); return el
def settext(el, txt):
    ts = el.findall(".//" + A + "t"); ts[0].text = txt
    for t in ts[1:]: t.getparent().getparent().remove(t.getparent())
def geom(el, x, y, w, h):
    xf = el.find(".//" + A + "xfrm")
    xf.find(A + "off").set("x", str(int(Inches(x)))); xf.find(A + "off").set("y", str(int(Inches(y))))
    xf.find(A + "ext").set("cx", str(int(Inches(w)))); xf.find(A + "ext").set("cy", str(int(Inches(h))))

# background picture (Rob style), relationship re-linked
bg = clone(byid(rob9, 36)); rid = bg.find(".//" + A + "blip").get(RN + "embed")
nrid = new.part.relate_to(rob9.part.related_part(rid), RT.IMAGE)
bg.find(".//" + A + "blip").set(RN + "embed", nrid)
tree.remove(bg); tree.insert(2, bg)

# framed newborn photo + caption
fr = clone(byid(james, 63)); geom(fr, 10.2, 1.9, 8.7, 4.75)
pic = new.shapes.add_picture(os.path.join(H, "img", "rob_born_1958_upscaled.jpg"), Inches(10.33), Inches(2.03), width=Inches(8.44))
pic._element.find(".//" + "{http://schemas.openxmlformats.org/presentationml/2006/main}cNvPr").set("descr", "Rob Oudendijk as a newborn, 1958")
fr_h = pic.height / 914400 + 0.26; geom(fr, 10.2, 1.9, 8.7, fr_h)
cap = clone(byid(james, 77)); geom(cap, 10.2, 1.9 + fr_h + 0.35, 8.7, 1.2)
settext(cap, "We are all born without clothes. We are all the same. Humans.")
cap.find(".//" + A + "rPr").set("sz", "2800")
cap.find(".//" + A + "bodyPr").set("wrap", "square")
st = clone(byid(james, 65)); settext(st, "生")

# left column: label, title, bullets, two stats
lab = clone(byid(james, 66)); settext(lab, "The village now · 御杖村から")
ttl = clone(byid(james, 67))
ts = ttl.findall(".//" + A + "t"); ts[0].text = "Hello! "; ts[1].text = "I’m Rob"
for t in ts[2:]: t.getparent().getparent().remove(t.getparent())
bl = clone(byid(james, 69)); geom(bl, 1.33, 3.68, 8.5, 4.16); paras = bl.findall(".//" + A + "p")
tmpl = paras[0]
for pa in paras: pa.getparent().remove(pa)
body = bl.find(".//{http://schemas.openxmlformats.org/presentationml/2006/main}txBody")
for a, b, c in (("I live in ", "Mitsue village", ", in the middle of these tree farms."),
                ("I work on the ", "Mitsue Project", ": wood, energy, and a forest that comes back."),
                ("I was born in ", "1958", ", in the middle of Japan’s great planting boom.")):
    pa = copy.deepcopy(tmpl); rs = pa.findall(A + "r")
    rs[0].find(A + "t").text = a; rs[1].find(A + "t").text = b; rs[2].find(A + "t").text = c
    for r in rs[3:]: pa.remove(r)
    body.append(pa)
for i in (70, 73): clone(byid(james, i))
n1 = clone(byid(james, 71)); settext(n1, "1958")
l1 = clone(byid(james, 72)); settext(l1, "the year I was born")
n2 = clone(byid(james, 74)); settext(n2, "1.27M")
l2 = clone(byid(james, 75)); settext(l2, "seedlings planted in Mitsue, 1961–67"); geom(l2, 6.11, 9.53, 4.9, 0.34)

# tags (top), footer, progress bar (from old slide 8), speaker notes
tg = clone(byid(rob9, 32)); settext(tg, "← JAMES · 7"); geom(tg, 1.22, 0.44, 2.5, 0.4)
tt = clone(byid(rob9, 33)); settext(tt, "James’s question: now from inside the village."); geom(tt, 3.92, 0.39, 8.3, 0.5)
for sh in rob_old8.shapes:
    if sh.shape_id >= 90: clone(sh)
new.notes_slide.notes_text_frame.text = (
    "(~45 s) HANDOVER. James has just asked: 'What should these mountains look like when you are 50?' ROB: 'Let me answer from where I live.' "
    "Hello, I’m Rob. I live in Mitsue, among these tree farms. I was born in 1958, the same hinge year in James’s story, and I am 68 now. "
    "Point at the photo: 'We are all born without clothes. We are all the same. Humans.' The forest was planted by people who thought 50 years ahead; I am asking what we do with it now. "
    "EDIT the three bullets to say what you want to say about yourself (draft wording only). Photo: Rob’s own newborn photo, upscaled; OK'd for the public repo.")

# move to position 8
lst = p.slides._sldIdLst; ids = list(lst); el = ids[-1]; lst.remove(el); lst.insert(7, el)

# handover cue on James's last slide
for sh in james.part.package.presentation_part.presentation.slides[6].shapes:
    if sh.shape_id == 154:
        settext(sh._element, "Hold that question. Now over to Rob → ロブへ")

# renumber: counters, cross-reference tags, notes, progress bar
slides = list(p.slides); N = len(slides)
for idx, s in enumerate(slides, 1):
    for sh in s.shapes:
        if not sh.has_text_frame: continue
        for r in sh._element.findall(".//" + A + "t"):
            t = r.text or ""
            m = re.fullmatch(r"(\d\d) / 17", t)
            if m: r.text = f"{idx:02d} / {N}"
            m = re.fullmatch(r"→ ROB · (\d+)", t)
            if m and int(m.group(1)) >= 8: r.text = f"→ ROB · {int(m.group(1)) + 1}"
            m = re.fullmatch(r"← JAMES · (\d+)", t)
            # James slide numbers (<8) are unchanged
S[0].notes_slide.notes_text_frame.text = (S[0].notes_slide.notes_text_frame.text
    .replace("Rob (8-17)", "Rob (8-18; slide 8 is Rob’s hello)").replace("returns on slide 17", "returns on slide 18"))
# 'tag' on slide 2 etc. pointed to Rob's old 8 = new 9 : handled by the +1 rule above.

TRI = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
def barshapes(s):
    return [x for x in s.shapes if x.top / 914400 > 10.5 and x.name != "TextBox 89" and not (x.has_text_frame and x.text_frame.text.strip())]
def pairs(s):
    sh = barshapes(s)
    base = [x for x in sh if x.width / 914400 > 5][0]
    rest = [x for x in sh if x is not base]
    return rest[0::2], rest[1::2]
def fillof(sh): return sh._element.spPr.find(A + "solidFill")
def setfill(sh, f):
    sp = sh._element.spPr; old = sp.find(A + "solidFill"); i = list(sp).index(old); sp.remove(old); sp.insert(i, copy.deepcopy(f))
orig = {id(s): (o) for s, o in zip([S[0], S[1], S[2], S[3], S[4], S[5], S[6], S[7]], [1, 2, 3, 4, 5, 6, 7, 8])}
for idx, s in enumerate(slides, 1):
    if idx in (1, N): continue
    old_o = idx if idx <= 8 else idx - 1          # template index in the old 17-tree bar
    tri, trk = pairs(s)
    if len(tri) != 17: print("skip", idx, len(tri)); continue
    done, cur, fut = (fillof(tri[0]), fillof(trk[0])), (fillof(tri[old_o - 1]), fillof(trk[old_o - 1])), (fillof(tri[16]), fillof(trk[16]))
    done = tuple(copy.deepcopy(x) for x in done); cur = tuple(copy.deepcopy(x) for x in cur); fut = tuple(copy.deepcopy(x) for x in fut)
    base = [x for x in barshapes(s) if x.width / 914400 > 5][0]
    dx = tri[16].left - tri[15].left
    t18 = copy.deepcopy(tri[16]._element); k18 = copy.deepcopy(trk[16]._element)
    trk[16]._element.addnext(t18); t18.addnext(k18)
    for e in (t18, k18):
        e.find(".//" + TRI + "cNvPr").set("id", str(900 + idx * 2 + (e is k18)))
        o = e.find(".//" + A + "off"); o.set("x", str(int(o.get("x")) + dx))
    tri, trk = pairs(s); assert len(tri) == 18
    base.width = base.width + dx
    for sh in [base] + tri + trk: sh.left = sh.left - dx // 2
    for j in range(18):
        st = done if j + 1 < idx else cur if j + 1 == idx else fut
        setfill(tri[j], st[0]); setfill(trk[j], st[1])
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.10.pptx"))
