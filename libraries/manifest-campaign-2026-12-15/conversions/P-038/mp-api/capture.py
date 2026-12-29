import json
import mpapifield as mf
q = mf.build_query(formula="Fe2O3", band_gap_min=1.0, max_energy_above_hull=0.05)
q2 = mf.build_query(formula="Fe2O3", band_gap_min=2.0, max_energy_above_hull=0.05)
out = {"fp_len": len(mf.query_fingerprint(q)),
       "fp_stable": mf.query_fingerprint(q) == mf.query_fingerprint(mf.build_query(formula="Fe2O3", band_gap_min=1.0, max_energy_above_hull=0.05)),
       "fp_sensitive": mf.query_fingerprint(q) != mf.query_fingerprint(q2),
       "filtered": mf.filter_records(mf.SAMPLE_RECORDS, q),
       "all": mf.filter_records(mf.SAMPLE_RECORDS, mf.build_query()),
       "summary": mf.summarize(mf.SAMPLE_RECORDS)}
print(json.dumps(out, sort_keys=True))
