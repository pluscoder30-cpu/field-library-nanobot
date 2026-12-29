import json
import botorchfield as bo
cands = [(0.0, 0.1), (2.0, 0.5), (1.0, 2.0), (3.0, 0.25)]
out = [{"ei": [round(v, 9) for v in bo.acquisition_values(cands, 1.5, "ei")],
        "pick": bo.select_candidate(cands, 1.5, "ei"),
        "ucb_pick": bo.select_candidate(cands, 1.5, "ucb", beta=9.0)}]
print(json.dumps(out, sort_keys=True))
