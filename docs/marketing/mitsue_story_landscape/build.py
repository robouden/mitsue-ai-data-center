import subprocess, os
L={'en':dict(title='Mitsue Forest Energy Project',sub='From neglected forest to local power',slogan='75 Years to Grow the Forest. 25 Years to Grow the Village.',
 steps=[('Thin the forest','Care for old sugi and hinoki plantations'),('Heat &amp; power','Wood chips fuel a small biomass CHP'),('Local computing','Power for a small AI data centre'),('Replant','Native broadleaf trees, food for wildlife')],
 end=('A living village','Work and value that stay local'),note='Early-stage idea · concept illustration',today='Mitsue Village today',idea='Our idea'),
'ja':dict(title='御杖村 森林エネルギー事業',sub='手入れされていない森を、地域の力に',slogan='森を育てる75年。村を育てる25年。',
 steps=[('間伐する','古いスギ・ヒノキの人工林を手入れ'),('熱と電気','木質チップで小型バイオマスCHP'),('地域の計算基盤','その電力で小さなAIデータセンター'),('植え直す','野生動物の食べ物になる在来広葉樹')],
 end=('元気な村へ','仕事と価値を地域に残す'),note='構想段階・イメージイラスト',today='いまの御杖村',idea='私たちの構想')}
CSS='''*{margin:0;padding:0;box-sizing:border-box}body{width:2560px;height:1440px;overflow:hidden;position:relative;font-family:"Noto Sans CJK JP","Noto Sans",sans-serif;color:#23301f;background:#f6f0df}
img{display:block}.abs{position:absolute}.cover{width:100%;height:100%;object-fit:cover}h1{font-family:"Noto Serif CJK JP","Noto Serif",serif;line-height:1.2}
.n{display:inline-flex;width:58px;height:58px;border-radius:50%;background:#b5532c;color:#fff;align-items:center;justify-content:center;font-size:32px;font-weight:700;flex:none}'''
def steps(t): return t['steps']+[t['end']]
def A(t):
  cards=''.join(f'<div style="background:#fffdf6;border-radius:24px;overflow:hidden;box-shadow:0 8px 24px #0002"><div style="height:440px"><img class="cover" src="img/s{i+1}.jpg"></div><div style="padding:24px"><div style="display:flex;gap:16px;align-items:center"><span class="n">{i+1}</span><b style="font-size:36px;white-space:nowrap">{a}</b></div><p style="font-size:27px;margin-top:14px;line-height:1.45">{b}</p></div></div>' for i,(a,b) in enumerate(t['steps']))
  return f'''<div class="abs" style="left:70px;top:45px"><h1 style="font-size:88px;color:#2c4a2a">{t['title']}</h1><p style="font-size:42px">{t['sub']}</p></div>
<img class="abs" src="img/kun.png" style="right:80px;top:20px;height:310px">
<div class="abs" style="left:70px;right:70px;top:340px;display:grid;grid-template-columns:repeat(4,1fr);gap:30px">{cards}</div>
<div class="abs" style="left:70px;top:1000px;width:1440px;height:410px;border-radius:24px;overflow:hidden"><img class="cover" src="img/s5.jpg" style="object-position:center 75%"></div>
<div class="abs" style="left:1560px;top:1010px;width:930px"><div style="display:flex;gap:16px;align-items:center"><span class="n">5</span><b style="font-size:48px">{t['end'][0]}</b></div><p style="font-size:32px;margin:14px 0 40px">{t['end'][1]}</p><h1 style="font-size:46px;color:#b5532c">{t['slogan']}</h1><p style="font-size:34px;font-weight:700;margin-top:30px">mitsue.it</p></div>
<p class="abs" style="right:70px;bottom:20px;font-size:22px;color:#666">{t['note']}</p>'''
def B(t):
  row=''.join(f'<div style="display:flex;gap:16px"><span class="n">{i+1}</span><div><b style="font-size:34px">{a}</b><p style="font-size:24px;line-height:1.4">{b}</p></div></div>' for i,(a,b) in enumerate(steps(t)))
  pics=''.join(f'<div style="height:100%;overflow:hidden;border-right:6px solid #f6f0df"><img class="cover" src="img/s{i}.jpg"></div>' for i in range(1,5))
  return f'''<div class="abs" style="left:0;top:0;width:2560px;height:520px;display:grid;grid-template-columns:repeat(4,1fr)">{pics}</div>
<div class="abs" style="left:0;top:520px;width:2560px;height:700px"><img class="cover" src="img/s5.jpg" style="object-position:center 60%"></div>
<div class="abs" style="left:60px;top:560px;width:1390px;background:#fffdf6ee;border-radius:24px;padding:30px 44px"><h1 style="font-size:70px;color:#2c4a2a">{t['title']}</h1><p style="font-size:38px;color:#b5532c;font-weight:700">{t['slogan']}</p></div>
<div class="abs" style="left:0;top:1220px;width:2560px;height:220px;display:grid;grid-template-columns:repeat(5,1fr);gap:24px;padding:36px 40px">{row}</div>
<p class="abs" style="right:30px;top:1175px;font-size:24px;color:#fff;background:#0008;padding:4px 16px;border-radius:20px">{t['note']} · mitsue.it</p>'''
def C(t):
  row=''.join(f'<div><div style="height:270px;border-radius:18px;overflow:hidden;border:5px solid #fff"><img class="cover" src="img/s{i+1}.jpg"></div><div style="display:flex;gap:14px;align-items:center;margin-top:16px"><span class="n">{i+1}</span><b style="font-size:34px;color:#fff">{a}</b></div></div>' for i,(a,b) in enumerate(steps(t)))
  return f'''<div class="abs" style="inset:0"><img class="cover" src="img/sugi_rice_field.jpg"></div>
<div class="abs" style="inset:0;background:linear-gradient(#0b1a0ecc 0,#0b1a0e22 38%,#0b1a0e33 52%,#0b1a0eee 74%)"></div>
<div class="abs" style="left:80px;top:60px;color:#fff;text-shadow:0 3px 14px #000a"><h1 style="font-size:104px">{t['title']}</h1><p style="font-size:48px">{t['sub']}</p><h1 style="font-size:50px;color:#ffd27a;margin-top:30px">{t['slogan']}</h1></div>
<img class="abs" src="img/kun.png" style="right:90px;top:260px;height:610px;filter:drop-shadow(0 0 8px #fff) drop-shadow(0 10px 20px #000a)">
<p class="abs" style="left:80px;top:830px;font-size:30px;color:#fff;text-shadow:0 2px 8px #000">📷 {t['today']}</p>
<p class="abs" style="left:80px;top:920px;font-size:40px;color:#ffd27a;font-weight:700">{t['idea']}</p>
<div class="abs" style="left:80px;right:80px;top:1000px;display:grid;grid-template-columns:repeat(5,1fr);gap:28px">{row}</div>
<p class="abs" style="left:80px;bottom:25px;font-size:30px;color:#fff;font-weight:700">mitsue.it</p><p class="abs" style="right:80px;bottom:25px;font-size:24px;color:#ddd">{t['note']}</p>'''
for v,f in (('A',A),('B',B),('C',C)):
  for k,t in L.items():
    n=f'mitsue_story_{v}_{k}'
    open(n+'.html','w').write(f'<!doctype html><html lang="{k}"><meta charset="utf-8"><style>{CSS}</style><body>{f(t)}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--hide-scrollbars','--window-size=2560,1440',f'--screenshot={os.getcwd()}/{n}.png','file://'+os.getcwd()+'/'+n+'.html'],check=True,capture_output=True)
