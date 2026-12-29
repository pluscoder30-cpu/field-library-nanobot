"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math, random
def normal_normal_posterior(data, obs_sd, prior_mu, prior_sd):
    post_var = 1.0/(1.0/prior_sd**2 + len(data)/obs_sd**2)
    post_mu = post_var*(prior_mu/prior_sd**2 + sum(data)/obs_sd**2)
    return post_mu, math.sqrt(post_var)
def log_likelihood_normal(data, mu, sd):
    return sum(-0.5*((x - mu)/sd)**2 - math.log(sd) - 0.5*math.log(2*math.pi) for x in data)
def posterior_draws(post_mu, post_sd, n, seed):
    rng = random.Random(seed)
    return [rng.gauss(post_mu, post_sd) for _ in range(n)]
def draws_summary(draws):
    n = len(draws); mu = sum(draws)/n
    return {"mean": mu, "sd": math.sqrt(sum((d - mu)**2 for d in draws)/n), "n": n}
