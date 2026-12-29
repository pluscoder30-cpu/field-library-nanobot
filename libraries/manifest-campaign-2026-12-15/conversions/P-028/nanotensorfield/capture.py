import json, nanotensorfield as S
print(json.dumps({"total":S.tensor_total([5618,9000,5618]),"contract":S.contract_total([1,2,3],2),"gated":S.count_gated([5617,5618]),"seal":S.tensor_seal([5618,9000]),"match":S.seal_matches([5618,9000],S.tensor_seal([5618,9000])),"stamp":S.last_call_ordered()},sort_keys=True))
