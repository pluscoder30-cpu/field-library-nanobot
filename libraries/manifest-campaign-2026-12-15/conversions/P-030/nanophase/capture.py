import json, nanophase as S
print(json.dumps({"phase":S.phase_state(100,200),"record":S.transition_record(100,300,200),"watch":S.transition_watch([100,300,100,300],200),"first":S.first_crossing([100,150,300],200),"ground":S.ground_reading(0),"seal":S.phase_seal([100,300]),"match":S.seal_matches([100,300],S.phase_seal([100,300])),"stamp":S.last_call_ordered()},sort_keys=True))
