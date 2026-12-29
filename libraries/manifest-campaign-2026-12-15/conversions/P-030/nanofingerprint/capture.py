import json, nanofingerprint as S
print(json.dumps({"match":S.match([5618,9000,100],[5618,9000,999]),"passes":S.match_passes([1,2],[1,2]),"gate":S.readback_gate([1,2],[1,2]),"kappa":S.kappa_of(5),"seal":S.fingerprint([5618,9000])},sort_keys=True))
