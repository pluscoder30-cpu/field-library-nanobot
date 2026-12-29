import json, nanostability as S
print(json.dumps({"read":S.stability_read([9000,5618]),"margin":S.stability_margin(9007199254740993),"watch":S.stability_watch([5617,5618]),"stop":S.stability_stop(5618),"seal":S.stability_seal([5618,9000])},sort_keys=True))
