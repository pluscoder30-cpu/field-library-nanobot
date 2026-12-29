
import json, emceefield as m
c=m.run_chain(0.3, 40)
out={"chain_head": c[:5], "mean": m.chain_mean(c), "std": m.chain_std(c),
     "acc": m.acceptance_fraction(c), "lp": m.log_prob_gaussian(0.5),
     "ens": m.ensemble_run(3, 1, 20)}
print(json.dumps(out, sort_keys=True))
