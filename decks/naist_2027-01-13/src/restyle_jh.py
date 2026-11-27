from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Pt
from copy import deepcopy
import re
SERIF,SANS,MONO,JP="Cormorant Garamond","IBM Plex Sans","IBM Plex Mono","Noto Serif JP"
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","")
p=Presentation(D+"Mitsue presentation_JH.pptx")
ITAL={"Hello! I’m James":"I’m James","The original forest":"forest","Temples, castles and bald hills":"bald hills",
 "Planting the forest back":"back","A forest of tree farms":"tree farms"}
cjk=re.compile('[぀-ヿ一-鿿]')
for s in p.slides:
    for sh in s.shapes:
        if not sh.has_text_frame: continue
        txt=sh.text_frame.text.strip()
        kicker=sh.top<int(p.slide_height*.14) and '·' in txt or txt.startswith(('Today','Your turn','700s','1500s'))
        stamp=len(txt)==1
        for r in sh._element.iter(qn('a:r'),qn('a:endParaRPr'),qn('a:defRPr')):
            rp=r if r.tag!=qn('a:r') else r.find(qn('a:rPr'))
            if rp is None: continue
            lat=rp.find(qn('a:latin')); old=lat.get('typeface') if lat is not None else None
            head=old=="Kaisei Tokumin" or sh.is_placeholder
            new=JP if stamp and cjk.search(txt) else SANS if re.fullmatch(r"[\d.]+%",txt) else MONO if kicker else SERIF if head or txt=='?' else SANS
            for tag in ('latin','ea','cs','sym'):
                e=rp.find(qn('a:'+tag))
                if e is None:
                    if tag not in('latin','ea'): continue
                    e=rp.makeelement(qn('a:'+tag),{})
                    after=[c for c in rp if c.tag in {qn('a:'+t) for t in ('sym','hlinkClick','hlinkMouseOver','rtl','extLst')+(('ea','cs') if tag=='latin' else ('cs',))}]
                    if after: after[0].addprevious(e)
                    else: rp.append(e)
                e.set('typeface',JP if tag=='ea' else new)
            if new==SERIF and not stamp and rp.get('sz'):
                rp.set('sz',str(int(int(rp.get('sz'))*1.1)))   # Cormorant runs small
        # website-style italic emphasis in headlines
        if txt in ITAL:
            for para in sh.text_frame.paragraphs:
                for run in para.runs:
                    k=ITAL[txt]; t=run.text; i=t.find(k)
                    if i<0: continue
                    tail=deepcopy(run._r); run._r.addnext(tail)
                    run.text=t[:i]; tail.find(qn('a:t')).text=t[i:]; tail.find(qn('a:rPr')).set('i','1')
                    break
p.save(D+"Mitsue_presentation_JH_style_v1.pptx")
