# -*- coding: utf-8 -*-
"""Basit mimari çizimi. Siyah zemin, beyaz yazı, neon limon yeşili."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "mimari.png"
W, H = 1400, 460
LEMON = (204, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), BLACK)
draw = ImageDraw.Draw(img)
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 22)
small = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)

boxes = [
    (40, 140, 280, 280, "SSH laboratuvarı", "127.0.0.1:22022"),
    (360, 140, 600, 280, "Giriş kaydı", "auth log"),
    (680, 140, 920, 280, "detector.py", "satırları okur"),
    (1000, 140, 1240, 280, "rules.py", "7 kural"),
    (680, 310, 1360, 430, "JSON alarm", "zaman, kaynak, kural, ATT&CK, önem, kanıt"),
]
for x1, y1, x2, y2, title, sub in boxes:
    draw.rectangle((x1, y1, x2, y2), outline=LEMON, width=2, fill=BLACK)
    draw.rectangle((x1, y1, x2, y1 + 8), fill=LEMON)
    draw.text((x1 + 16, y1 + 28), title, fill=WHITE, font=font)
    draw.text((x1 + 16, y1 + 68), sub, fill=LEMON, font=small)

arrows = [(280, 210, 360, 210), (600, 210, 680, 210), (920, 210, 1000, 210), (1120, 280, 1120, 310)]
for x1, y1, x2, y2 in arrows:
    draw.line((x1, y1, x2, y2), fill=LEMON, width=3)

draw.text((40, 40), "Tespit akışı", fill=LEMON, font=font)
draw.text((40, 78), "Laboratuvar yalnızca bu bilgisayarda açık. Araç log dosyasını okur.", fill=WHITE, font=small)
img.save(OUT)
print(OUT)
