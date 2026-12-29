
import json, pymcfield as m
DATA = [2.1, 1.9, 2.3, 2.0, 1.8]
mu, sd = m.normal_normal_posterior(DATA, 0.5, 0.0, 10.0)
out = {"post_mu": mu, "post_sd": sd, "ll": m.log_likelihood_normal(DATA, mu, sd),
       "summary": m.draws_summary([1.0, 2.0, 3.0, 4.0])}
print(json.dumps(out, sort_keys=True))
