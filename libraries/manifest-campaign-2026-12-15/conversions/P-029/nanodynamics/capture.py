import json, nanodynamics as S
print(json.dumps({"evolved":S.evolve_value(1000,3),"landing":S.landing_value(1000),"fresh":S.is_fresh(30),"stop":S.stop_value(9000),"total":S.tick_total([100,200,300]),"stamp":S.last_call_ordered()},sort_keys=True))
