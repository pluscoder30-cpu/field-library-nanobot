import json, nanodisassembly as S
print(json.dumps({"plan":S.disassembly_plan([1000,2000]),"sep":S.separate(0,9007199254740993),"acct":S.parts_account(7,7),"seal":S.disassembly_seal([5618,9000])},sort_keys=True))
