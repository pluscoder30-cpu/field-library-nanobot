import json, nanoconservation as S
print(json.dumps({"total":S.account_total([5618,9000]),"owed":S.census_owed(10,7),"balanced":S.census_balanced(5,5),"net":S.exchange_net([1,2],[3]),"seal":S.balance_seal([5618,9000]),"stamp":S.last_call_ordered()},sort_keys=True))
