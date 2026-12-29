import pytest
import nanofingerprint as S

def test_count_total(): assert S.fp_count([7,7])==2 and S.fp_total([7,7])==14 and S.fp_total([])==0
def test_self_match(): assert S.match([5618,9000,100],[5618,9000,100])==1000 and S.match_passes([5618,9000],[5618,9000]) is True
def test_match_partial(): assert S.match([1,2,3,4],[1,2,9,4])==750 and S.match_passes([1,2,3,4],[1,2,9,4]) is False
def test_match_unequal_lengths(): assert S.match([1,2,3],[1,2])==666 and S.match([1,2],[1,2,3,4])==500 and S.match([],[])==10000 and S.match([],[1])==0
def test_match_bar_strict(): assert S.match_passes([1]*20,[1]*19+[2]) is False and S.match([1]*20,[1]*19+[2])==950
def test_counts(): assert S.match_count([1,2,3],[1,9,3])==2 and S.diff_count([1,2,3],[1,9,3])==1 and S.diff_count([1,2],[1,2,3])==0
def test_gate_two_sided(): assert S.readback_gate([1,2,3],[1,2,3]) is True and S.readback_gate([1,2,3],[1,2]) is False and S.readback_gate([1,2],[1,2,3]) is False and S.readback_gate([1,2,3],[1,2,4]) is False and S.readback_gate([],[]) is False
def test_kappa_table(): assert S.kappa_of(1)==10000 and S.kappa_of(5)==7922 and S.kappa_of(6)==7922 and S.kappa_of(7)==7215 and S.kappa_of(8)==6180 and S.kappa_of(99)==6180 and S.kappa_of(0)==6180
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5617,5618,5619])==2
def test_seal():
    s=S.fingerprint([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618],s) is False and S.fingerprint_seal([5])==S.fingerprint([5])
def test_order(): S.fp_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.fp_total([9007199254740993,1])==9007199254740994 and S.fp_total([1152921504606846976,1])==1152921504606846977
def test_distinct_neighbours_past_float_span(): assert S.match([9007199254740993],[9007199254740992])==0 and S.match_count([9007199254740993],[9007199254740992])==0 and S.diff_count([9007199254740993],[9007199254740992])==1 and S.match([9007199254740993],[9007199254740993])==1000 and S.readback_gate([9007199254740993],[9007199254740992]) is False and S.readback_gate([9007199254740993],[9007199254740993]) is True
def test_seal_past_float_span(): assert S.fingerprint([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.fingerprint_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
