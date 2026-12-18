#!/usr/bin/env python3
"""Arma la ENTREGA FINAL de la cuenta de Instagram de Grupo Co (lanzamiento).
Fuente: propuestas/franco/p (la v8 aprobada, 17-dic) + _publicar/kit (perfil, tapas, historias de destacadas).
Uso: python3 _publicar/armar_entrega_cuenta.py [destino]
Se puede volver a correr: borra y rehace el destino.
"""
import pathlib, shutil, subprocess, sys
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
P = REPO / 'propuestas/franco/p'
K = REPO / '_publicar/kit'
DEST = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / 'Desktop/ENTREGA/Grupo Co/CUENTA GRUPO CO - lanzamiento'
WEB = 'perilli-pana.github.io/grupo-co-web'          # hasta que esté el dominio
HANDLE = 'grupoco.gastronomia'                         # A CONFIRMAR

# orden de PUBLICACIÓN (el último que se sube queda arriba a la izquierda)
FEED = [
  ('chinita',  'Chinita',      '🍣', 'Bar, vinos & sushi all you can eat.',     'Olavarría 3026',                        'chinita____bar',   False),
  ('maryvino', 'Mar & Vino',   '🌊', 'Pastas, frutos del mar & vino.',           'Córdoba 3401, esquina Rodríguez Peña',  'pastaco_maryvino', True),
  ('parrilla', 'Parrilla Co',  '🔥', 'Parrilla al asador, todos los días.',      'Olavarría 3044',                        'parrilla_co',      True),
  ('pasta',    'Pasta Co',     '🍝', 'Fresh pasta bar.',                         'Olavarría 3301',                        'pasta__co',        True),
  ('bodegon',  'Bodegón Co',   '⛲️', 'Comida de bodegón. El patio de la fuente.', 'Olavarría 3084',                       'bodegon__co',      True),
  ('thunder',  'Thunder',      '⚡️', 'Bar. birra, pool & fiestas.',              'Olavarría 3295',                        'thunder___co',     False),
]
VIDEO = {'thunder-2', 'chinita-3', 'bodegon-3', 'pasta-3', 'maryvino-3'}
WA = {'pasta': '5492236199387', 'maryvino': '5492236199387', 'parrilla': '5492235119361',
      'bodegon': '5492235648275', 'thunder': '5492235775694', 'chinita': '5492233036036'}
# historias de la destacada LOCALES, en el orden de la web
LOCALES = [('2-pasta', 'pasta', 'Pasta Co'), ('3-maryvino', 'maryvino', 'Mar & Vino'), ('4-parrilla', 'parrilla', 'Parrilla Co'),
           ('5-bodegon', 'bodegon', 'Bodegón Co'), ('1-thunder', 'thunder', 'Thunder'), ('6-chinita', 'chinita', 'Chinita')]

if DEST.exists(): shutil.rmtree(DEST)
DEST.mkdir(parents=True)

def jpg(src, dst, size=None):
    im = Image.open(src).convert('RGB')
    if size: im = im.resize(size, Image.LANCZOS)
    im.save(dst, quality=95)

def video(src, dst):  # yuv420p + pista de audio muda + faststart: lo que mejor traga Instagram
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                    '-shortest', '-c:v', 'libx264', '-profile:v', 'high', '-vf', 'scale=in_range=auto:out_range=tv,format=yuv420p', '-color_range', 'tv', '-crf', '17', '-r', '30',
                    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(dst)], check=True)

