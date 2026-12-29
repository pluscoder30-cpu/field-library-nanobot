import nanoprotocol as S
def test_packet_count(): assert S.packet_count([1,1,1,1])==4
def test_total_bytes(): assert S.total_payload_bytes([100,250,50])==400
def test_ancestry(): assert S.max_ancestry_depth([2,5,3])==5 and S.min_ancestry_depth([2,5,3])==2
def test_grade_travels(): assert S.count_grade([1,3,2,3],3)==2 and S.is_grade(3,3) is True and S.first_grade([1,3,2],3)==1
def test_pin_refusal(): assert S.pin_ok(4211,4211) is True and S.pin_ok(4211,9999) is False
def test_pin_digest(): assert S.pin_digest('abc')=='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
def test_over_size(): assert S.count_over_size([100,5000,200],1000)==1
def test_per_packet(): assert S.bytes_per_packet(1000,10)==100 and S.bytes_per_packet(1000,0)==0 and S.total_bytes_per_packet([1000,900],[10,9])==200
def test_refusal_is_packet(): assert S.count_grade([1,9,2,9],9)==2 and S.has_payload(512,512) is True and S.has_payload(256,512) is False
def test_ordered():
    S.packet_count([1]); assert S.last_call_ordered() is True
