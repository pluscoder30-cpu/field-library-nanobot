import json, nanoexperimentplanner as S
REC={"unsettled":"q-gate","settled":["q-old"]}
CANDS=[{"name":"new-work","settles":"q-other","gate_for":[],"changed_road":False,"info":30},{"name":"gate-audit","settles":"q-gate","gate_for":["new-work"],"changed_road":False,"info":10},{"name":"rebuy","settles":"q-old","gate_for":[],"changed_road":False,"info":90}]
print(json.dumps({"rank":S.information_rank(CANDS,REC),"plan":S.plan(CANDS,REC),"gate_first":S.gate_first(CANDS),"stamp":S.last_call_ordered()},sort_keys=True))
