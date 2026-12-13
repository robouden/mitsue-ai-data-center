#!/usr/bin/env python3
"""v0.15: v0.14 + new slide 17 'Community and learning' (local AI for the village office; students identify and map trees). 20 slides."""
import os, re, copy
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.14.pptx"))
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
RN = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
S = list(p.slides); dc = S[15]
OLDN, NEWN, NEWPOS = 19, 20, 17   # old slide count, new slide count, new slide position (1-based)

new = p.slides.add_slide(dc.slide_layout)
for sh in list(new.shapes): sh._element.getparent().remove(sh._element)
tree = new.shapes._spTree
for sh in dc.shapes:   # duplicate the whole DC slide, then edit
    el = copy.deepcopy(sh._element); tree.append(el)
bg = next(e for e in tree if e.tag == P + "pic")
rid = bg.find(".//" + A + "blip").get(RN + "embed")
bg.find(".//" + A + "blip").set(RN + "embed", new.part.relate_to(dc.part.related_part(rid), RT.IMAGE))
els = {}
for e in list(tree):
    nm = e.find(".//" + P + "cNvPr")
    if nm is None: continue
    els.setdefault(nm.get("name"), []).append(e)
def settext(el, txt, sz=None, anchor=None):
    ts = el.findall(".//" + A + "t"); ts[0].text = txt
    for t in ts[1:]:
        r = t.getparent(); r.getparent().remove(r)
    if sz:
        for rp in el.iter(A + "rPr"): rp.set("sz", str(sz))
    if anchor: el.find(".//" + A + "bodyPr").set("anchor", anchor)
def geom(el, x, y, w, h):
    xf = el.find(".//" + A + "xfrm")
    xf.find(A + "off").set("x", str(int(x))); xf.find(A + "off").set("y", str(int(y)))
    xf.find(A + "ext").set("cx", str(int(w))); xf.find(A + "ext").set("cy", str(int(h)))
for nm in ("Connector 12", "TextBox 13", "TextBox 14"):
    for e in els[nm]: tree.remove(e)
settext(els["TextBox 9"][0], "Community and learning · 地域と学び")
settext(els["TextBox 10"][0], "The same computer also serves the village and its children.", sz=4400)
settext(els["TextBox 12"][0], "Sources: project docs: village office local-AI one-pager (v1.1); school tree-survey proposal (v1.4); live app trees.mitsue.it. Plans, not results.")
stamp = next(e for e in tree if e.tag == P + "sp" and e.find(".//" + A + "t") is not None and e.find(".//" + A + "t").text == "電")
stamp.find(".//" + A + "t").text = "学"

from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
cols = [("AI for the village office", "Open AI, run inside Mitsue. Resident data never leaves. No fee per question.", "old_school.jpg"),
        ("Students map the trees", "Tablet app and field guide. Photo, GPS and the child’s name on every tree.", "app_screenshot_top.png"),
        ("Learning from their forest", "Students see how forest, wood, energy and their lives connect.", "sugi_rice_field.jpg")]
BW = 5000000; GAP = 820000; X0 = 822960; PY = 3250000; PH = 2750000
for i, (h, b, img) in enumerate(cols):
    x = X0 + i * (BW + GAP)
    pic = new.shapes.add_picture(os.path.join(H, "img", img), Emu(x), Emu(PY))
    # crop to BW x PH (cover)
    iw, ih = pic.image.size; tr, cr = BW / PH, iw / ih
    if cr > tr: d = (1 - tr / cr) / 2; pic.crop_left = d; pic.crop_right = d
    else: d = (1 - cr / tr) / 2; pic.crop_top = 0 if img.startswith("app") else d; pic.crop_bottom = d * 2 if img.startswith("app") else d
    pic.left, pic.top, pic.width, pic.height = Emu(x), Emu(PY), Emu(BW), Emu(PH)
    pic.line.color.rgb = RGBColor(0xD8, 0xD2, 0xC5); pic.line.width = Pt(2)
    t = els["TextBox 34"][i]; settext(t, h, sz=2600, anchor="t"); geom(t, x, PY + PH + 150000, BW, 600000)
    q = els["TextBox 16"][i]; settext(q, b, sz=1800); geom(q, x, PY + PH + 800000, BW, 1100000)
# flow strip: Forest -> Wood -> Energy -> AI -> Learning
chips = ["Forest", "Wood", "Energy", "AI", "Learning"]
CW = 2300000; CG = 700000; CY = 8650000; CH = 560000
total = len(chips) * CW + (len(chips) - 1) * CG; cx0 = (18288000 - total) // 2
for k, c in enumerate(chips):
    x = cx0 + k * (CW + CG)
    sh = new.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Emu(x), Emu(CY), Emu(CW), Emu(CH))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor(0x1F, 0x34, 0x23) if k < 4 else RGBColor(0x9D, 0x6F, 0x48)
    sh.line.fill.background()
    tf = sh.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    r = tf.paragraphs[0].add_run(); r.text = c; r.font.size = Pt(20); r.font.name = "IBM Plex Sans"; r.font.color.rgb = RGBColor(0xF5, 0xF1, 0xEA)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    if k < len(chips) - 1:
        ar = new.shapes.add_textbox(Emu(x + CW), Emu(CY), Emu(CG), Emu(CH))
        ar.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        rr = ar.text_frame.paragraphs[0].add_run(); rr.text = "→"; rr.font.size = Pt(26); rr.font.color.rgb = RGBColor(0x9D, 0x6F, 0x48)
        ar.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
