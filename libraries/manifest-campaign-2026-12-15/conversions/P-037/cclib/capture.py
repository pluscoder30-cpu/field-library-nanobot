SAMPLE = """
 SCF Done:  E(RB3LYP) =  -76.40895432     A.U. after    9 cycles
 SCF Done:  E(RB3LYP) =  -76.41234567     A.U. after    4 cycles
 Frequencies --   100.5000   200.2500   300.7500
 Frequencies --   400.1250
 Coordinates (Angstrom):
  C   0.000000   0.000000   0.000000
  H   1.090000   0.000000   0.000000
  H  -0.363000   1.028000   0.000000
"""
import json
import cclibfield as cc
d = cc.parse_log(SAMPLE)
out = [{"energies": d.energies, "freqs": d.frequencies,
        "centroid": [round(v, 9) for v in d.centroid()],
        "last": d.last_energy(), "minfreq": d.min_frequency()}]
print(json.dumps(out, sort_keys=True))
