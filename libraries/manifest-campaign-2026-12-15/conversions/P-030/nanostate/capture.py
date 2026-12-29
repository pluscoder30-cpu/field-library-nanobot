import json, nanostate as S
print(json.dumps({"total":S.state_total([5618,9000]),"open":S.state_open([1000,2000]),"gated":S.count_gated([5617,5618]),"fresh":S.state_fresh(30),"seal":S.state_close([5618,9000])},sort_keys=True))
