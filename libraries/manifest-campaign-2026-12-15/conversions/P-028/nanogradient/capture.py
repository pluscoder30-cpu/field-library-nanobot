import json, nanogradient as S
print(json.dumps({"steps":S.step_total([100,300,250]),"peak":S.peak_gradient([0,50,100,120]),"peakidx":S.peak_index([0,50,100,120]),"findings":S.finding_count([100,900],100,500),"flat":S.flat_flag([7,7]),"stamp":S.last_call_ordered()},sort_keys=True))
