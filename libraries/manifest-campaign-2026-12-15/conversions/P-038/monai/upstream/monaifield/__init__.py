"""MONAI core documented surface — upstream-semantics side (plain form).

Medical-imaging transforms at the documented surface: a 2-D image as
plain rows, intensity scaling, flips, quarter-turn rotation,
thresholding, summary statistics and a Dice score between masks.
No model body stands in this surface: trained weights are outside
contracts, named in the record.
"""
import math

class Image:
    def __init__(self, rows):
        self._rows = [[float(v) for v in r] for r in rows]
    @property
    def shape(self): return (len(self._rows), len(self._rows[0]))
    def rows(self): return [list(r) for r in self._rows]
    def flat(self): return [v for r in self._rows for v in r]

def scale_intensity(img, factor):
    return Image([[v * factor for v in r] for r in img.rows()])

def flip_horizontal(img):
    return Image([list(reversed(r)) for r in img.rows()])

def rotate90(img):
    rows = img.rows()
    return Image([[rows[len(rows) - 1 - j][i] for j in range(len(rows))] for i in range(len(rows[0]))])

def threshold(img, level):
    return Image([[1.0 if v >= level else 0.0 for v in r] for r in img.rows()])

def mean(img):
    f = img.flat(); return sum(f) / len(f)

def std(img):
    f = img.flat(); m = sum(f) / len(f)
    return math.sqrt(sum((v - m) ** 2 for v in f) / len(f))

def dice(a, b):
    fa, fb = a.flat(), b.flat()
    inter = sum(1 for x, y in zip(fa, fb) if x > 0.5 and y > 0.5)
    sa = sum(1 for x in fa if x > 0.5); sb = sum(1 for y in fb if y > 0.5)
    if sa + sb == 0: return 1.0
    return 2.0 * inter / (sa + sb)
