#!/usr/bin/env python3
"""v0.14: v0.13 + new slide 16 'AI data center' (why compute gives a better financial structure than selling power). 19 slides."""
import os, re, copy
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.13.pptx"))
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
RN = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
S = list(p.slides); s15, s16 = S[14], S[15]
byname = lambda s, n: next(x for x in s.shapes if x.name == n)

new = p.slides.add_slide(s15.slide_layout)
for sh in list(new.shapes): sh._element.getparent().remove(sh._element)
tree = new.shapes._spTree
def clone(src):
    el = copy.deepcopy(src._element); tree.append(el); return el
def geom(el, x, y, w, h):
    xf = el.find(".//" + A + "xfrm")
    xf.find(A + "off").set("x", str(int(x))); xf.find(A + "off").set("y", str(int(y)))
    xf.find(A + "ext").set("cx", str(int(w))); xf.find(A + "ext").set("cy", str(int(h)))
def settext(el, txt, sz=None, anchor=None):
    ts = el.findall(".//" + A + "t"); ts[0].text = txt
    for t in ts[1:]:
        r = t.getparent(); r.getparent().remove(r)
    if sz:
        for rp in el.iter(A + "rPr"): rp.set("sz", str(sz))
    if anchor: el.find(".//" + A + "bodyPr").set("anchor", anchor)

# background picture (re-link image relationship)
bg = clone(byname(s15, "Picture 31")); rid = bg.find(".//" + A + "blip").get(RN + "embed")
nrid = new.part.relate_to(s15.part.related_part(rid), RT.IMAGE)
bg.find(".//" + A + "blip").set(RN + "embed", nrid); tree.remove(bg); tree.insert(2, bg)

# header: label, title, tag, sources, kanji stamp
lab = clone(byname(s15, "TextBox 9")); settext(lab, "AI data center · 計算資源")
ttl = clone(byname(s15, "TextBox 10"))
settext(ttl, "A data center gives the plant a customer that pays far more per kWh.", sz=4400)
geom(ttl, 822960, 1417320, 16001640, 1600000)
tag = clone(byname(s15, "Rounded Rectangle 11"))
src = clone(byname(s15, "TextBox 12"))
settext(src, "Sources: project revenue model (GPU retail and 50%-discount enterprise prices, Jul 2026); METI FIT/FIP rules FY2026. Placeholder prices, not quotes.")
for sh in s15.shapes:
    if sh.shape_type == 5 and sh.name.startswith("Google Shape"):
        st = clone(sh); st.findall(".//" + A + "t")[0].text = "電"

# three stat blocks (clone from slide 16: rule, big number, caption)
rule, num, cap = byname(s16, "Connector 12"), byname(s16, "TextBox 13"), byname(s16, "TextBox 14")
BW = 5000000; GAP = 820000; X0 = 822960; Y0 = 3350000
stats = [("¥30–40", "per kWh when the CHP’s power is sold to the grid (FIT / FIP)"),
         ("¥190–650", "per kWh when the same power runs AI compute (GPU rental prices)"),
         ("6–20×", "more revenue from the same kWh, before the cost of the GPUs")]
for i, (n, c) in enumerate(stats):
    x = X0 + i * (BW + GAP)
    r = clone(rule); geom(r, x, Y0, BW, 360)
    a = clone(num); settext(a, n, sz=6000); geom(a, x, Y0 + 40000, BW, 1000000)
    b = clone(cap); settext(b, c, sz=1500); geom(b, x, Y0 + 1180000, BW, 800000)

# three explanation columns (heading = row-title style, body = slide-15 body style)
head, body = byname(s16, "TextBox 34"), byname(s15, "TextBox 16")
cols = [("Better revenue per kWh", "Power from biomass sells for about ¥30–40 per kWh. Compute sells the same kWh for about ¥190–650. A data center next to the plant turns its electricity into our highest-value product."),
        ("A steady customer, all day", "A data center runs 24 hours, every day, a good match for a CHP that runs best at constant load. Honest size: the first pilot is about 18 kW, roughly 2% of a 1.15 MWe plant. A start, not the whole answer."),
        ("Less tariff risk", "The ¥40 FIT can change in the coming years, and plants of 1 MW or more get only FIP (market price plus a premium), not a fixed price. Compute income follows a different market, so we do not depend on one policy price.")]
Y1 = 5700000
for i, (h, b) in enumerate(cols):
    x = X0 + i * (BW + GAP)
    t = clone(head); settext(t, h, sz=2600, anchor="t"); geom(t, x, Y1, BW, 520000)
    q = clone(body); settext(q, b, sz=1500); geom(q, x, Y1 + 600000, BW, 1900000)

# honest caveat bar
cv = clone(byname(s15, "TextBox 30"))
settext(cv, "Not a free multiple: the 6–20× is gross. After buying the GPUs, a server beats simply selling the power only when it is busy about 45–70% of the time. Filling it with paying work is the real risk.", sz=1500)
geom(cv, 822960, 8600000, 16641720, 700000)

