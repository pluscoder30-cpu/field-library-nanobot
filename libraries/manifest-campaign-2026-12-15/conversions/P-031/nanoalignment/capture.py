import json, nanoalignment as S
print(json.dumps({"read":S.alignment_read([1000,2000]),"err":S.alignment_error(9007199254740992,9007199254740993),"corr":S.alignment_correct(-3),"within":S.alignment_within(-5,5),"seal":S.alignment_seal([5618,9000])},sort_keys=True))
