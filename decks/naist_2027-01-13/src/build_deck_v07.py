#!/usr/bin/env python3
"""NAIST deck v0.7: James's 6 slides + Rob's 10 from v0.6 in ONE style.
James: washi paper, painted mountains, kanji stamps, gold-framed photos.  v0.6: fonts, italic headlines, graphics.
Inputs: ../Mitsue_NAIST_Seminar_v0.6.pptx and ../Mitsue_presentation_JH_style_v1.pptx (from restyle_jh.py)."""
import io, os, re, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SERIF, SANS, MONO, JP = "Cormorant Garamond", "IBM Plex Sans", "IBM Plex Mono", "Noto Serif JP"
INK, SOFT, MUTE, RED, GOLD, FRAME, CARD, GREEN = "2B241D", "3C3228", "54473A", "A63F2A", "A9843C", "3C2814", "F3E6CB", "2F3B26"
CMAP = {"F5F1EA": CARD, "FBF8F1": "F1E4C8", "EFEAE0": "E6D5B0", "1C1C1A": INK, "3A3A36": SOFT, "6C6A62": MUTE,
        "D8D2C5": "C2A566", "9D6F48": RED, "39553F": "4E5D3A", "1F3423": GREEN, "6F8F6A": "8A9A62",
        "E3E8DC": "E2D3A9", "D6E0D0": "D9CC9C"}
rgb = RGBColor.from_string
OLD_W = 18288000

prs = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.6.pptx"))
jh = Presentation(os.path.join(D, "Mitsue_presentation_JH_style_v1.pptx"))
old = list(prs.slides)
title_old, rob = old[0], old[10:20]
BG = [[h for h in s.shapes if h.shape_type == 13][0].image.blob for s in jh.slides]  # 0-4 low hills, 5 full landscape
STAMP = [h for h in jh.slides[1].shapes if h.shape_type == 5][0]


def txt(sh):
    return sh.text_frame.text if sh.has_text_frame else ""


def kill(sh):
    sh._element.getparent().remove(sh._element)


def background(s, i):
    p = s.shapes.add_picture(io.BytesIO(BG[i]), 0, 0, prs.slide_width, prs.slide_height)
    tree = s.shapes._spTree
    tree.remove(p._element)
    tree.insert(2, p._element)


def box(s, x, y, w, h, fill=None, line=None, lw=1.0, kind=MSO_SHAPE.RECTANGLE):
    r = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    st = r._element.find(qn("p:style"))
    if st is not None:
        r._element.remove(st)
    if fill:
        r.fill.solid(); r.fill.fore_color.rgb = rgb(fill)
    else:
        r.fill.background()
    if line:
        r.line.color.rgb = rgb(line); r.line.width = Pt(lw)
    else:
        r.line.fill.background()
    return r


def text(s, x, y, w, h, t, font=SANS, size=20, color=INK, italic=False, bold=False, align=1):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, line in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line
        f = r.font; f.name, f.size, f.italic, f.bold = font, Pt(size), italic, bold
        f.color.rgb = rgb(color)
    return tb


def stamp(s, ch, x=18.15, y=0.5):
    e = copy.deepcopy(STAMP._element)
    s.shapes._spTree.append(e)
    sh = s.shapes[-1]
    sh.left, sh.top, sh.width, sh.height = Inches(x), Inches(y), STAMP.width * 2, STAMP.height * 2
    for sz in e.iter(qn("a:rPr"), qn("a:endParaRPr")):
        if sz.get("sz"):
            sz.set("sz", str(int(sz.get("sz")) * 2))
    ts = list(e.iter(qn("a:t")))
    ts[0].text = ch
    for t in ts[1:]:
        t.text = ""


def frame(s, pic):
    """James's photo frame: gold edge, dark wood mount, placed behind the picture."""
    x, y, w, h = [v / 914400 for v in (pic.left, pic.top, pic.width, pic.height)]
    for pad, fill, ln in ((0.14, FRAME, GOLD),):
        r = box(s, x - pad, y - pad, w + 2 * pad, h + 2 * pad, fill, ln, 3)
        pic._element.addprevious(r._element)
    pic.line.color.rgb = rgb(GOLD); pic.line.width = Pt(1.5)


