import pytest
import nanodiff as S

def test_identical_zero_delta(): assert S.diff([5618,9000],[5618,9000])==0 and S.diff([],[])==0 and S.diff_ground_reading()==6180
def test_declared_differences(): assert S.diff([100,200,300],[100,250,300])==50 and S.diff_count([100,200,300],[100,250,300])==1
def test_unequal_lengths(): assert S.diff([1,2,3],[1,2])==3 and S.diff([1,2],[1,2,3,4])==7 and S.diff_count([1,2],[1,2,3])==0 and S.match_count([1,2],[1,2,3])==2
def test_diff_first_lengths(): assert S.diff_first([1,2,3],[1,9,3])==1 and S.diff_first([1,2],[1,2])==-1 and S.diff_first([1,2],[1,2,3])==2 and S.diff_first([1,2,3],[1,2])==2 and S.diff_first([],[])==-1 and S.diff_first([],[5])==0
def test_negative_deltas(): assert S.diff([-100,50],[-150,-50])==150 and S.diff([0],[-5])==5
def test_classify_order(): assert S.diff_classify(1,1,1,1)=="missing" and S.diff_classify(0,2,1,1)=="extra" and S.diff_classify(0,0,3,1)=="displaced" and S.diff_classify(0,0,0,4)=="decohered" and S.diff_classify(0,0,0,0)=="identical" and S.diff_classify(-1,0,0,0)=="identical"
def test_duplicates_ties(): assert S.diff([7,7,7],[7,7,7])==0 and S.diff_count([7,7],[7,8])==1
def test_gate(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5618,5619,1])==2
def test_total_count(): assert S.diff_total([10,20])==30 and S.diff_count_items([10,20,30])==3
def test_seal_rederive():
    s=S.diff_seal([1,2],[1,3]); assert S.seal_matches_diff([1,2],[1,3],s) is True and S.seal_matches_diff([1,2],[1,2],s) is False
def test_order(): S.diff_count_items([1]); assert S.last_call_ordered() is True
def test_exact_diff_past_float_span(): assert S.diff([9007199254740993],[9007199254740992])==1 and S.diff_count([9007199254740993],[9007199254740992])==1 and S.match_count([9007199254740993],[9007199254740992])==0 and S.diff_first([9007199254740993],[9007199254740992])==0 and S.diff([9007199254740993],[9007199254740993])==0 and S.diff_total([9007199254740993,1])==9007199254740994
def test_diff_tail_past_float_span(): assert S.diff([1],[1,9007199254740993])==9007199254740993 and S.diff([1,1152921504606846976],[1])==1152921504606846976
def test_seal_past_float_span(): assert S.diff_seal([9007199254740993],[9007199254740992])=="a529e747eeb040b66c65b08e4f54579b83ccfc3290dd9240a100dd5514054af0" and S.seal_matches_diff([9007199254740993],[9007199254740992],"a529e747eeb040b66c65b08e4f54579b83ccfc3290dd9240a100dd5514054af0") is True and S.seal_matches_diff([9007199254740993],[9007199254740993],"a529e747eeb040b66c65b08e4f54579b83ccfc3290dd9240a100dd5514054af0") is False
