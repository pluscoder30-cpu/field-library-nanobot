import json, nanokinetics as S
print(json.dumps({"rate":S.rate_at(2,3),"total":S.rate_total([1000,2411]),"quorum":S.quorum_count([5617,5618,5619]),"allowed":S.run_allowed(5618),"seal":S.rate_seal([5618,9000]),"stamp":S.last_call_ordered()},sort_keys=True))