def link(s, label, msg, color, x=0.9, y=9.83, w=18.2, size=22):
    b = box(s, x, y + 0.02, 2.5, 0.4, color, kind=MSO_SHAPE.ROUNDED_RECTANGLE)
    tf = b.text_frame; tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = 2
    r = p.add_run(); r.text = label
    r.font.name, r.font.size, r.font.bold = MONO, Pt(11), True
    r.font.color.rgb = rgb(CARD)
    text(s, x + 2.7, y + 0.03, w - 2.7, 0.4, msg, SERIF, size, SOFT, italic=True)


def forest(s, n, total):
    """Progress bar: a forest that grows as the talk goes."""
    x0, step, base = 6.6, 0.4, 11.02
    box(s, x0 - 0.25, base, step * (total - 1) + 0.5, 0.015, GOLD)
    for i in range(total):
        h = 0.14 + 0.26 * i / (total - 1)
        col = RED if i + 1 == n else (GREEN if i + 1 < n else "B9A878")
        box(s, x0 + i * step - h * 0.3, base - h, h * 0.6, h * 0.82, col, kind=MSO_SHAPE.ISOSCELES_TRIANGLE)
        box(s, x0 + i * step - 0.018, base - h * 0.2, 0.036, h * 0.2, FRAME)


def footer(s, n, total=17):
    text(s, 0.9, 10.74, 4, 0.35, "御  Mitsue Project", SERIF, 15, INK)
    text(s, 16.3, 10.78, 2.8, 0.3, f"{n:02d} / {total}", MONO, 11, MUTE, align=3)
    forest(s, n, total)


def recolor(s):
    for c in s.shapes._spTree.iter(qn("a:srgbClr")):
        v = c.get("val").upper()
        if v in CMAP:
            c.set("val", CMAP[v])


def retext(shape, new):
    """Replace a shape's text, keeping the first run's formatting."""
    p = shape.text_frame.paragraphs[0]
    p.runs[0].text = new
    for r in p.runs[1:]:
        kill_el = r._r; kill_el.getparent().remove(kill_el)


