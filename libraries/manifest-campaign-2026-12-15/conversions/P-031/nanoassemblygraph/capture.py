import json, nanoassemblygraph as S
print(json.dumps({"total":S.graph_total([5618,9000]),"form":S.graph_form([1000,2000]),"ready":S.graph_ready([5618,9000]),"close":S.graph_close(9007199254740993,9007199254740993),"seal":S.graph_seal([5618,9000])},sort_keys=True))
