# -*- coding: utf-8 -*-
"""Basit mimari çizimi. Siyah zemin, beyaz yazı, neon limon yeşili."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "mimari.png"
W, H = 1400, 500
LEMON = (204, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), BLACK)
draw = ImageDraw.Draw(img)
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 22)
small = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)

boxes = [
    (40, 160, 280, 310, "SSH laboratuvarı", "SSH lab", "127.0.0.1:22022"),
    (360, 160, 600, 310, "Giriş kaydı", "Login log", "auth log"),
    (680, 160, 920, 310, "detector.py", "satırları okur", "reads the lines"),
    (1000, 160, 1240, 310, "rules.py", "7 kural", "7 rules"),
    (680, 340, 1360, 470, "JSON alarm", "zaman, kaynak, kural, ATT&CK, önem, kanıt", "time, source, rule, ATT&CK, severity, evidence"),
]
for x1, y1, x2, y2, title, sub, extra in boxes:
    draw.rectangle((x1, y1, x2, y2), outline=LEMON, width=2, fill=BLACK)
    draw.rectangle((x1, y1, x2, y1 + 8), fill=LEMON)
    draw.text((x1 + 16, y1 + 24), title, fill=WHITE, font=font)
    draw.text((x1 + 16, y1 + 58), sub, fill=LEMON, font=small)
    draw.text((x1 + 16, y1 + 86), extra, fill=WHITE, font=small)

arrows = [(280, 235, 360, 235), (600, 235, 680, 235), (920, 235, 1000, 235), (1120, 310, 1120, 340)]
for x1, y1, x2, y2 in arrows:
    draw.line((x1, y1, x2, y2), fill=LEMON, width=3)

draw.text((40, 36), "Tespit akışı  /  Detection flow", fill=LEMON, font=font)
draw.text((40, 78), "Laboratuvar yalnızca bu bilgisayarda açık. Araç log dosyasını okur.", fill=WHITE, font=small)
draw.text((40, 104), "The lab is open only on this computer. The tool reads the log file.", fill=WHITE, font=small)
img.save(OUT)
print(OUT)
