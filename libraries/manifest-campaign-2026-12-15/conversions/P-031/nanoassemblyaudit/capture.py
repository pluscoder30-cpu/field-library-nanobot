import json, nanoassemblyaudit as S
print(json.dumps({"open":S.audit_open([100,200],[100,200]),"deviations":S.audit_deviations([100,200],[90,250]),"run":S.audit_run([100,200],[90,250],10),"passes":S.audit_passes([100],[100],0),"seal":S.audit_seal([100,200],[100,250]),"stamp":S.last_call_ordered()},sort_keys=True))
