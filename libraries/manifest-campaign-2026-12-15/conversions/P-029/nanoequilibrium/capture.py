import json, nanoequilibrium as S
print(json.dumps({"total":S.standing_total([5618,9000]),"ground1":S.ground_read(1),"ground2":S.ground_read(2),"hold":S.hold_stands([6000,7000],5618),"gap":S.approach_gap(4000,9500),"verdict":S.standing_verdict(5618),"seal":S.standing_seal([5618,9000]),"stamp":S.last_call_ordered()},sort_keys=True))
