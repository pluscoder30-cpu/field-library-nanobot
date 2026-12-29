import json, tifffilefield as m
IMG = [[0, 10, 20], [30, 40, 255]]
data = m.imwrite_bytes(IMG); img, tags = m.imread_bytes(data)
out = {"img": img, "tags": {str(k): v for k, v in tags.items()}, "nbytes": len(data)}
print(json.dumps(out, sort_keys=True))
