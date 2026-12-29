import json, nanointerface as S
print(json.dumps({"socket":S.socket_accepts(("payloads","stage_record","work_dir")),"grade":S.render_grade([1,2]),"stale":S.stale_manifest(2,1),"hash":S.sequence_hash([1,2,3]),"total":S.total_payload([10,20])},sort_keys=True))
