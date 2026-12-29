import nanoresourcemanager as S
def test_roster_count(): assert S.roster_count([1,1,1,1,1])==5
def test_issue_recall(): assert S.total_issued([10,20,30])==60 and S.total_returned([10,15,30])==55 and S.roster_owed(60,55)==5
def test_all_home(): assert S.all_home(60,60) is True and S.all_home(60,55) is False
def test_promotion(): assert S.promotion_total([1,2,3])==6 and S.count_promoted([1,2,3,1],1)==2 and S.max_tier([1,2,3])==3
def test_tiers(): assert S.count_tier([1,3,3,1],3)==2 and S.first_tier([1,3,3],3)==1
def test_catalogue(): assert S.catalogue_count([1,1,1])==3
def test_refit_rollback(): assert S.refit_stands(2,2) is True and S.refit_stands(1,2) is False
def test_ordered():
    S.roster_count([1]); assert S.last_call_ordered() is True