# ------------------------------------------------------------------ Rob's 10 slides
# kicker (James style, bilingual), kanji stamp, background, old cross-refs -> new ones
ROB = [
    ("Today · 村の今", "村", 4, ["Between 1961 and 1967 Mitsue planted 1.27 million seedlings. Here they stand."], [5]),
    ("The problem · 三つの課題", "難", 2, ["86% over 50 years old: the planting wave is ready all together.",
                                    "Japan has cleared its hills before. What makes someone replant?"], [6, 4]),
    ("Left behind · 残された木", "残", 0, ["Planting was only the first half. Who looks after these trees now?"], [5]),
    ("Our idea · 引く力", "引", 4, ["When wood had a buyer, it left the hills. This time the buyer helps replant."], [4]),
    ("Value and renewal · また植える", "苗", 2, ["Only A-grade logs pay well today.", "The original forest was mixed. We want some back."], [6, 3]),
    ("First numbers · 試算", "算", 0, ["Demand has stripped hills before. Our model must not do the same."], [4]),
    ("Energy · 熱と電気", "火", 4, [], []),
    ("Open questions · まだ分からないこと", "問", 2, ["What do we still not know about how the history actually went?"], []),
    ("Where we stand · 現在地", "始", 0, ["Yoshino began planting about 500 years ago. We are at year zero."], [5]),
]
CARRY = []
for k, s in enumerate(rob[:9]):
    kicker, kj, bg, msgs, refs = ROB[k]
    shapes = list(s.shapes)
    full = shapes[0]
    if full.width >= OLD_W - 10:
        kill(full)
    done_kicker = False
    links = []
    for sh in shapes[1:]:
        if sh._element.getparent() is None:
            continue
        t = txt(sh)
        top = sh.top / 914400
        if top < 1.0 and (t.startswith(("PHASE 0", "NAIST SEMINAR")) or sh.shape_type == 9 or sh.width < Inches(.2)):
            kill(sh)
        elif t.startswith("ROB ") and " / 10" in t:
            retext(sh, kicker); done_kicker = True
            r = sh.text_frame.paragraphs[0].runs[0].font; r.size, r.bold = Pt(22), True; r.color.rgb = rgb("9D6F48")
            sh.top = Inches(0.78)
            sh.left = Inches(0.9) if k else Inches(11.88)
        elif re.fullmatch(r"\d\d / 20", t) or t.startswith("御 "):
            kill(sh)
        elif sh.shape_type == 9 and abs(top - 1.37) < .05 and sh.width < Inches(.7):
            kill(sh)                                   # old eyebrow dash
        elif t in ("STILL RESEARCHING", "PLACEHOLDER PRICES"):
            sh.left, sh.top = Inches(14.3), Inches(0.68)
        elif top >= 9.15 and (t.startswith(("← JAMES", "→ JAMES", "ASK JAMES")) or (sh.left >= Inches(3.4) and sh.top >= Inches(9.15) and sh.has_text_frame and sh.text_frame.paragraphs[0].runs and sh.text_frame.paragraphs[0].runs[0].font.italic)):
            links.append(sh)
    for sh in s.shapes:                                # headlines: bold like James's
        if sh.has_text_frame and Inches(1.4) < sh.top < Inches(1.75):
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size and r.font.size >= Pt(40) and r.font.name == SERIF:
                        r.font.bold = True
    # rewrite speaker links
    pills = sorted([l for l in links if "JAMES" in txt(l)], key=lambda l: l.top)
    lines = sorted([l for l in links if "JAMES" not in txt(l)], key=lambda l: l.top)
    for i, m in enumerate(msgs[:len(lines)]):
        retext(lines[i], m)
        if i < len(refs) and i < len(pills):
            retext(pills[i], f"← JAMES · {refs[i]}")
    if kj == "火":
        for l in links: kill(l)
    for sh in s.shapes:                                # tree trunks stay brown, not red
        if sh.shape_type == 1 and sh.width < Inches(.3) and sh.height > sh.width:
            try:
                if str(sh.fill.fore_color.rgb) == "9D6F48":
                    sh.fill.fore_color.rgb = rgb(FRAME)
            except (TypeError, AttributeError):
                pass
    for pic in [h for h in s.shapes if h.shape_type == 13]:
        if k == 0:  # half-bleed photo -> framed print
            iw, ih = pic.image.size
            pic.left, pic.top, pic.width, pic.height = Inches(1.0), Inches(1.15), Inches(9.0), Inches(8.15)
            keep = (9.0 / 8.15) / (iw / ih)
            if keep < 1:
                pic.crop_left, pic.crop_right, pic.crop_top, pic.crop_bottom = (1-keep)*.4, (1-keep)*.6, 0, 0
            else:
                t_ = 1 - 1/keep
                pic.crop_left = pic.crop_right = 0; pic.crop_top = pic.crop_bottom = t_/2
        if k == 2:
            pic.top -= Inches(0.15); pic.height -= Inches(0.2)
        frame(s, pic)
    recolor(s)
    background(s, bg)
    stamp(s, kj)
    footer(s, 8 + k)

# speaker notes that pointed at removed history slides
NOTE_FIX = {
    "James showed you the history. Here is the same story as three problems.' Ask James: 'Was there a time when the forest paid for its own replanting?' (James: Goryōrin, slide 5.)":
    "James showed you the history. Here is the same story as three problems.' Ask James: 'Was there a time when the forest paid for its own replanting?' (James, slides 4-5; agree his answer beforehand.)",
    "'You said the 1950s plan turned broadleaf into conifer. Was it wrong, or right for its time?'":
    "'Your original forest was mixed. Was planting only sugi and hinoki wrong, or right for its time?'"}
for s in rob:
    for p in s.notes_slide.notes_text_frame.paragraphs if s.has_notes_slide else []:
        for a, b in NOTE_FIX.items():
            if a in p.text:
                new = p.text.replace(a, b); p.runs[0].text = new
                for r in p.runs[1:]: r.text = ""

