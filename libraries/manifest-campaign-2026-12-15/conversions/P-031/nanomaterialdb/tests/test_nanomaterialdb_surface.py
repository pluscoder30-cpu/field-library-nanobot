import nanomaterialdb as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_eight_endmembers(): ks=[1000,1000,1000,1000,792,792,721,1000]; assert S.material_count(ks)==8 and S.material_total(ks)==7305 and S.material_max(ks)==1000 and S.material_min(ks)==721 and S.material_recompute(ks)==7305 and S.material_verify(ks,7305) is True and S.material_verify(ks,7306) is False
def test_get(): assert S.material_get([1000,792,721],1)==792 and S.material_get([5],0)==5
def test_get_refusal():
    for bad in (-1,3):
        try: S.material_get([1,2],bad); assert False
        except ValueError as e: assert str(e)=="material index out of range"
def test_put(): assert S.material_put([1,2],3,1)==[1,2,3] and S.material_put([],7,2)==[7]
def test_put_unsourced():
    try: S.material_put([1],2,0); assert False
    except ValueError as e: assert str(e)=="unsourced material entry refused"
def test_mean_floor(): assert S.material_mean([10,20,25])==18 and S.material_mean([-10,0])==-5 and S.material_mean([-7,0,0])==-3 and S.material_mean([7])==7
def test_mean_empty():
    try: S.material_mean([]); assert False
    except ValueError as e: assert str(e)=="material mean of empty record refused"
def test_empty(): assert S.material_total([])==0 and S.material_max([])==0 and S.material_min([])==0 and S.material_count([])==0
def test_seal(): s=S.material_seal([1000,792]); assert S.seal_matches([1000,792],s) is True and S.seal_matches([1000],s) is False
def test_order(): S.material_total([1]); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.material_total([9007199254740993,1])==9007199254740994 and S.material_total([9007199254740993,9007199254740992])==18014398509481985 and S.material_get([9007199254740992,9007199254740993],1)==9007199254740993 and S.material_max([9007199254740993,9007199254740992])==9007199254740993 and S.material_min([9007199254740993,9007199254740992])==9007199254740992 and S.material_verify([9007199254740993,1],9007199254740994) is True
def test_mean_exact_past_float_span(): assert S.material_mean([9007199254740993,9007199254740993])==9007199254740993 and S.material_mean([-9007199254740993,0])==-4503599627370497 and S.material_put([9007199254740992],9007199254740993,1)==[9007199254740992,9007199254740993]
def test_seal_past_float_span(): assert S.material_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
