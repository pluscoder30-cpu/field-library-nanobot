import nanoinvariant as S
A=9007199254740993; C=9007199254740992; M=1152921504606846976; N=-9007199254740993
rows=[]
for a,b in [([A],[C]),([C],[A]),([A],[A]),([A,C],[C,A]),([M],[A]),([N],[A]),([A,-1],[C,-1]),([M,A],[A,M]),([],[]),([1,2],[1,2,0]),([3,1,4],[4,1,3])]:
    rows.append((S.invariant_check(a,b),S.broken_invariant(a,b),S.invariant_props(a),S.register_total(a)))
for r in (-1,10,A):
    try: rows.append(S.ladder_invariant_at(r))
    except Exception as e: rows.append((type(e).__name__,str(e)))
s=S.invariant_seal([A]); rows.append((s,S.seal_matches([A],s),S.seal_matches([C],s)))
print(rows)