# ------------------------------------------------------------------ closing slide (17): slogan + James's question returns
close = rob[9]
close_note = close.notes_slide.notes_text_frame.text
for sh in list(close.shapes):
    kill(sh)
background(close, 5)
text(close, 1.0, 0.85, 12, 0.4, "The long view · 百年の森", MONO, 22, RED, bold=True)
text(close, 1.0, 1.55, 17, 1.0, "75 years to grow the forest.", SERIF, 66, INK, bold=True)
text(close, 1.0, 2.55, 17, 1.0, "25 years to grow the village.", SERIF, 66, GREEN, italic=True, bold=True)
text(close, 1.0, 4.2, 13, 0.6, "And James’s question again:", SERIF, 30, MUTE, italic=True)
text(close, 1.0, 4.85, 15, 0.8, "What should these mountains look like when you are 50?", SERIF, 40, RED, italic=True, bold=True)
text(close, 1.0, 5.75, 15, 0.5, "50歳になったとき、御杖の山はどうなっていてほしい？", JP, 22, INK)
text(close, 1.0, 6.65, 15, 0.7, "Tell us where we are wrong.", SERIF, 34, INK)
box(close, 1.0, 9.35, 10.6, 1.1, CARD, GOLD, 1)
text(close, 1.2, 9.48, 10.4, 1.0, "James Hill · Osaka Metropolitan University\nRob Oudendijk · Mitsue Project · rob@mitsue.it · mitsue.it\nOpen documents: codeberg.org/YR-Design/mitsue-ai-data-center", SANS, 15, SOFT)
stamp(close, "未")
footer(close, 17)

# ------------------------------------------------------------------ joint title slide
t = title_old
tnote = ("Working title. TWO PRESENTERS, ONE STORY. James (slides 2-7): the forest from the Ice Age to today. "
         "Rob (8-17): the village now and what we try. James's closing question (slide 7) returns on slide 17.")
for sh in list(t.shapes):
    if sh.shape_type != 13:
        kill(sh)
pic = [h for h in t.shapes if h.shape_type == 13][0]
iw, ih = pic.image.size
pic.left, pic.top, pic.width, pic.height = Inches(11.2), Inches(1.15), Inches(7.5), Inches(8.5)
keep = (7.5 / 8.5) / (iw / ih)
pic.crop_left, pic.crop_right, pic.crop_top, pic.crop_bottom = (1-keep)*.25, (1-keep)*.75, 0, 0
frame(t, pic)
background(t, 5)
text(t, 1.0, 0.9, 10, 0.4, "NAIST Seminar · 2027年1月13日", MONO, 20, RED, bold=True)
text(t, 1.0, 1.75, 9.6, 3.8, "Planted for a\nmarket that no\nlonger exists.", SERIF, 76, INK, bold=True)
t.shapes[-1].text_frame.paragraphs[2].runs[0].font.italic = True
text(t, 1.0, 5.75, 9.5, 0.5, "いまは無い市場のために植えられた森", JP, 24, SOFT)
text(t, 1.0, 6.55, 9.0, 1.0, "One forest, two voices: how it came to be,\nand what could happen next.", SANS, 24, SOFT)
box(t, 1.0, 8.05, 8.9, 1.55, CARD, GOLD, 1)
text(t, 1.25, 8.22, 8.6, 0.5, "James Hill  ·  The forest’s past  森の歴史", SANS, 22, INK)
text(t, 1.25, 8.92, 8.6, 0.5, "Rob Oudendijk  ·  The forest’s next chapter  森のこれから", SANS, 22, INK)
text(t, 11.2, 10.0, 7.5, 0.3, "v0.7 DRAFT · WORK IN PROGRESS", MONO, 11, MUTE, align=3)
stamp(t, "御", 18.4, 0.35)
footer(t, 1)
t.notes_slide.notes_text_frame.text = tnote
close.notes_slide.notes_text_frame.text = close_note + "\n\nRepeat James's question from slide 7, then invite James up for Q&A together."

# ------------------------------------------------------------------ James's slides: copy in at 2x scale
LINKS = {2: "Same forest question, from inside the village.", 3: "We would like to bring some mixed forest back.",
         4: "Who pays to plant again?", 5: "1.27 million seedlings: what do they need now?", 6: "These tree farms are where I live."}
