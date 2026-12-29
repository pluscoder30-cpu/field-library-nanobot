import nanoemergence as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_deviation_first(): assert S.deviation_first([1,2,3],[1,2,3])==-1 and S.deviation_first([1,2,3],[1,9,3])==1 and S.deviation_first([],[])==-1 and S.deviation_first([5],[6])==0
def test_deviation_first_unequal(): assert S.deviation_first([1,2],[1,2,3])==2 and S.deviation_first([1,2,3],[1,2])==2 and S.deviation_first([],[1])==0 and S.deviation_first([1,9],[1])==1
def test_deviation_count(): assert S.deviation_count([1,2,3],[1,9,8])==2 and S.deviation_count([1,2],[1,2,9])==0 and S.deviation_count([],[])==0
def test_match_count(): assert S.match_count([1,2,3],[1,9,3])==2 and S.match_count([1,2],[1,2,9])==2 and S.match_count([],[])==0
def test_crossing(): assert S.crossing_cycle([100,5617,5618])==2 and S.crossing_cycle([100])==-1 and S.crossing_count([5617,5618,5619])==2
def test_ties_duplicates(): assert S.deviation_first([7,7,7],[7,7,8])==2 and S.deviation_count([7,7],[7,7])==0 and S.match_count([7,7],[7,7])==2
def test_seal(): s=S.emergence_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.emergence_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.crossing_count([1]); assert S.last_call_ordered() is True
def test_deviation_past_float_span(): assert S.deviation_first([9007199254740993,9007199254740992],[9007199254740993,9007199254740993])==1 and S.deviation_first([9007199254740992],[9007199254740993])==0 and S.deviation_count([9007199254740993,9007199254740993],[9007199254740992,9007199254740993])==1 and S.match_count([9007199254740993,9007199254740992],[9007199254740993,9007199254740993])==1
def test_deviation_unequal_past_float_span(): assert S.deviation_first([9007199254740993],[9007199254740993,9007199254740992])==1 and S.match_count([9007199254740993,9007199254740992],[9007199254740993])==1
def test_seal_past_float_span(): assert S.emergence_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.emergence_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
