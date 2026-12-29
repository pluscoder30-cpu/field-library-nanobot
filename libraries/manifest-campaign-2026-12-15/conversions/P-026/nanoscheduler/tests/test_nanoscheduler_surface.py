import nanoscheduler as S
def test_entry_count(): assert S.entry_count([1,1,1,1])==4
def test_intervals(): assert S.total_interval([60,120,30])==210 and S.min_interval([60,120,30])==30 and S.max_interval([60,120,30])==120 and S.next_interval([60,120,30])==30
def test_due(): assert S.count_due([100,200,300],200)==2 and S.first_due([300,200,100],200)==1 and S.first_due([300,400],200)==-1
def test_states(): assert S.count_armed([1,2,1,3],1)==2 and S.count_held([1,2,3,3],3)==2
def test_never_fired(): assert S.never_fired_count([0,2,0,1],0)==2 and S.total_last_grade([0,2,0,1])==3
def test_has_entry(): assert S.has_entry(4,1) is True and S.has_entry(0,1) is False
def test_ordered():
    S.entry_count([1]); assert S.last_call_ordered() is True
