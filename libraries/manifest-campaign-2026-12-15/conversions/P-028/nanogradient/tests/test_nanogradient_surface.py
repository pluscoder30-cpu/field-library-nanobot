import nanogradient as S
def test_step_total(): assert S.step_total([100,300,250])==150 and S.step_total([500])==0 and S.step_total([])==0
def test_baseline_delta(): assert S.baseline_delta(900,400)==500 and S.baseline_delta(400,900)==-500 and S.baseline_delta(0,0)==0
def test_peak_gradient_ties(): assert S.peak_gradient([0,50,100,120])==50 and S.peak_index([0,50,100,120])==0
def test_peak_index_empty_single(): assert S.peak_index([])==-1 and S.peak_index([7])==-1 and S.peak_gradient([7])==0
def test_peak_negative_steps(): assert S.peak_gradient([900,500,100])==-400 and S.peak_index([900,500,100])==0
def test_finding_count(): assert S.finding_count([100,900,950],100,500)==2 and S.finding_count([100,100],100,500)==0
def test_finding_band_edges(): assert S.finding_count([600],100,500)==0 and S.finding_count([601],100,500)==1 and S.finding_count([100],100,-1)==1
def test_flat_flag(): assert S.flat_flag([7,7,7]) is True and S.flat_flag([7,8]) is False and S.flat_flag([]) is True
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5618,5619,100])==2
def test_order(): S.step_total([1,2]); assert S.last_call_ordered() is True
