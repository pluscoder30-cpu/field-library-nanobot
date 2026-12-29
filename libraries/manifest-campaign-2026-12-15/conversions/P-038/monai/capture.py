import json
import monaifield as mo
im = mo.Image([[0.0, 1.0, 2.0], [3.0, 4.0, 5.0]])
out = {"mean": round(mo.mean(im), 9), "std": round(mo.std(im), 9),
       "scaled_mean": round(mo.mean(mo.scale_intensity(im, 0.5)), 9),
       "rot0": mo.rotate90(im).rows()[0],
       "dice": round(mo.dice(mo.threshold(im, 3.0), mo.threshold(im, 2.0)), 9)}
print(json.dumps(out, sort_keys=True))
