"""Cellpose core documented surface — upstream-semantics side (plain form).

Microscopy segmentation surface at its documented shape, minus the
trained model body: an image array and a threshold produce a label
mask by connected components (4-connectivity); each region carries
its area, centroid and equivalent diameter. The trained model body
the library ships stands outside this surface as a guest contract,
named in the record; it is not fetched and not part of the semantics
stated here. Plain values throughout.
"""
import math

def segment(image, threshold):
    rows = len(image); cols = len(image[0]) if rows else 0
    labels = [[0] * cols for _ in range(rows)]
    regions = []
    cur = 0
    for r in range(rows):
        for c in range(cols):
            if image[r][c] > threshold and labels[r][c] == 0:
                cur += 1
                stack = [(r, c)]; labels[r][c] = cur; cells = []
                while stack:
                    y, x = stack.pop(); cells.append((y, x))
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < rows and 0 <= nx < cols and labels[ny][nx] == 0 \
                                and image[ny][nx] > threshold:
                            labels[ny][nx] = cur; stack.append((ny, nx))
                area = len(cells)
                cr = math.fsum(y for y, _ in cells) / area
                ccx = math.fsum(x for _, x in cells) / area
                regions.append({"label": cur, "area": area, "centroid": (cr, ccx),
                                "diameter": math.sqrt(4.0 * area / math.pi)})
    return labels, regions

def region_areas(regions): return [r["area"] for r in regions]
