import json, nanoproof as S
print(json.dumps({"at_gate":S.threshold_holds(5618),"below":S.threshold_holds(5617),"proof":S.proof_run(S.property_state("p",[6000,5618])),"closure":S.closure_measure([1000,1003,999],1000),"tamper_caught":S.tamper_counterproof(S.property_state("p",[6000,7000]),1,100),"stamp":S.last_call_ordered()},sort_keys=True))
