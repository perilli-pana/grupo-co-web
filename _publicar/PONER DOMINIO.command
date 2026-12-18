#!/bin/bash
# Grupo Co — conectar la web a su dominio propio. Doble clic y responder dos preguntas.
# Hace todo: CNAME, links para compartir, Instagram de Grupo Co, sitemap, sube a GitHub y avisa a GitHub Pages.
# Antes: cargar los registros DNS (ver "COMO PONER EL DOMINIO.txt" en esta misma carpeta).
set -e
cd "$(dirname "$0")/.."

echo
echo "  GRUPO CO — poner el dominio"
echo "  ───────────────────────────"
read -p "  Dominio comprado (ej: grupoco.com.ar): " D
D="${D#https://}"; D="${D#http://}"; D="${D#www.}"; D="${D%%/*}"; D="$(echo "$D" | tr 'A-Z' 'a-z' | tr -d ' ')"
[ -z "$D" ] && { echo "  Sin dominio no hago nada."; exit 1; }
read -p "  Instagram de Grupo Co, sin @ (Enter si todavía no está): " H
H="${H#@}"; H="$(echo "$H" | tr -d ' ')"

URL="https://$D/"
echo "$D" > CNAME

python3 - "$URL" "$H" <<'EOF'
import re,sys
url,h=sys.argv[1],sys.argv[2]
p='index.html'; s=open(p).read()
s=re.sub(r'(og:url" content=")[^"]*', r'\g<1>'+url, s)
s=re.sub(r'(og:image" content=")[^"]*', r'\g<1>'+url+'og.jpg', s)
s=re.sub(r'(rel="canonical" href=")[^"]*', r'\g<1>'+url, s)
if h: s=re.sub(r'const IG_GRUPO = "[^"]*"', f'const IG_GRUPO = "{h}"', s)
open(p,'w').write(s)
open('sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{url}</loc></url></urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nDisallow: /propuestas/\nSitemap: {url}sitemap.xml\n')
EOF

git add -A
git commit -qm "Dominio propio: $D" || true
git push -q
echo "  ✓ Subido a GitHub."

if command -v gh >/dev/null; then
  gh api -X PUT repos/perilli-pana/grupo-co-web/pages -f cname="$D" >/dev/null 2>&1 && echo "  ✓ GitHub Pages ya sabe que el dominio es $D."
  sleep 2
  gh api -X PUT repos/perilli-pana/grupo-co-web/pages -F https_enforced=true >/dev/null 2>&1 \
    && echo "  ✓ Candado (https) activado." \
    || echo "  … El candado (https) todavía no está: GitHub tarda hasta 1 hora en sacar el certificado. Volvé a correr esto más tarde y listo."
fi

echo
echo "  Revisando el DNS de $D …"
A="$(dig +short "$D" A | sort | tr '\n' ' ')"
W="$(dig +short "www.$D" CNAME)"
echo "    $D  →  ${A:-(nada todavía)}"
echo "    www.$D  →  ${W:-(nada todavía)}"
case "$A" in *185.199.108.153*) echo "  ✓ El dominio ya apunta a la web.";; *) echo "  … Todavía no apunta. Si recién cargaste los DNS, esperá un rato (hasta 24 h en .com.ar).";; esac
echo
echo "  La web va a quedar en: $URL"
echo
read -p "  Enter para cerrar."
