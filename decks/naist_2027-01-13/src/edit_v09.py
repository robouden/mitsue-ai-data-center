#!/usr/bin/env python3
"""v0.9: v0.8 + biodiversity emphasis (plantation vs restored forest), after James's chat 2026-12-03."""
import os
from pptx import Presentation
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..")
p = Presentation(os.path.join(D, "Mitsue_NAIST_Seminar_v0.8.pptx"))

def settext(slide, sid, new):
    sh = next(s for s in slide.shapes if s.shape_id == sid)
    paras = sh.text_frame.paragraphs
    runs = [r for r in paras[0].runs]
    runs[0].text = new
    for r in runs[1:]: r._r.getparent().remove(r._r)
    for pa in paras[1:]: pa._p.getparent().remove(pa._p)

S = p.slides
settext(S[0], 13, "v0.9 DRAFT · WORK IN PROGRESS")
settext(S[8], 31, "Cutting sugi for cheap lumber does not pay enough to put anything back. And a sugi plantation holds few species and little food for wildlife. Nobody has a reason to break the cycle.")
sh55 = next(s for s in S[10].shapes if s.shape_id == 55); rr = sh55.text_frame.paragraphs[0].runs
rr[1].text = " Cleared stands go back to native broadleaf (oak, chestnut, konara): a plantation holds few species, a mixed forest feeds wildlife. Species chosen with the NGO more trees."
for r in rr[2:]: r._r.getparent().remove(r._r)
settext(S[11], 65, "one species, little food")
settext(S[11], 66, "acorns, food for wildlife")
settext(S[11], 68, "Native broadleaf (oak, chestnut, konara), chosen with more trees: the food and habitat a sugi plantation lacks. Kiri (paulownia) as a fast fuel crop on part of the land. Still checking.")

def addnote(slide, t):
    tf = slide.notes_slide.notes_text_frame; tf.text = tf.text + "\n\n" + t
addnote(S[8], "BIODIVERSITY (James, 3 Dec): plantation forest is biodiversity-poor; wildlife angle: people often do not know broadleaf trees keep deer/boar in the forest, away from fields; today they are just killed when they come near (village spends about ¥5M/yr on deer/boar control: verify, see reference_wildlife_prevention_budget).")
addnote(S[10], "BIODIVERSITY (James, 3 Dec): emphasise plantation vs restored forest types. Nuance from James: historic village forest = coppiced broadleaf, better for biodiversity than state-sanctioned timber growth (few conifers); peasants also planted timber species as entrepreneurship; historic plantations were more diverse than modern ones. Safe claim: historic management was better for biodiversity than modern plantations. Do not say 'all plantations are bad'. Totman books are the source: ask James for page refs. Keep the claim qualitative, no numbers until James supplies a source.")
addnote(S[11], "BIODIVERSITY (James, 3 Dec): this is the slide for it. Left = modern plantation (one or two species, little food); right = mixed native broadleaf (oak, chestnut, konara: acorns). Say James's point: historic coppiced broadleaf was better for biodiversity, so we are returning to something the village once did, not inventing it. Rob's own point: many people, even locals, do not enter the forest and do not know what food is there for deer; they only see animals near their fields. Ask James for one citable biodiversity comparison (plantation vs broadleaf) before the talk.")
p.save(os.path.join(D, "Mitsue_NAIST_Seminar_v0.9.pptx"))
