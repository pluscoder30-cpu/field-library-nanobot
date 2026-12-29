import json, nanohypothesis as S
print(json.dumps({"count":S.hypothesis_count([1,1]),"predicted":S.predicted_total([100,200]),"gated":S.count_gated([5618,100]),"bar":S.bar_total([5618,6000]),"stamp":S.last_call_ordered()},sort_keys=True))
