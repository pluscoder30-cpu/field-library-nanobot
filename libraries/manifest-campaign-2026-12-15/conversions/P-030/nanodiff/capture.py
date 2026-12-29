import json, nanodiff as S
print(json.dumps({"diff":S.diff([100,200,300],[100,250,300]),"count":S.diff_count([1,2],[1,9]),"first":S.diff_first([1,2],[1,2,3]),"cls":S.diff_classify(0,1,0,0),"ground":S.diff_ground_reading(),"seal":S.diff_seal([1,2],[1,3])},sort_keys=True))
