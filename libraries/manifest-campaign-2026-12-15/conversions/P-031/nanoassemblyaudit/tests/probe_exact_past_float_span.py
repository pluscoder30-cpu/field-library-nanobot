import nanoassemblyaudit as S
A=9007199254740993; C=9007199254740992
s=S.audit_seal([A],[C])
print(S.gate_passes(A), S.count_gated([A,5617]), s, S.seal_matches([A],[C],s), S.seal_matches([C],[C],s), S.audit_deviations([A],[C]))