TO = {2: 8, 3: 12, 4: 11, 5: 8, 6: 9}


def scale(el):
    for e in el.iter():
        tag = e.tag
        def mul(*keys):
            for k in keys:
                if e.get(k) is not None:
                    e.set(k, str(int(e.get(k)) * 2))
        if tag in (qn("a:off"), qn("a:ext")) and e.getparent().tag == qn("a:xfrm"):
            mul("x", "y", "cx", "cy")
        elif tag in (qn("a:rPr"), qn("a:endParaRPr"), qn("a:defRPr")):
            mul("sz", "spc")
        elif tag == qn("a:ln"):
            mul("w")
        elif tag in (qn("a:spcPts"), qn("a:buSzPts")):
            mul("val")
        elif tag == qn("a:pPr"):
            mul("marL", "indent")
        elif tag in (qn("a:outerShdw"), qn("a:innerShdw"), qn("a:softEdge"), qn("a:glow")):
            mul("blurRad", "dist", "rad")
        elif tag == qn("a:bodyPr"):
            for k, d in (("lIns", 91440), ("rIns", 91440), ("tIns", 45720), ("bIns", 45720)):
                e.set(k, str(int(e.get(k, d)) * 2))


new_james = []
for j, src in enumerate(jh.slides):
    n = j + 2
    s = prs.slides.add_slide(prs.slide_layouts[6])
    new_james.append(s)
    for sh in src.shapes:
        el = copy.deepcopy(sh._element)
        for r in el.iter(qn("a:r")):                      # size inherited from James's default (14 pt)
            rp = r.find(qn("a:rPr"))
            if rp is not None and not rp.get("sz"):
                sib = [x.get("sz") for x in el.iter(qn("a:rPr")) if x.get("sz")]
                rp.set("sz", sib[0] if el.find(".//" + qn("p:ph")) is not None and sib else "1400")
        scale(el)
        for ph in el.iter(qn("p:ph")):
            ph.getparent().remove(ph)
        for blip in el.iter(qn("a:blip")):
            blob = src.part.related_part(blip.get(qn("r:embed"))).blob
            _, rid = s.part.get_or_add_image_part(io.BytesIO(blob))
            blip.set(qn("r:embed"), rid)
        s.shapes._spTree.append(el)
    for sh in s.shapes:
        if "Thank you" in txt(sh):                         # mid-talk now: hand over instead of ending
            retext(sh, "Hold that question. Over to Rob → ロブへ")
    if n in LINKS:
        link(s, f"→ ROB · {TO[n]}", LINKS[n], "4E5D3A", x=1.22, y=0.42, w=11.0)
    if n == 3:                                              # lift photo + caption clear of the footer
        for sh in s.shapes:
            if sh.left > Inches(11) and sh.width < Inches(15) and sh.height < Inches(10) and txt(sh) != "古":
                sh.top -= Inches(0.35)
    if n == 2:
        logo = [h for h in s.shapes if h.shape_type == 13][-1]
        logo.top -= Inches(0.3)
    if n == 7:                                              # keep James's question on one line
        for sh in s.shapes:
            if "What should Mitsue" in txt(sh):
                sh.width = Inches(16.6)
                for r in sh.text_frame.paragraphs[0].runs:
                    r.font.size = Pt(48)
    footer(s, n)
    if src.has_notes_slide:
        s.notes_slide.notes_text_frame.text = src.notes_slide.notes_text_frame.text

# ------------------------------------------------------------------ order: title, James, Rob
lst = prs.slides._sldIdLst
ids = list(lst)
by = {prs.slides.part.related_part(i.get(qn("r:id"))).partname: i for i in ids}
order = [title_old] + new_james + rob
keep = [by[s.part.partname] for s in order]
for i in ids:
    lst.remove(i)
    if i not in keep:
        prs.part.drop_rel(i.get(qn("r:id")))
for i in keep:
    lst.append(i)
out = os.path.join(D, "Mitsue_NAIST_Seminar_v0.7.pptx")
prs.save(out)
print(out, len(order), "slides")
