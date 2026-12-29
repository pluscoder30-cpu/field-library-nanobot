import json, nanoanomaly as S
print(json.dumps({"cases":S.case_count([2,1,0]),"held":S.held_count([2,1,0]),"strained":S.strained_count([2,1,0]),"departure":S.departure_total([10,20]),"stamp":S.last_call_ordered()},sort_keys=True))
