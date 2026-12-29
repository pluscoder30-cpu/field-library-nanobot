import nanoboundary as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_form(): assert S.boundary_form([10,20,30],[15,10])==20 and S.boundary_form([5],[9])==5 and S.boundary_form([7,7],[7,7])==14
def test_form_unequal(): assert S.boundary_form([100],[1,2,3])==1 and S.interface_count([100],[1,2,3])==1 and S.interface_count([1,2],[1,2,3])==2
def test_flux(): assert S.boundary_flux([10,20],[15,10])==10 and S.boundary_flux([15,10],[10,20])==5 and S.boundary_flux([5,5],[5,5])==0
def test_balanced(): assert S.boundary_balanced([5,5],[5,5]) is True and S.boundary_balanced([10,20],[15,10]) is False and S.boundary_balanced([10],[5]) is False
def test_check(): assert S.boundary_check([10,20],[15,10],20) is True and S.boundary_check([10,20],[15,10],21) is False
def test_both_sides_refusal():
    for a,b in [([],[]),([1],[]),([],[1])]:
        try: S.boundary_form(a,b); assert False
        except ValueError as e: assert str(e)=="boundary needs both sides"
def test_check_refusal():
    try: S.boundary_check([1],[1],-1); assert False
    except ValueError as e: assert str(e)=="required strength must not be negative"
def test_seal(): s=S.boundary_seal([10,20],[15,10]); assert S.seal_matches([10,20],[15,10],s) is True and S.seal_matches([10],[15,10],s) is False and S.seal_matches([10,20],[15],s) is False
def test_order(): S.boundary_form([1],[1]); assert S.last_call_ordered() is True
def test_flux_past_float_span(): assert S.boundary_flux([9007199254740993],[9007199254740992])==1 and S.boundary_flux([9007199254740992],[9007199254740993])==0 and S.boundary_balanced([9007199254740993],[9007199254740992]) is False and S.boundary_balanced([9007199254740992],[9007199254740993]) is False and S.boundary_balanced([9007199254740993],[9007199254740993]) is True
def test_form_past_float_span(): assert S.boundary_form([9007199254740993],[9007199254740993])==9007199254740993 and S.boundary_form([1152921504606846976,5],[1152921504606846975,9])==1152921504606846980 and S.boundary_check([9007199254740993],[9007199254740993],9007199254740993) is True and S.boundary_check([9007199254740993],[9007199254740993],9007199254740994) is False and S.boundary_flux([-9007199254740993],[9007199254740992])==0 and S.boundary_flux([9007199254740993],[-9007199254740993])==18014398509481986
def test_seal_past_float_span(): assert S.boundary_seal([9007199254740993],[9007199254740992])=="a529e747eeb040b66c65b08e4f54579b83ccfc3290dd9240a100dd5514054af0" and S.seal_matches([9007199254740993],[9007199254740992],S.boundary_seal([9007199254740993],[9007199254740992])) is True and S.seal_matches([9007199254740992],[9007199254740992],S.boundary_seal([9007199254740993],[9007199254740992])) is False
