import nanofractal as S
def test_count_total_duplicates(): assert S.pattern_count([7,7,7])==3 and S.pattern_total([7,7,7])==21 and S.pattern_total([])==0
def test_extrema_ties_empty(): assert S.max_value([9000,9000,100])==9000 and S.min_value([100,100])==100 and S.max_value([])==0 and S.min_value([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([5618])==0
def test_ladder_terms(): assert [S.ladder_term(n) for n in range(7)]==[1,1,2,3,5,8,13] and S.ladder_term(10)==89
def test_ladder_refusal():
    for bad in (-1,-100):
        try:
            S.ladder_term(bad); assert False
        except ValueError as e: assert str(e)=="rung must not be negative"
def test_recursion_identity(): assert all(S.recursion_holds(n) is True for n in range(2,13))
def test_ladder_exact_past_float_span(): assert [S.ladder_term(n) for n in (77,78,80,90,100,150,200)]==[8944394323791464,14472334024676221,37889062373143906,4660046610375530309,573147844013817084101,16130531424904581415797907386349,453973694165307953197296969697410619233826]
def test_recursion_holds_past_float_span(): assert all(S.recursion_holds(n) is True for n in (78,80,90,100,150,200)) and all(S.recursion_holds(n) is True for n in range(76,102))
def test_recursion_refusal():
    for bad in (0,1,-5):
        try:
            S.recursion_holds(bad); assert False
        except ValueError as e: assert str(e)=="recursion needs n of at least 2"
def test_self_similar_lengths(): assert S.self_similar([1,2],[1,2]) is True and S.self_similar([1,2],[1,2,0]) is False and S.self_similar([1,2,0],[1,2]) is False and S.self_similar([],[]) is True and S.self_similar([3],[4]) is False
def test_seal_roundtrip(): s=S.fractal_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618],s) is False and S.seal_matches([],S.fractal_seal([])) is True and S.fractal_seal([5,5])!=S.fractal_seal([5])
def test_order(): S.pattern_total([1]); assert S.last_call_ordered() is True
