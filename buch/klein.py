"""Verkleinert PNGs auf 96 Farben (kleinere EPUB-Datei = weniger Liefergebühr bei Amazon)."""
import sys,glob
from PIL import Image
for f in glob.glob(sys.argv[1]+'/*.png'): Image.open(f).convert('RGB').quantize(96,dither=Image.Dither.NONE).save(f,optimize=True)
