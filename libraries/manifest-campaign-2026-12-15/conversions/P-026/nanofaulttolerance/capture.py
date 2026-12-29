import json, nanofaulttolerance as S
print(json.dumps({"torn":S.torn_detected(5,4),"seated":S.seat_payloads([9000,3000]),"good":S.seat_payloads([9000,8000]),"close":S.close_census(10,6,4),"total":S.total_coherence([1000,2000])},sort_keys=True))
