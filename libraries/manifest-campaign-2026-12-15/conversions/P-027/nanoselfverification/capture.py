import json, nanoselfverification as S
print(json.dumps({"good":S.preflight({"tag_matches":True,"store_gap":0,"call_path_exists":True}),"torn":S.preflight({"tag_matches":True,"store_gap":13056,"call_path_exists":True}),"control":S.control_pass([1000,2000],[1000,2000]),"flat_fails":S.receipt_assert({"stages":[1,1,1]}),"stamp":S.last_call_ordered()},sort_keys=True))
