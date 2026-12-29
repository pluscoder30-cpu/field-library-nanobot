import json, nanogradientfree as S
print(json.dumps({"total":S.nanogradientfree_total([1000,2000]),"seal":S.nanogradientfree_seal([5618,9000]),"specific":S.count_gated([5617,5618,5619]),"mean":S.nanogradientfree_mean([9007199254740993,9007199254740993])},sort_keys=True))
