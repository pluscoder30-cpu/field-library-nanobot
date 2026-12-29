import json, nanoverify as S
spec=S.spec_seal([100,200,300,400])
print(json.dumps({"compare":S.done_compare(spec,[100,200,999,400]),"close_no_spec":S.close_refuse(None,[1]),"args":S.argument_check([1,2,3],[1,2,3]),"stamp":S.last_call_ordered()},sort_keys=True))
