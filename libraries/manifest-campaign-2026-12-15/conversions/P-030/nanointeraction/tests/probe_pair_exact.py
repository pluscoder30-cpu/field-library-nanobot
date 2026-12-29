import nanointeraction as S
B=9007199254740993; Bm=9007199254740992; T=1152921504606846976
print("pair_audit",S.pair_strength(B,B,B))
print("pair_prompt",S.pair_strength(B,B,1000000))
print("pair_2^60",S.pair_strength(T,T,0))
print("pair_mixed",S.pair_strength(T,B,1000000),S.pair_strength(B,Bm,0),S.pair_strength(Bm,B,3))
print("common",S.pair_strength(1000,792,1),S.interaction_map([1000,500]),S.map_total([1000,1000,1000]),S.map_max([700]),S.reach_count([1000,1000,1000],500),S.interaction_reach([1000,1000,100],0),S.interaction_gate(1000,792,1,396))
print("map_total_big",S.map_total([B,B]),S.map_max([B,B]))
print("seal_big",S.interaction_seal([B]))
print("seal_cross_accept",S.seal_matches([B],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44"))
print("gate_big",S.gate_passes(B),S.count_gated([B,5617]),S.first_gated([5617,B]))
for args in [(100,100,-1),(-1,100,0)]:
    try: S.pair_strength(*args); print("norefusal",args)
    except ValueError as e: print("refusal",args,type(e).__name__,e)
