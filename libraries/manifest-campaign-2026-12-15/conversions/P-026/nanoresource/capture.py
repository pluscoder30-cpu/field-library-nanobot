import json, nanoresource as S
print(json.dumps({"entries":S.ledger_count([1,1,1]),"granted":S.total_granted([100,200,50]),"owed":S.owed_amount(350,330),"balanced":S.ledger_balanced(350,330,20),"addressing_kb":S.addressing_cost_kb(3,24),"stamp":S.last_call_ordered()},sort_keys=True))
