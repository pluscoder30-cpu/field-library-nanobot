import nanointerface as S
def test_socket_form(): assert S.socket_accepts(("payloads","stage_record","work_dir")) is True
def test_socket_wrong_form(): assert S.socket_accepts(("payloads",)) is False
def test_two_renderers_grade(): assert S.render_grade([1,2])=="VERIFIED" and S.render_grade([3])=="VERIFIED"
def test_rendered_count(): assert S.rendered_count([1,2,3])==3
def test_stale_refused(): assert S.stale_manifest(2,1) is True and S.reseat_required(2,1) is True
def test_fresh_manifest(): assert S.stale_manifest(1,1) is False
def test_sequence_match():
    h=S.sequence_hash([1,2,3]); assert S.sequence_matches(h,h) is True and S.sequence_matches(h,"other") is False
def test_gate(): assert S.gate_before_render(9000) is True and S.gate_before_render(3000) is False
def test_total(): assert S.total_payload([10,20,30])==60
def test_max(): assert S.max_payload([10,50,30])==50 and S.max_payload([])==0
def test_ordered():
    S.rendered_count([1]); assert S.last_call_ordered() is True
