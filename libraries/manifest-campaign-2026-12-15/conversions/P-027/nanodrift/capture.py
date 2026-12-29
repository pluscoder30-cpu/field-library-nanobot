import json, nanodrift as S
print(json.dumps({"delta":S.standing_recheck(8000,8045),"grade":S.drift_grade(45,20),"watch":S.digest_watch(26112,13056),"stamp":S.last_call_ordered()},sort_keys=True))
