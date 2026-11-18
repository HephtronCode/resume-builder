# -*- coding: utf-8 -*-
"""Prepare photo crops for CV (portrait 4:5) and website (square)."""
from PIL import Image, ImageOps
import os

SRC = r"C:\Users\Nomba User\Downloads\Image from iOS.jpg"
OUT_SITE = r"C:\Users\Nomba User\Documents\Resume Builder\site\assets"
OUT_BUILD = r"C:\Users\Nomba User\Documents\Resume Builder\build"
os.makedirs(OUT_SITE, exist_ok=True)

img = Image.open(SRC)
img = ImageOps.exif_transpose(img)  # respect iPhone EXIF rotation
w, h = img.size
print("source:", w, "x", h)

# Face is centered horizontally, slightly above vertical center.
def crop_box(ratio_w, ratio_h, v_bias=0.40):
    """Crop largest box of given ratio centered on face (v_bias=face center as fraction of height)."""
    face_cx, face_cy = 0.5 * w, v_bias * h
    if w / h > ratio_w / ratio_h:      # too wide -> limit by height
        ch = h; cw = h * ratio_w / ratio_h
    else:                               # too tall -> limit by width
        cw = w; ch = w * ratio_h / ratio_w
    left = face_cx - cw / 2
    top = face_cy - ch / 2
    # clamp into image
    left = max(0, min(left, w - cw)); top = max(0, min(top, h - ch))
    return img.crop((int(left), int(top), int(left + cw), int(top + ch)))

# Website: square avatar
sq = crop_box(1, 1, v_bias=0.38)
sq = sq.resize((900, 900), Image.LANCZOS)
sq.save(os.path.join(OUT_SITE, "portrait-square.jpg"), quality=88)
sq.save(os.path.join(OUT_BUILD, "portrait-square.jpg"), quality=88)

# CV: 4:5 portrait (passport-like)
pt = crop_box(4, 5, v_bias=0.42)
pt = pt.resize((760, 950), Image.LANCZOS)
pt.save(os.path.join(OUT_BUILD, "portrait-cv.jpg"), quality=90)

print("saved portrait-square.jpg (900x900) and portrait-cv.jpg (760x950)")