# ── 0 - PERFIL ───────────────────────────────────────────────────────────
d0 = DEST / '0 - PERFIL (hacer primero)'; d0.mkdir()
jpg(K / 'perfil.png', d0 / 'foto de perfil.jpg')
(d0 / 'bio.txt').write_text(f"""PERFIL DE INSTAGRAM — GRUPO CO
(copiar y pegar tal cual)

USUARIO:     @{HANDLE}     ← A CONFIRMAR antes de crear la cuenta
NOMBRE:      Grupo Co · Gastronomía
CATEGORÍA:   Grupo de restaurantes   (si no aparece: "Restaurante")
TIPO:        cuenta profesional → Empresa

BIO (3 renglones):
Grupo de restaurantes
Thunder · Pasta Co · Mar & Vino · Parrilla Co · Bodegón Co · Chinita
Mar del Plata

LINK:        https://{WEB}/
             (cuando esté el dominio, cambiarlo por el nuevo: ej. https://grupoco.com.ar)

BOTONES DE CONTACTO: mail rrhhcrafterlab@gmail.com (es el de CV). Sin teléfono.

FOTO DE PERFIL: "foto de perfil.jpg" (Instagram la recorta en círculo; ya está centrada).
""")

# ── 1 - DESTACADAS ───────────────────────────────────────────────────────
d1 = DEST / '1 - DESTACADAS'; d1.mkdir()
dl = d1 / '1 - LOCALES'; dl.mkdir()
jpg(K / 'destacada-crema.png', dl / '0 - TAPA.jpg')
for i, (k, slug, nombre) in enumerate(LOCALES, 1):
    jpg(K / f'locales-{k}.png', dl / f'{i} - {nombre} (LINK).jpg')
dt = d1 / '2 - TRABAJÁ'; dt.mkdir()
jpg(K / 'destacada-marron.png', dt / '0 - TAPA.jpg'); jpg(K / 'trabaja-1.png', dt / '1 - buscamos personal (LINK).jpg')
dn = d1 / '3 - NOVEDADES'; dn.mkdir()
jpg(K / 'destacada-negro.png', dn / '0 - TAPA.jpg'); jpg(K / 'novedades-1.png', dn / '1 - seis lugares (MENCIONES).jpg')

# ── 2 - FEED ─────────────────────────────────────────────────────────────
d2 = DEST / '2 - FEED (subir en este orden)'; d2.mkdir()
for n, (slug, nombre, emo, bajada, dir_, ig, reserva) in enumerate(FEED, 1):
    dp = d2 / f'{n} - {nombre}'; dp.mkdir()
    for k in (1, 2, 3):
        key = f'{slug}-{k}'
        if key in VIDEO: video(P / f'{key}.mp4', dp / f'{k}.mp4')
        else: jpg(P / f'{key}.jpg', dp / f'{k}.jpg')
    ep = f"{emo} {'Pasta Co Mar & Vino' if slug == 'maryvino' else nombre}\n{bajada}\n\n📍 {dir_}\n@{ig}"
    if reserva: ep += "\n\nReservas por WhatsApp, link en bio."
    (dp / 'epigrafe.txt').write_text(ep + "\n")
    print('ok', dp.name)

