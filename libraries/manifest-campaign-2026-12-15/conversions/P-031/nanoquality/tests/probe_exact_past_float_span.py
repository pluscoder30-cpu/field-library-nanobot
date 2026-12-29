import nanoquality as S
A=9007199254740993; C=9007199254740992
print(S.gate_passes(A), S.count_gated([A,5617]), S.quality_seal([A]), S.seal_matches([A], S.quality_seal([A])), S.seal_matches([C], S.quality_seal([A])))
