
import nanostatisticalpower as S
GRADES=[9000,7500,8200,7500,9100]
def test_k_fixed_by_level(): assert S.k_set(1)==3 and S.k_set(2)==5 and S.k_set(3)==10
def test_held_line_differs_from_best(): assert S.held_line(GRADES)==7500 and S.best_run(GRADES)==9100
def test_filing_reports_held_line():
    f=S.file_standing(GRADES); assert f["held"]==7500 and f["runs"]==GRADES and f["best"]==9100
def test_best_run_alone_refused():
    assert S.luck_refuse({"reported":9100,"grades":GRADES}) is True
    assert S.luck_refuse({"reported":7500,"grades":GRADES}) is False
def test_trial_budget_shrinks_with_effect(): assert S.trial_budget(10)==1000 and S.trial_budget(25)==400 and S.trial_budget(25)<S.trial_budget(10)
def test_trial_budget_negative_effect(): assert S.trial_budget(-5)==-2000 and S.trial_budget(-3)==-3334
def test_trial_budget_zero_effect_raises():
    try:
        S.trial_budget(0)
    except ZeroDivisionError:
        return
    assert False, "trial_budget(0) did not raise ZeroDivisionError"
def test_determinism_and_order():
    assert S.held_line(GRADES)==S.held_line(GRADES)
    S.k_set(2); assert S.last_call_ordered() is True
