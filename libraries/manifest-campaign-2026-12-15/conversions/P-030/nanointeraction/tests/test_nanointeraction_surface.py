import nanointeraction as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([5618])==0
def test_pair_strength(): assert S.pair_strength(1000,1000,0)==1000 and S.pair_strength(1000,792,1)==396 and S.pair_strength(792,721,2)==240 and S.pair_strength(500,900,3)==125
def test_pair_refusals():
    for args,msg in [((100,100,-1),"distance must not be negative"),((-1,100,0),"kappa must not be negative"),((100,-5,0),"kappa must not be negative")]:
        try: S.pair_strength(*args); assert False
        except ValueError as e: assert str(e)==msg
def test_map_eight_endmembers(): ks=[1000,1000,1000,1000,792,792,721,1000]; assert S.map_count(ks)==28 and S.map_max(ks)==500 and len(S.interaction_map(ks))==28
def test_map_small(): assert S.interaction_map([])==[] and S.interaction_map([700])==[] and S.map_total([700])==0 and S.map_max([])==0 and S.interaction_map([1000,500])==[250]
def test_map_total_duplicates(): assert S.map_total([1000,1000,1000])==500+333+500
def test_reach_count(): assert S.reach_count([1000,1000,1000],500)==2 and S.reach_count([1000,1000],1001)==0 and S.reach_count([],0)==0
def test_reach_refusal():
    try: S.reach_count([1],-1); assert False
    except ValueError as e: assert str(e)=="threshold must not be negative"
def test_interaction_reach(): assert S.interaction_reach([1000,1000,100],0)==1 and S.interaction_reach([1000],0)==0
def test_reach_index_refusal():
    for bad in (-1,2):
        try: S.interaction_reach([1000,1000],bad); assert False
        except ValueError as e: assert str(e)=="component index out of range"
def test_gate_fn(): assert S.interaction_gate(1000,792,1,396) is True and S.interaction_gate(1000,792,1,397) is False
def test_seal(): s=S.interaction_seal([396,240]); assert S.seal_matches([396,240],s) is True and S.seal_matches([396],s) is False and S.seal_matches([],S.interaction_seal([])) is True
def test_order(): S.map_total([1,2]); assert S.last_call_ordered() is True
def test_pair_exact_past_float_span(): assert S.pair_strength(9007199254740993,9007199254740993,9007199254740993)==0 and S.pair_strength(1152921504606846976,1152921504606846976,0)==1152921504606846976 and S.pair_strength(9007199254740993,9007199254740992,0)==9007199254740992 and S.pair_strength(1152921504606846976,9007199254740993,1000000)==9007190247
def test_pair_prompt_return_large_quotient(): assert S.pair_strength(9007199254740993,9007199254740993,1000000)==9007190247
def test_map_total_exact_past_float_span(): assert S.map_total([9007199254740993,9007199254740993])==4503599627370496 and S.map_max([9007199254740993,9007199254740993])==4503599627370496
def test_seal_exact_past_float_span(): assert S.interaction_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
