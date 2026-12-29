import nanocompatibility as S
A=9007199254740993; C=9007199254740992
print(S.gate_passes(A), S.count_gated([A,5617]), S.compat_seal([A]), S.seal_matches([A], S.compat_seal([A])), S.seal_matches([C], S.compat_seal([A])))
