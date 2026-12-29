import json, nanobenchmark as S
print(json.dumps({"count":S.benchmark_count([1,1]),"gap":S.paired_gap([150],[100]),"differing":S.differing_count([1,2],[1,9]),"absent":S.absent_count([0,5,0]),"stamp":S.last_call_ordered()},sort_keys=True))
