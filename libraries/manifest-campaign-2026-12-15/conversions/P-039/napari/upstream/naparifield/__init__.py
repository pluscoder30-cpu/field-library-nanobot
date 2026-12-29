"""Napari documented surface — upstream-semantics side (plain form): multidimensional microscopy visualisation — image mean intensity, contrast, max projection and opacity blending over plain image values. Plain values throughout."""
def mean_intensity(image): return sum(image)/len(image)
def contrast(image): return max(image)-min(image)
def max_projection(image, rows, cols):
    return [max(image[r*cols+c] for r in range(rows)) for c in range(cols)]
def mean_projection(image, rows, cols):
    return [sum(image[r*cols+c] for r in range(rows))/rows for c in range(cols)]
def blend(a, b, alpha): return [alpha*x+(1-alpha)*y for x,y in zip(a,b)]
