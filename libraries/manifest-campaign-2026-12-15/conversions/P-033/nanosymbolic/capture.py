import json, nanosymbolic as S
print(json.dumps({"total":S.form_total([5,10]),"mean":S.form_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"lift":S.scale_lift(3,3),"degenerate":S.degenerate_read(7),"seal":S.form_seal([5,10]),"pair":S.form_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
