import nanoboundary as S
A=9007199254740993; C=9007199254740992; M=1152921504606846976; N=-9007199254740993
rows=[]
for a,b in [([A],[C]),([C],[A]),([A],[A]),([M,5],[M-1,9]),([N],[C]),([A],[N]),([10,20],[15,10]),([100],[1,2,3]),([5,5],[5,5])]:
    rows.append((S.boundary_form(a,b),S.boundary_flux(a,b),S.boundary_flux(b,a),S.boundary_balanced(a,b),S.interface_count(a,b),S.boundary_check(a,b,A if a==[A] else 5)))
for a,b in [([],[]),([1],[]),([],[1])]:
    try: rows.append(S.boundary_form(a,b))
    except Exception as e: rows.append((type(e).__name__,str(e)))
try: S.boundary_check([1],[1],-1)
except Exception as e: rows.append((type(e).__name__,str(e)))
s=S.boundary_seal([A],[C]); rows.append((s,S.seal_matches([A],[C],s),S.seal_matches([C],[C],s)))
print(rows)