# footer + progress bar from slide 15
for sh in s15.shapes:
    if sh.name in ("TextBox 89", "TextBox 90") or sh.name.startswith(("Rectangle 9", "Rectangle 1", "Isosceles")):
        if sh.top / 914400 > 10.5 or sh.name in ("TextBox 89", "TextBox 90"):
            clone(sh)

new.notes_slide.notes_text_frame.text = (
    "(~2 min) THE AI DATA CENTER. Why it is in the plan at all: it changes the financial structure. "
    "1) Same electricity, different price. Biomass power sold to the grid earns about ¥30-40 per kWh (FIP for a plant of 1 MW or more; the old ¥40 FIT only for small plants). "
    "Renting that kWh out as GPU compute earns about ¥190-650 (A100 retail about ¥360-650/kWh; 8xH200 server at the 50% enterprise discount about ¥190/kWh). That is the 6-20x. "
    "2) A data center is a 24/7 baseload customer, which suits a CHP. 3) Tariff risk: FIT/FIP prices are set by policy and can change; ¥40 is not guaranteed for the future, and our 1 MWe-class plant would be FIP only (market price + premium). Compute income does not depend on that one price. "
    "BE HONEST: (a) 6-20x is gross revenue per kWh. After GPU capex (an 8xH200 server is about ¥53M) a server beats just exporting the power only above roughly 45-70% utilisation. (b) The pilot DC is only about 18 kW, about 2% of a 1.15 MWe plant, so it will not carry the whole plant by itself. (c) GPU rental prices fall as hardware ages; no customer contracts exist yet. "
    "Ask NAIST: any interest in using small local compute for research or teaching? "
    "Sources in the repo: docs/energy-forest/economics/mitsue_fit_grid_check.md (siting decision 2026-07-17, 6-20x and break-even note); docs/strategy/mitsue_revenue_model_jp.md section 1a; docs/energy-forest/workforce/mitsue_forest_workforce_energy_plan.md (FIP/FIT cap and 分割禁止). Confirm the FY2026 biomass FIT/FIP figures before the talk.")

# move new slide to position 16
lst = p.slides._sldIdLst; ids = list(lst); el = ids[-1]; lst.remove(el); lst.insert(15, el)

# unique shape ids on the new slide
for n, e in enumerate(new.shapes._spTree.iter(P + "cNvPr"), 2000): e.set("id", str(n))

# renumber counters + slide-1 notes
slides = list(p.slides); N = len(slides)
for idx, s in enumerate(slides, 1):
    for t in s._element.iter(A + "t"):
        m = re.fullmatch(r"(\d\d) / 18", t.text or "")
        if m: t.text = f"{idx:02d} / {N}"
S0 = slides[0].notes_slide.notes_text_frame
S0.text = S0.text.replace("Rob (8-18;", "Rob (8-19;").replace("returns on slide 18", "returns on slide 19")
last = slides[-1].notes_slide.notes_text_frame
last.text = last.text  # unchanged

# progress bar 18 -> 19 trees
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
    old_o = idx if idx <= 15 else idx - 1
    tri, trk = pairs(s)
    if idx == 16:  # new slide: clone bar state from slide 15, which has 18 trees
        pass
    if len(tri) != 18: print("skip", idx, len(tri)); continue
    ref = slides[14] if idx == 16 else s
    rt, rk = pairs(ref) if idx == 16 else (tri, trk)
    k = 14 if idx == 16 else old_o - 1
    done = (copy.deepcopy(fillof(rt[0])), copy.deepcopy(fillof(rk[0])))
    cur = (copy.deepcopy(fillof(rt[k])), copy.deepcopy(fillof(rk[k])))
    fut = (copy.deepcopy(fillof(rt[17])), copy.deepcopy(fillof(rk[17])))
    base = [x for x in barshapes(s) if x.width / 914400 > 5][0]
    dx = tri[17].left - tri[16].left
    t19 = copy.deepcopy(tri[17]._element); k19 = copy.deepcopy(trk[17]._element)
    trk[17]._element.addnext(t19); t19.addnext(k19)
    for j, e in enumerate((t19, k19)):
        e.find(".//" + P + "cNvPr").set("id", str(3000 + idx * 2 + j))
        o = e.find(".//" + A + "off"); o.set("x", str(int(o.get("x")) + dx))
    tri, trk = pairs(s); assert len(tri) == 19, (idx, len(tri))
    base.width = base.width + dx
    for sh in [base] + tri + trk: sh.left = sh.left - dx // 2
    for j in range(19):
        st = done if j + 1 < idx else cur if j + 1 == idx else fut
        setfill(tri[j], st[0]); setfill(trk[j], st[1])
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.14.pptx"))
print("saved", N, "slides")
