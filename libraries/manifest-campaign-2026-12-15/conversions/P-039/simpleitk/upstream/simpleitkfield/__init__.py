"""SimpleITK documented surface — upstream-semantics side (plain form): medical imaging analysis — image mean, threshold segmentation, Dice overlap, mask centroid and a translation over plain image values. Plain values throughout."""
def mean_intensity(image): return sum(image)/len(image)
def threshold(image, lower, upper=None):
    return [1.0 if (v>=lower and (upper is None or v<=upper)) else 0.0 for v in image]
def dice(a, b):
    inter=sum(1 for x,y in zip(a,b) if x and y); sa=sum(1 for x in a if x); sb=sum(1 for y in b if y)
    return 2.0*inter/(sa+sb) if (sa+sb) else 1.0
def mask_centroid(mask, rows, cols):
    pts=[(i//cols,i%cols) for i,v in enumerate(mask) if v]
    return [sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts)]
def translate(image, rows, cols, dr, dc):
    out=[0.0]*(rows*cols)
    for r in range(rows):
        for c in range(cols):
            nr,nc=r+dr,c+dc
            if 0<=nr<rows and 0<=nc<cols: out[nr*cols+nc]=image[r*cols+c]
    return out
