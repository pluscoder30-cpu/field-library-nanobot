import json, nanoversioning as S
print(json.dumps({"replay":S.replay_count(["add","add","retire"]),"retired":S.retired_count(["active","retired"]),"silent":S.silent_edit_allowed(),"hash":S.sequence_hash([1,2,3]),"total":S.total_versions([1,2,3])},sort_keys=True))
