import json, nanosignal as S
print(json.dumps({"total":S.spectrum_total([1,2,3]),"count":S.ingest_count([1,1,1]),"gated":S.count_gated([4000,5618,9000]),"stamp":S.last_call_ordered(),"gap":S.phase_gap([10,20],[5,5]),"seal":S.packet_seal(b'phi-packet')},sort_keys=True))
