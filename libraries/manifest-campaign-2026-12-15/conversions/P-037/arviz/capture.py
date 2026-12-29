import json
import arvizfield as az
CHAINS = [[0.1, 0.4, -0.2, 0.9, 0.3, -0.5, 0.7, 0.2, 0.0, 0.6],
          [0.2, -0.1, 0.5, 0.8, -0.3, 0.1, 0.4, 0.9, -0.4, 0.3]]
s = az.summary(CHAINS)
out = [{k: round(v, 9) for k, v in sorted(s.items())}]
print(json.dumps(out, sort_keys=True))
