import json, nanofalsify as S
print(json.dumps({"falsifiers":S.falsifier_count([1,1,1]),"tamper":S.tamper_count([1,1]),"cases":S.case_total([10,20]),"gated":S.count_gated([6000,100]),"stamp":S.last_call_ordered()},sort_keys=True))
