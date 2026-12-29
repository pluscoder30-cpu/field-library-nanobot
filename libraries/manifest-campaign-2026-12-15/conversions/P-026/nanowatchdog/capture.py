import json, nanowatchdog as S
print(json.dumps({"fresh":S.is_fresh(10,30),"dispatch_stale":S.dispatch_allowed(45,30),"missed":S.missed_count(5,4),"heartbeat":S.heartbeat_alive(False),"over":S.watch_over_gate([9000,3000,7000])},sort_keys=True))
