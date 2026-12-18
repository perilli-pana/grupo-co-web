import re,subprocess,pathlib,sys
S=pathlib.Path(sys.argv[1]); ROOT=pathlib.Path.home()/'grupo-co-web'; OUT=S/'out'; H=S/'html'
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONT='<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">'
BASE="""*{margin:0;padding:0;box-sizing:border-box}:root{--paper:#FAF6F1;--ink:#3F0702;--brown:#73341D;--black:#0B0807}
body{width:%dpx;height:%dpx;overflow:hidden;font-family:Poppins,sans-serif;background:var(--paper);color:var(--ink);-webkit-font-smoothing:antialiased;position:relative}
.logo{display:block;fill:currentColor}.label{font-size:26px;font-weight:500;letter-spacing:.32em;text-transform:uppercase}
h1{font-weight:600;text-transform:uppercase;letter-spacing:-.02em;line-height:.96}"""
def page(n,w,h,css,body):
    f=H/f'{n}.html'; f.write_text(f"<!doctype html><html><head><meta charset='utf-8'>{FONT}<style>{BASE%(w,h)}{css}</style></head><body>{body}</body></html>")
    import time
    for _ in range(4):
      r=subprocess.run([CH,"--headless=new","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}","--virtual-time-budget=4000",f"--screenshot={OUT/(n+'.png')}",f.as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
      if r.returncode==0: break
      time.sleep(2)
    print('ok' if r.returncode==0 else 'FALLO',n)
def svg(n):
    s=open(ROOT/'logos'/f'{n}.svg').read(); s=re.sub(r'\s(id|width|height)="[^"]*"','',s,count=3); return s.replace('<svg ','<svg class="logo" ',1)
U=ROOT.as_uri()
ANCHO={'pasta':520,'maryvino':640}
FOTO={'thunder':'thunder_18','bodegon':'bodegon_10','pasta':'pasta_13','parrilla':'parrilla_06','maryvino':'maryvino_02','chinita':'chinita_19'}
DIR={'thunder':'Olavarría 3295','bodegon':'Olavarría 3084','pasta':'Olavarría 3301','parrilla':'Olavarría 3044','maryvino':'Córdoba 3401','chinita':'Olavarría 3026'}
ORDEN=['thunder','pasta','maryvino','parrilla','bodegon','chinita']
for i,n in enumerate(ORDEN,1):
    page(f'locales-{i}-{n}',1080,1920,f"""
body{{background:url({(S/'orig'/(FOTO[n]+'.jpg')).as_uri()}) center/cover no-repeat;display:flex;align-items:center;justify-content:center}}
.veil{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,8,7,.45) 0%,rgba(11,8,7,.55) 50%,rgba(11,8,7,.75) 100%)}}
.logo{{position:relative;width:{ANCHO.get(n,760)}px;height:auto;max-height:320px;color:#FAF6F1;filter:drop-shadow(0 6px 30px rgba(0,0,0,.45))}}
.dir{{position:absolute;left:0;right:0;bottom:250px;text-align:center;color:#FAF6F1;opacity:.9}}
""",'<div class="veil"></div>'+svg(n)+f'<p class="label dir">{DIR[n]} · Mar del Plata</p>')
# Trabajá: el CV va al mail (igual que la web)
page('trabaja-1',1080,1920,"""
body{display:flex;flex-direction:column;justify-content:space-between;padding:120px 96px 110px}
h1{font-size:150px}.sub{margin-top:52px;font-size:34px;font-weight:500;letter-spacing:.26em;text-transform:uppercase;color:var(--brown)}
.cv{margin-top:120px;font-size:30px;letter-spacing:.14em;text-transform:uppercase;line-height:1.7}.cv b{font-weight:600}
.mail{margin-top:28px;font-size:40px;font-weight:600;letter-spacing:.01em;color:var(--brown)}
.gc{width:300px;height:140px;align-self:center;background:url(%s/logos/grupoco.svg) center/contain no-repeat}
"""%U,"""<div><p class="label" style="color:var(--brown)">Grupo Co · Gastronomía</p><h1 style="margin-top:70px">Buscamos<br>personal</h1>
<p class="sub">Cocina · Salón · Barra</p><p class="cv">Para cualquiera de los seis locales.<br>Mandá tu CV con el puesto en el asunto a</p>
<p class="mail">rrhhcrafterlab@gmail.com</p></div><span class="gc"></span>""")
# Novedades: bienvenida
marcas="".join(svg(n) for n in ORDEN)
page('novedades-1',1080,1920,"""
body{padding:150px 96px 150px;display:flex;flex-direction:column;justify-content:space-between}
h1{font-size:118px;text-transform:none;letter-spacing:-.025em;line-height:1}h1 em{font-style:normal;color:var(--brown)}
.col{display:grid;grid-template-columns:1fr 1fr;gap:90px 80px;align-items:center}.col .logo{width:100%%;height:auto;max-height:84px;color:var(--ink)}
.gc{width:240px;height:110px;background:url(%s/logos/grupoco.svg) left center/contain no-repeat}
"""%U,f'<div><span class="gc" style="display:block"></span><h1 style="margin-top:70px">Seis lugares<br>para comer<br><em>&amp;</em> tomar.</h1></div><div class="col">{marcas}</div>')
# Perfil y tapas de destacadas, 1080
page('perfil',1080,1080,"body{display:flex;align-items:center;justify-content:center}img{width:600px}",f'<img src="{U}/logos/grupoco.svg">')
for n,bg,logo in [('crema','#FAF6F1','grupoco-iso.svg'),('marron','#73341D','grupoco-iso-crema.svg'),('negro','#0B0807','grupoco-iso-crema.svg')]:
    page(f'destacada-{n}',1080,1080,f"body{{background:{bg};display:flex;align-items:center;justify-content:center}}img{{width:600px}}",f'<img src="{U}/logos/{logo}">')
