import json, nanowave as S
print(json.dumps({"taps":S.tap_total([100,900,900]),"prop":S.propagated_total([1000,200],5),"interfere":S.interfere_total([1,2],[10,20]),"peakidx":S.cir_peak_index([100,900,900]),"amb":S.ambiguity_total([100,900],[900,100]),"stamp":S.last_call_ordered()},sort_keys=True))
