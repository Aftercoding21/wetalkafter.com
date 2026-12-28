# Makes download/fr/, download/es/ and download/pt/ from download/index.html,
# so an invitation shared from the app in those languages shows a preview and
# page in the same language. Phones still go straight to their store.
# Run from the site root after changing download/index.html:
#   python3 download/make-languages.py
import os
src = open("download/index.html").read()
T = {
 "fr": {
  "Get the After app": "Télécharger l’app After",
  "After is a free app where people who are grieving talk to others who have lived a similar loss. No AI, only people.": "After est une app gratuite où les personnes en deuil échangent avec d’autres qui ont vécu une perte semblable. Pas d’IA, seulement des personnes.",
  "A free app where people who are grieving talk to others who understand. No AI, only people.": "Une app gratuite où les personnes en deuil échangent avec d’autres qui comprennent. Pas d’IA, seulement des personnes.",
  "Talk with real people who have lived a similar loss. Free, no AI, only people.": "Échangez avec de vraies personnes qui ont vécu une perte semblable. Gratuit, sans IA, seulement des personnes.",
  "Download on the": "Télécharger dans l’",
  "Get it on": "Disponible sur",
  "QR code to get After on your phone": "Code QR pour obtenir After sur votre téléphone",
  "On a computer? Scan this with your phone's camera.": "Sur un ordinateur ? Scannez ce code avec l’appareil photo de votre téléphone.",
 },
 "es": {
  "Get the After app": "Descarga la app After",
  "After is a free app where people who are grieving talk to others who have lived a similar loss. No AI, only people.": "After es una app gratuita donde las personas en duelo hablan con otras que han vivido una pérdida parecida. Sin IA, solo personas.",
  "A free app where people who are grieving talk to others who understand. No AI, only people.": "Una app gratuita donde las personas en duelo hablan con otras que entienden. Sin IA, solo personas.",
  "Talk with real people who have lived a similar loss. Free, no AI, only people.": "Habla con personas reales que han vivido una pérdida parecida. Gratis, sin IA, solo personas.",
  "Download on the": "Descárgala en el",
  "Get it on": "Disponible en",
  "QR code to get After on your phone": "Código QR para descargar After en tu móvil",
  "On a computer? Scan this with your phone's camera.": "¿En un ordenador? Escanea este código con la cámara de tu móvil.",
 },
 "pt": {
  "Get the After app": "Baixe o app After",
  "After is a free app where people who are grieving talk to others who have lived a similar loss. No AI, only people.": "After é um app gratuito onde pessoas em luto conversam com outras que viveram uma perda parecida. Sem IA, só pessoas.",
  "A free app where people who are grieving talk to others who understand. No AI, only people.": "Um app gratuito onde pessoas em luto conversam com outras que entendem. Sem IA, só pessoas.",
  "Talk with real people who have lived a similar loss. Free, no AI, only people.": "Converse com pessoas reais que viveram uma perda parecida. Grátis, sem IA, só pessoas.",
  "Download on the": "Baixar na",
  "Get it on": "Disponível no",
  "QR code to get After on your phone": "Código QR para baixar o After no seu celular",
  "On a computer? Scan this with your phone's camera.": "No computador? Escaneie este código com a câmera do seu celular.",
 },
}
for l, words in T.items():
    s = src.replace('<html lang="en">', f'<html lang="{l}">')
    s = s.replace('content="https://wetalkafter.com/download/"', f'content="https://wetalkafter.com/download/{l}/"')
    for en, tr in words.items():
        assert en in s, en
        s = s.replace(en, tr)
    s = s.replace("<!doctype html>", "<!doctype html>\n<!-- Generated from /download/index.html by download/make-languages.py. Edit that file, then run it again. -->", 1)
    os.makedirs(f"download/{l}", exist_ok=True)
    open(f"download/{l}/index.html", "w").write(s)