# así se ve la grilla (Instagram muestra la portada de cada carrusel, el último subido arriba a la izquierda)
orden_grilla = [f[0] for f in reversed(FEED)]
W, H, g = 360, 450, 6
grid = Image.new('RGB', (W * 3 + g * 2, H * 2 + g), 'white')
for i, s in enumerate(orden_grilla):
    grid.paste(Image.open(P / f'{s}-1.jpg').convert('RGB').resize((W, H), Image.LANCZOS), ((i % 3) * (W + g), (i // 3) * (H + g)))
grid.save(DEST / 'así queda la grilla.jpg', quality=92)

# ── 3 - WEB ──────────────────────────────────────────────────────────────
d3 = DEST / '3 - WEB'; d3.mkdir()
shutil.copy(REPO / '_publicar/COMO PONER EL DOMINIO.txt', d3 / 'COMO PONER EL DOMINIO.txt')
(d3 / 'la web hoy.webloc').write_text(f'<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd"><plist version="1.0"><dict><key>URL</key><string>https://{WEB}/</string></dict></plist>')

# ── _LEEME ───────────────────────────────────────────────────────────────
links = "\n".join(f"     {i} - {nombre:<12} → https://wa.me/{WA[slug]}" for i, (k, slug, nombre) in enumerate(LOCALES, 1))
feed_txt = "\n".join(f"   {n}. {f[1]:<12} carrusel de 3  ·  colaborador: @{f[5]}" for n, f in enumerate(FEED, 1))
(DEST / '_LEEME - ORDEN PARA SUBIR.txt').write_text(f"""GRUPO CO · INSTAGRAM @{HANDLE} · ENTREGA FINAL (lanzamiento)
Armada el 18-dic-2026. Todo está listo para subir: no hay que agregar texto, ni hashtags, ni precios.

PASO 0 — carpeta "0 - PERFIL (hacer primero)"
  1. Crear la cuenta con el usuario de bio.txt (confirmarlo antes) y pasarla a cuenta profesional.
  2. Foto de perfil, nombre, categoría, bio y link: todo sale de bio.txt.

PASO 1 — el feed, carpeta "2 - FEED (subir en este orden)"
  Son 6 carruseles. Subirlos el MISMO DÍA, de a uno, EN ESTE ORDEN (el último queda arriba a la izquierda):
{feed_txt}
  En cada carpeta: 1, 2, 3 = el orden de las piezas del carrusel. Las que son .mp4 son videos cortos sin sonido: van así.
  El texto del posteo está en "epigrafe.txt": copiar y pegar tal cual.
  Formato: 4:5 (1080×1350). Al subir, tocar el ícono de recorte y elegir 4:5 para que no corte nada.
  COLABORACIÓN (recomendado): en cada posteo, Etiquetar personas → Invitar colaborador → la cuenta del local.
  Así el posteo aparece también en el perfil del local y suma los seguidores de los dos.
  Resultado: "así queda la grilla.jpg".

PASO 2 — las historias y las DESTACADAS, carpeta "1 - DESTACADAS"
  Subir las 8 historias (cualquier orden, el mismo día) y armar 3 destacadas, de izquierda a derecha:
    LOCALES    tapa crema   → las 6 historias de los locales, en el orden de los números
    TRABAJÁ    tapa marrón  → buscamos personal
    NOVEDADES  tapa negra   → seis lugares
  Para que queden en ese orden, crearlas al revés: primero NOVEDADES, después TRABAJÁ, al final LOCALES
  (Instagram pone adelante la última que se creó).
  Lo que va entre paréntesis en el nombre se agrega en Instagram, con sticker:
    (LINK) en cada local = sticker de enlace con el texto "RESERVAR" al WhatsApp de ese local:
{links}
    (LINK) en buscamos personal = sticker de enlace "MANDÁ TU CV" a mailto:rrhhcrafterlab@gmail.com
           (si Instagram no acepta el mailto, sin sticker: el mail ya está escrito en la placa)
    (MENCIONES) en seis lugares = mencionar las 6 cuentas (@thunder___co @pasta__co @pastaco_maryvino
           @parrilla_co @bodegon__co @chinita____bar) y achicar las menciones hasta que no tapen nada.
  Pedirle a cada local que REPOSTEE el posteo suyo en historia el día del lanzamiento.

PASO 3 — la web, carpeta "3 - WEB"
  La web ya está publicada (https://{WEB}/). Cuando se compre el dominio: seguir "COMO PONER EL DOMINIO.txt"
  y después cambiar el link de la bio.

REGLAS DE LA CUENTA (para lo que venga después)
  Es la cuenta de lo que es de todos: búsquedas de personal, feriados, aperturas, comunicados. Los locales la repostean.
  Poco y bien: no se suben platos ni promos de un local (eso va en la cuenta de cada uno).
  Nunca se escribe un teléfono: va el link. Mar & Vino NO está frente al mar.

PENDIENTE (no frena la subida)
  · Usuario de la cuenta: @{HANDLE} es propuesta.
  · Dominio de la web.
  · Chinita: la web dice "Todos los días, de noche" — confirmar si abre 19 o 20.
""")
print('listo →', DEST)
