# Makes one copy of card/index.html per card design (1-10) and language, so a
# shared link (wetalkafter.com/card/4/fr/?c=...) shows that card's photo in the
# WhatsApp or Messages preview, without the card's words. Run from the site root:
#   python3 card/make-pages.py
import os
src = open("card/index.html").read()
T = {"en": ("A card for you", "Someone thought of you today."),
     "fr": ("Une carte pour toi", "Quelqu’un a pensé à toi aujourd’hui."),
     "es": ("Una tarjeta para ti", "Alguien pensó en ti hoy."),
     "pt": ("Um cartão para você", "Alguém pensou em você hoje.")}
for n in range(1, 11):
    for l, (title, desc) in T.items():
        s = src.replace('<meta property="og:title" content="Someone thought of you today">', f'<meta property="og:title" content="{title}">')
        s = s.replace('<meta property="og:description" content="A card sent with After.">', f'<meta property="og:description" content="{desc}">')
        s = s.replace('<meta property="og:image" content="https://wetalkafter.com/card/og.jpg">',
                      f'<meta property="og:image" content="https://wetalkafter.com/card/og/{n}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">')
        s = s.replace("<title>Someone thought of you today</title>", f"<title>{title}</title>")
        s = s.replace('<html lang="en">', f'<html lang="{l}">')
        s = s.replace("<!doctype html>", "<!doctype html>\n<!-- Generated from /card/index.html by card/make-pages.py: one page per card design and language, so link previews show that card's photo. Edit card/index.html, then run it again. -->", 1)
        d = f"card/{n}/" if l == "en" else f"card/{n}/{l}/"
        os.makedirs(d, exist_ok=True)
        open(d + "index.html", "w").write(s)
