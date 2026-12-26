#!/usr/bin/env python3
"""Makes the console icons and splash screens from extras/art/mac.png, the Mini vMac icon.

usage: make_icons.py [font file]    (needs Pillow and, for the wide ones, Rodin NTLG Bold)
"""
import os
import sys
from pathlib import Path

if len(sys.argv) > 1:
    os.environ["BANNER_FONT"] = sys.argv[1]
sys.dont_write_bytecode = True
from PIL import Image

from lockup import WHITE, lockup, square, trim

ROOT = Path(__file__).resolve().parent.parent
art = trim(Image.open(ROOT / "extras/art/mac.png"))

lockup(128, 48, art, ("Mini vMac", "for Wii"), pixel=True).save(ROOT / "wii/icon.png")
square(art, 128, 0.04, pixel=True).save(ROOT / "wiiu/icon.png")
# these cannot be transparent: the 3DS icon and the Wii U splash screens
square(art, 48, 0.02, WHITE, pixel=True).convert("RGB").save(ROOT / "icon.png")
for name, size in (("splash-tv.png", (1280, 720)), ("splash-drc.png", (854, 480))):
    lockup(*size, art, ("Mini vMac", "for Wii U"), WHITE, pixel=True).convert("RGB").save(ROOT / "wiiu" / name)
