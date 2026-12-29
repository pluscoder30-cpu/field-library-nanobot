import nanosymmetry as S
B=9007199254740993; Bm=9007199254740992; T=1152921504606846976
vals=[B,Bm,B,Bm]
print("unit_audit",S.unit_size(vals))
print("repeat_audit",S.repeat_count(vals))
print("break_audit",S.break_index(vals,1),S.break_index(vals,3))
print("present_audit",S.symmetry_present(vals))
print("angle_big",S.angle_milli(T),S.angle_milli(B))
print("common",S.unit_size([1,2,1,2]),S.repeat_count([1,2,1]),S.break_index([1,2,1,9],2),S.angle_milli(3),S.symmetry_present([1,2,3]))
print("seal_big",S.symmetry_seal(vals))
print("seal_cross_accept",S.seal_matches(vals,"d62ff376c0ef7b4584fb7b1ff1daa9593201e1900a6b003918bf5a7e3dda1af5"))
for bad in [0,-2]:
    try: S.break_index([1],bad); print("norefusal",bad)
    except ValueError as e: print("refusal",bad,type(e).__name__,e)
