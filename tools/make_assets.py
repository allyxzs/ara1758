#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, deterministic): dojo mat grid."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#22d3ee"; TITLE = 'Martial Arts Training Log'
SUB = 'Techniques, rounds and belt progression on one dojo mat.'; N = "1758"
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
A = rgb(ACCENT); BG = rgb("#06141a"); CARD = rgb("#0a2630"); TXT = rgb("#ecfeff"); MUT = rgb("#9fc6d4")
def font(s, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()
VALS = [8, 14, 10, 12, 7, 7, 5, 11]
CARDS = [('Weekly Minutes', '225'), ('Rounds', '21'), ('Load Score', '41/100')]
def frame(t=1.0):
    W, H = 1200, 750; im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
    for i in range(28):
        d.ellipse([-220+i*6, -260+i*4, 300-i*2, 250-i*2], fill=A+(7,))
    d.rounded_rectangle([48, 44, W-48, H-44], 32, fill=CARD+(238,), outline=A+(120,), width=2)
    d.text((88, 78), f"ARA {N}", font=font(26, True), fill=A)
    d.text((88, 116), TITLE, font=font(50, True), fill=TXT)
    d.text((88, 184), SUB, font=font(24), fill=MUT)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = W-330+i*78; d.rounded_rectangle([x, 78, x+62, 118], 20, fill=A+(255,) if i == 0 else (40, 40, 48, 255))
        d.text((x+16, 87), lab, font=font(20, True), fill=rgb("#083344") if i == 0 else TXT)
    shown = max(2, int(round(len(VALS)*t)))
    for i in range(shown):
        cols = 4; cw, ch = 238, 118
        x = 96+(i%cols)*(cw+16); y = 262+(i//cols)*(ch+16)
        d.rounded_rectangle([x,y,x+cw,y+ch], 16, fill=A+(int(60+170*VALS[i]/max(VALS)),), outline=A, width=2)
        d.text((x+cw//2-42,y+ch//2-20), f"{VALS[i]} min", font=font(34, True), fill=TXT)

    for i, (lab, val) in enumerate(CARDS):
        x = 88+i*348; d.rounded_rectangle([x, 612, x+316, 690], 20, fill=BG, outline=A+(110,))
        d.text((x+22, 626), lab, font=font(19), fill=MUT); d.text((x+22, 650), val, font=font(32, True), fill=TXT)
    return im
if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(0.15+0.85*i/11) for i in range(12)] + [frame(1.0)]*4
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
