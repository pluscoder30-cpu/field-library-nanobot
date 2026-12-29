
import nanoexperimentplanner as S
REC={"unsettled":"q-gate","settled":["q-old"]}
CANDS=[{"name":"new-work","settles":"q-other","gate_for":[],"changed_road":False,"info":30},
 {"name":"gate-audit","settles":"q-gate","gate_for":["new-work"],"changed_road":False,"info":10},
 {"name":"rebuy","settles":"q-old","gate_for":[],"changed_road":False,"info":90},
 {"name":"weak","settles":"q-misc","gate_for":[],"changed_road":False,"info":5}]
def test_rank_first_settles_unsettled(): assert S.information_rank(CANDS, REC)[0]=="gate-audit"
DUP=[{"name":"dup","settles":"q-a","gate_for":[],"changed_road":False,"info":10},
 {"name":"dup","settles":"q-b","gate_for":[],"changed_road":False,"info":90},
 {"name":"solo","settles":"q-c","gate_for":[],"changed_road":False,"info":50}]
DREC={"unsettled":"q-z","settled":[]}
def test_rank_duplicate_names_positional(): assert S.information_rank(DUP, DREC)==["dup","solo","dup"]
def test_gate_before_dependent():
    o=S.gate_first(CANDS); assert o.index("gate-audit")<o.index("new-work")
def test_plan_never_rebuys_settled():
    p=S.plan(CANDS, REC); assert "rebuy" not in p["order"] and p["rebuys_settled"] is False
def test_known_item_first(): assert S.known_item_first({"changed_road":True})=="reproduce-first" and S.known_item_first({"changed_road":False})=="clear"
def test_resting_candidate(): assert S.resting_candidate(CANDS[3], REC) is True and S.resting_candidate(CANDS[1], REC) is False and "weak" in S.plan(CANDS, REC)["resting"]
def test_determinism_and_order():
    assert S.information_rank(CANDS, REC)==S.information_rank(CANDS, REC)
    S.plan(CANDS, REC); assert S.last_call_ordered() is True
