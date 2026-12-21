"""v0.15 -> v0.16: Rob's slides (10-19) less text, more graphics. Run from decks/naist_2027-01-13."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.dml.color import RGBColor

p = Presentation('Mitsue_NAIST_Seminar_v0.15.pptx')
GREEN, CLAY, INK = RGBColor(0x39,0x55,0x3F), RGBColor(0x9D,0x6F,0x48), RGBColor(0x1C,0x1C,0x1A)

def drop(sh): sh._element.getparent().remove(sh._element)
def minsz(sh):
    s=[r.font.size.pt for pa in sh.text_frame.paragraphs for r in pa.runs if r.font.size]
    return min(s) if s else 99

def settext(sh,txt):
    paras=sh.text_frame.paragraphs; r0=paras[0].runs[0]; r0.text=txt
    for r in paras[0].runs[1:]: r.text=''
    for pa in paras[1:]: pa._p.getparent().remove(pa._p)
SHORT={
 'stays in the forest':'stays in the forest; ~860 m³ a year comes out',
 'That cut-and-left':'Fuel, if we can reach it at a sane price.',
 "Why 'pull'":'A buyer who wants fuel every day pulls wood out every year.',
 'Then replant':'Then replant native broadleaf, chosen with more trees.',
 'Only A-grade sells today. With':'Only A-grade sells today. A CHP buyer gives C and D a customer.',
 'Native broadleaf':'Oak, chestnut, konara: food for wildlife.',
 'Base: 50 ha/yr':'Four unknowns decide it: wood per hectare, A-grade share, owner share, price.',
 'Prototype in a 20 ft':'Prototype in a 20 ft container: a learning step',
 'First commercial':'First commercial size',
 'needs ≈ 24,000':'Not until the harvest is proven. FIP-only at 1 MW.',
 'per kWh when the CHP':'per kWh sold to the grid',
 'per kWh when the same':'per kWh as AI compute',
 'more revenue from':'more, before GPU costs',
 'acts on forestry':'acts read','thinning parcels':'parcels read','rounds of questions':'rounds with Komatsu',
 'of the spreadsheet':'model version','forest, village hall':'site visits','open in a public':'public repo',
}
# 1) drop long small-print paragraphs (>=12 words, <=19 pt) on Rob's slides 10-16, 19; keep links/sources/table
for i in (10,11,12,13,14,15,16,18,19):
    for sh in list(p.slides[i-1].shapes):
        if not sh.has_text_frame: continue
        t = sh.text_frame.text
        top = sh.top/914400
        hit=[v for k,v in SHORT.items() if t.startswith(k)]
        if hit: settext(sh,hit[0])
        elif len(t.split())>=12 and minsz(sh)<=19 and top<9.3: drop(sh)

# 2) slide 18: drop stat captions, keep numbers + table
s=p.slides[17]
for sh in list(s.shapes):
    pass

# 3) slide 16: replace three text blocks with a chart
s=p.slides[15]
for sh in list(s.shapes):
    if sh.has_text_frame and sh.text_frame.text in ('Better revenue per kWh','A steady customer, all day','Less tariff risk'): drop(sh)
    elif sh.has_text_frame and sh.text_frame.text.startswith('Not a free multiple'):
        sh.text_frame.paragraphs[0].runs[0].text = 'Gross, not net: after paying for the GPUs, it only pays when the machines are busy about 45–70% of the time.'
        for r in sh.text_frame.paragraphs[0].runs[1:]: r.text=''
        for r in sh.text_frame.paragraphs[0].runs: r.font.size=Pt(20)
cd = CategoryChartData(); cd.categories=['Power sold to the grid','Same power as AI compute']
cd.add_series('Low', (30,190)); cd.add_series('High', (40,650))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.9), Inches(6.0), Inches(18.2), Inches(3.3), cd)
ch = gf.chart; ch.has_legend=True; ch.legend.position=XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout=False
ch.legend.font.size=Pt(14); ch.has_title=False
ch.category_axis.reverse_order=True; ch.category_axis.tick_labels.font.size=Pt(18)
ch.value_axis.visible=False; ch.value_axis.has_major_gridlines=False
for ser,col in zip(ch.plots[0].series,(GREEN,CLAY)):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb=col
pl=ch.plots[0]; pl.gap_width=60; pl.has_data_labels=True
pl.data_labels.font.size=Pt(16); pl.data_labels.number_format='"¥"0'; pl.data_labels.number_format_is_linked=False
pl.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
p.save('Mitsue_NAIST_Seminar_v0.16.pptx')
