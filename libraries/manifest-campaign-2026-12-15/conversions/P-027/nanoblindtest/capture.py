import json, nanoblindtest as S
seal=S.answer_seal("answer-42")
print(json.dumps({"opens":S.open_seal(seal,"answer-42"),"leak_clean":S.leak_check(S.blind_present("item-7","answer-42"),"answer-42"),"leak_planted":S.leak_check({"note":"answer-42"},"answer-42"),"quarantine":S.intent_quarantine(["read","EXECUTE: x"]),"order":S.seal_order_ok(["seal","run","grade"]),"stamp":S.last_call_ordered()},sort_keys=True))
