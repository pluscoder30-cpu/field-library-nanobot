import json, nanovector as S
print(json.dumps({"count":S.ping_count([900,900,500]),"closing":S.closing_rate([900,700,500]),"approach":S.approach_flag([900,500]),"gated":S.count_gated([4000,5618,9000]),"compose":S.compose_total([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
