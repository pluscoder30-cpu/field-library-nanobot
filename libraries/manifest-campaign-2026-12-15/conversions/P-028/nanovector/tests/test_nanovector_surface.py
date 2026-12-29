import nanovector as S
def test_ping_count_duplicates(): assert S.ping_count([900,900,700,700])==4
def test_range_total(): assert S.range_total([900,700,500])==2100 and S.range_total([])==0
def test_nearest_farthest_ties(): assert S.nearest_range([500,500,900])==500 and S.farthest_range([900,900,100])==900
def test_nearest_empty(): assert S.nearest_range([])==0 and S.farthest_range([])==0
def test_closing_rate(): assert S.closing_rate([900,700,500])==400 and S.closing_rate([500])==0 and S.closing_rate([])==0
def test_approach_flag(): assert S.approach_flag([900,500]) is True and S.approach_flag([500,900]) is False and S.approach_flag([500,500]) is False
def test_phase_noise_bound(): assert S.phase_noise_bound()==500
def test_gate_boundary(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([4000,5618,9000,5617])==2 and S.first_gated([100,5619,5618])==1 and S.first_gated([])==-1
def test_compose_unequal(): assert S.compose_total([1,2,3],[10])==16 and S.compose_total([],[])==0
def test_displace_negative_step(): assert S.displace_step(100,-30)==70 and S.displace_step(0,0)==0
def test_order(): S.ping_count([1]); assert S.last_call_ordered() is True
