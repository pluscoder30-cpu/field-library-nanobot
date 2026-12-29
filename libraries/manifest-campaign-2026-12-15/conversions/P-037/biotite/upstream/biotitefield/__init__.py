"""Biotite core documented surface — upstream-semantics side (plain form).

Biological sequence handling (alphabet check, complement, GC content,
transcription) and structure handling (coordinates, centroid,
pairwise distance, radius of gyration, distance-cutoff bonds) in
plain values.
"""
import math
_COMP = {"A": "T", "T": "A", "C": "G", "G": "C", "U": "A", "N": "N"}

class Sequence:
    def __init__(self, text):
        self.text = str(text).upper()
        bad = [c for c in self.text if c not in _COMP]
        if bad: raise ValueError(f"symbols outside the nucleotide alphabet: {bad}")
    def __len__(self): return len(self.text)
    def complement(self): return Sequence("".join(_COMP[c] for c in reversed(self.text)))
    def gc_content(self):
        if not self.text: return 0.0
        return sum(1 for c in self.text if c in "GC") / len(self.text)
    def transcribe(self): return Sequence(self.text.replace("T", "U"))

class AtomArray:
    def __init__(self, coords, elements):
        self.coords = [(float(x), float(y), float(z)) for x, y, z in coords]
        self.elements = [str(e) for e in elements]
    def __len__(self): return len(self.coords)
    def centroid(self):
        n = len(self.coords)
        return tuple(math.fsum(c[i] for c in self.coords) / n for i in range(3))
    def distance(self, i, j):
        a, b = self.coords[i], self.coords[j]
        return math.sqrt(math.fsum((a[k] - b[k]) ** 2 for k in range(3)))
    def radius_of_gyration(self):
        c = self.centroid()
        return math.sqrt(math.fsum(math.fsum((a[k] - c[k]) ** 2 for k in range(3))
                                   for a in self.coords) / len(self.coords))
    def bonds(self, cutoff=1.9):
        out = []
        for i in range(len(self.coords)):
            for j in range(i + 1, len(self.coords)):
                if self.distance(i, j) <= cutoff: out.append((i, j))
        return out
