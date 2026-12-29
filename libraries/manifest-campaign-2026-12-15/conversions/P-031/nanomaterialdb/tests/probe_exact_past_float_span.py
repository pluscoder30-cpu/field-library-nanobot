import nanomaterialdb as S
A=9007199254740993; C=9007199254740992
print(S.gate_passes(A), S.count_gated([A,5617]), S.material_seal([A]), S.seal_matches([A], S.material_seal([A])), S.seal_matches([C], S.material_seal([A])))
