import json
import meshiofield as mi
m = mi.Mesh([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 1.0, 0.0]],
            [[0, 1, 2], [0, 2, 3]], {"temp": [1.0, 2.0, 3.0, 4.0]})
out = {"areas": m.cell_areas(), "total": m.total_area(),
       "centroid": m.centroid(), "mean_temp": m.data_mean("temp"),
       "text_sha": __import__("hashlib").sha256(m.to_text().encode()).hexdigest()[:16]}
print(json.dumps(out, sort_keys=True))
