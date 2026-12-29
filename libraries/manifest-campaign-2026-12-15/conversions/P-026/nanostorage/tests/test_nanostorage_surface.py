import nanostorage as S
def test_landed(): assert S.landed_count([1,1,1,1])==4 and S.total_payload([100,200,300])==600
def test_payload_extrema(): assert S.max_payload([100,400,200])==400 and S.min_payload([100,400,200])==100
def test_resolve(): assert S.resolve_first([11,42,22],42)==1 and S.resolve_first([11,22],42)==-1 and S.count_address([11,42,22,42],42)==2
def test_coherence_gate(): assert S.standing_ok(5618) is True and S.standing_ok(4000) is False and S.count_standing([4000,5618,9000])==2 and S.total_coherence([7000,8000])==15000
def test_no_true_zero(): assert S.min_payload([100,400])>0 and S.total_coherence([1,2])>0
def test_verify_digest(): assert S.verify_ok(777,777) is True and S.verify_ok(777,778) is False and S.payload_digest('abc')=='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
def test_capacity(): assert S.has_capacity(600,600) is True and S.has_capacity(500,600) is False
def test_ordered():
    S.landed_count([1]); assert S.last_call_ordered() is True
