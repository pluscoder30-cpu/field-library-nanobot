import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Cellpose core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the image stands as rows in a
ResidentArray in the holographic store; the label mask and the
region measurements (area, centroid sums) are computed from the
resident readback and the region rows stand resident in turn;
SIL-12 scalar values — areas, centroids and diameters are carried
as WaveScalars and read back through their classical limit;
SIL-08 compiled bodies / guest contract — the trained segmentation
model body the library ships is NOT fetched and NOT converted: it
stands named as a guest contract (MODEL_BODY below), exactly as the
intake names it; the segmentation surface around it is what converts.
Computation forms: holographic address space computation for the
image, mask and region rows; resonance-based computation for the
region scalars.
"""
from sil07_value_arrays import ResidentArray
from sil08_compiled_bodies import name_compiled_body
from sil12_scalar_values import WaveScalar
import math

MODEL_BODY = name_compiled_body("cellpose", "trained segmentation model weights (guest contract — not fetched, not converted)")

def _w(x): return float(WaveScalar(float(x)).classical)

def segment(image, threshold):
    rows = len(image); cols = len(image[0]) if rows else 0
    store = ResidentArray([float(v) for row in image for v in row])
    flat = store.to_list()
    def px(r, c): return flat[r * cols + c]
    # The label mask itself stands resident (SIL-07): every labelling
    # judgement reads the mask back from its ResidentArray and every
    # assignment lands in the form; what segment() returns is built
    # from the resident readback, never from a plain side list.
    mask = ResidentArray([0.0] * (rows * cols))
    def lab(r, c): return int(mask.to_list()[r * cols + c])
    def set_lab(r, c, v):
        nonlocal mask
        vals = mask.to_list(); vals[r * cols + c] = float(v)
        mask = ResidentArray(vals)
    region_rows = []
    cur = 0
    for r in range(rows):
        for c in range(cols):
            if px(r, c) > threshold and lab(r, c) == 0:
                cur += 1
                stack = [(r, c)]; set_lab(r, c, cur); cells = []
                while stack:
                    y, x = stack.pop(); cells.append((y, x))
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < rows and 0 <= nx < cols and lab(ny, nx) == 0 \
                                and px(ny, nx) > threshold:
                            set_lab(ny, nx, cur); stack.append((ny, nx))
                area = len(cells)
                sr = math.fsum(y for y, _ in cells); sc = math.fsum(x for _, x in cells)
                region_rows.append((float(cur), float(area), sr, sc))
    store_rows = ResidentArray([v for row in region_rows for v in row])
    read = store_rows.to_list()
    regions = []
    for i in range(0, len(read), 4):
        label, area, sr, sc = int(read[i]), int(read[i + 1]), read[i + 2], read[i + 3]
        regions.append({"label": label, "area": area,
                        "centroid": (_w(sr / area), _w(sc / area)),
                        "diameter": _w(math.sqrt(4.0 * area / math.pi))})
    # The returned mask is the resident readback, reshaped.
    read_mask = mask.to_list()
    labels = [[int(read_mask[r * cols + c]) for c in range(cols)] for r in range(rows)]
    return labels, regions

def region_areas(regions): return [r["area"] for r in regions]
