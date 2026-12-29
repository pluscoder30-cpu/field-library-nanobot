import json, nanowaste as S
print(json.dumps({"open":S.waste_open(1000),"book":S.waste_book(100,50),"total":S.waste_total([10,20,30]),"remainder":S.waste_remainder(1000,750),"balance":S.waste_balance(1000,750,250),"seal":S.waste_seal([1000,250]),"stamp":S.last_call_ordered()},sort_keys=True))
