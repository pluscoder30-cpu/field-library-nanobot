import json, nanonegotiation as S
print(json.dumps({"total":S.negotiation_total([1000,2000]),"seal":S.negotiation_seal([5618,9000]),"specific":S.negotiation_bid_total([5617,5618,5619]),"mean":S.negotiation_mean([9007199254740993,9007199254740993])},sort_keys=True))