tree.remove(els["TextBox 30"][0])
for sh in list(new.shapes):
    pass
new.notes_slide.notes_text_frame.text = (
    "(~2 min) COMMUNITY AND EDUCATION. The data center is not only a financial tool. "
    "1) Village office: open-weight AI running locally. Personal data (resident records, tax, welfare) legally cannot go to overseas cloud AI, which is why many small municipalities are stuck. Local = data stays in Mitsue, no per-query fee (power is local). Uses: public notices, grant applications, assembly minutes, translation, FAQ. 1-2 GPUs, about 2-6 kW. Needs an access policy and a human to check every answer. "
    "2) Students: the Mother Tree app (trees.mitsue.it) is live; the school proposal (Mitsue Elementary and Junior High) is written but no class has started. Students identify native trees with a field guide, one tap saves GPS, photos and their name; records feed the village tree map and seed-collection plan. A local AI to suggest species / check photos is an IDEA, not built. "
    "3) Purpose: students see how forest, wood, energy and their own lives connect. "
    "Ask NAIST: could students or researchers help build or test a tree-identification helper, or measure what the children's maps add? "
    "Sources: docs/governance/mitsue_village_office_local_ai_onepager.md; docs/field-survey/mitsue_school_tree_survey_proposal.md. Confirm the school status before the talk.")

lst = p.slides._sldIdLst; ids = list(lst); el = ids[-1]; lst.remove(el); lst.insert(NEWPOS - 1, el)
for n, e in enumerate(new.shapes._spTree.iter(P + "cNvPr"), 4000): e.set("id", str(n))

slides = list(p.slides); N = len(slides); assert N == NEWN
for idx, s in enumerate(slides, 1):
    for t in s._element.iter(A + "t"):
        m = re.fullmatch(r"(\d\d) / %d" % OLDN, t.text or "")
        if m: t.text = f"{idx:02d} / {N}"
S0 = slides[0].notes_slide.notes_text_frame
S0.text = S0.text.replace("Rob (8-19;", "Rob (8-20;").replace("returns on slide 19", "returns on slide 20")

def barshapes(s):
    return [x for x in s.shapes if x.top / 914400 > 10.5 and x.name != "TextBox 89" and not (x.has_text_frame and x.text_frame.text.strip())]
def pairs(s):
    sh = barshapes(s); base = [x for x in sh if x.width / 914400 > 5][0]; rest = [x for x in sh if x is not base]
    return rest[0::2], rest[1::2]
def fillof(sh): return sh._element.spPr.find(A + "solidFill")
def setfill(sh, f):
    sp = sh._element.spPr; old = sp.find(A + "solidFill"); i = list(sp).index(old); sp.remove(old); sp.insert(i, copy.deepcopy(f))
for idx, s in enumerate(slides, 1):
    if idx in (1, N): continue
    old_o = idx if idx < NEWPOS else idx - 1
    tri, trk = pairs(s)
    if len(tri) != OLDN: print("skip", idx, len(tri)); continue
    if idx == NEWPOS: ref, k = slides[NEWPOS - 2], NEWPOS - 2
    else: ref, k = s, old_o - 1
    rt, rk = pairs(ref)
    done = (copy.deepcopy(fillof(rt[0])), copy.deepcopy(fillof(rk[0])))
    cur = (copy.deepcopy(fillof(rt[k])), copy.deepcopy(fillof(rk[k])))
    fut = (copy.deepcopy(fillof(rt[OLDN - 1])), copy.deepcopy(fillof(rk[OLDN - 1])))
    base = [x for x in barshapes(s) if x.width / 914400 > 5][0]
    dx = tri[OLDN - 1].left - tri[OLDN - 2].left
    tn = copy.deepcopy(tri[OLDN - 1]._element); kn = copy.deepcopy(trk[OLDN - 1]._element)
    trk[OLDN - 1]._element.addnext(tn); tn.addnext(kn)
    for j, e in enumerate((tn, kn)):
        e.find(".//" + P + "cNvPr").set("id", str(6000 + idx * 2 + j))
        o = e.find(".//" + A + "off"); o.set("x", str(int(o.get("x")) + dx))
    tri, trk = pairs(s); assert len(tri) == NEWN, (idx, len(tri))
    base.width = base.width + dx
    for sh in [base] + tri + trk: sh.left = sh.left - dx // 2
    for j in range(NEWN):
        st = done if j + 1 < idx else cur if j + 1 == idx else fut
        setfill(tri[j], st[0]); setfill(trk[j], st[1])
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.15.pptx")); print("saved", N)
