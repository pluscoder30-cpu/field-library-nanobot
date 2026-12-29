import nanophase as S
A=9007199254740993; C=9007199254740992; M=1152921504606846976; N=-9007199254740993
rows=[]
for r in (0,382,500,-3,A,C,M,N): rows.append(S.ground_reading(r))
for t,l in [(A,A+1),(A+1,A),(A,A),(C,A),(100,200),(200,200),(M,M+1)]:
    rows.append((S.phase_state(t,l),S.transition_record(t,l,l)))
for rd,l in [([C,A],A),([100,300,100,300],200),([A,C],A),([],200),([M],M)]:
    rows.append((S.transition_watch(rd,l),S.first_crossing(rd,l)))
try: S.phase_state(1,-1)
except Exception as e: rows.append((type(e).__name__,str(e)))
s=S.phase_seal([A]); rows.append((s,S.seal_matches([A],s),S.seal_matches([C],s)))
print(rows)
