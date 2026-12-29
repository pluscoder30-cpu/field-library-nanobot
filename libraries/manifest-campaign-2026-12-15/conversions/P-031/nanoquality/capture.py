import json, nanoquality as S
print(json.dumps({"frame":S.quality_frame([9000,6000],[5618,5618]),"grade":S.quality_grade([9000,6000],[5618,5618]),"overall":S.quality_overall([9000,6000],[5618,5618]),"mean":S.quality_mean([10,20,25]),"seal":S.quality_seal([9000,6000]),"stamp":S.last_call_ordered()},sort_keys=True))
