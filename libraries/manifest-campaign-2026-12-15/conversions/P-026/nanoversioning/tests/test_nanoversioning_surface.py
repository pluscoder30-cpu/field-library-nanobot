import nanoversioning as S
def test_replay(): assert S.replay_count(["add","add","retire"])==3
def test_standing(): assert S.standing_count(["a","b"])==2
def test_retired(): assert S.retired_count(["active","retired","retired"])==2
def test_active(): assert S.active_count(["active","retired","active"])==2
def test_silent_edit_refused(): assert S.silent_edit_allowed() is False
def test_sequence_hash_matches():
    h=S.sequence_hash([1,2,3]); assert S.hash_matches([1,2,3],h) is True and S.hash_matches([1,2,4],h) is False
def test_ancestry(): assert S.ancestry_length(["v1","v2","v3"])==3
def test_grade_recall(): assert S.grade_of(["RUN","SEALED"],"1" if False else 1)=="SEALED"
def test_total_versions(): assert S.total_versions([1,2,3])==6
def test_max_version(): assert S.max_version([1,5,3])==5 and S.max_version([])==0
def test_ordered():
    S.replay_count([1]); assert S.last_call_ordered() is True
