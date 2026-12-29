import nanosecurity as S
def test_receipt_count(): assert S.receipt_count([1,1,1,1])==4 and S.total_sealed_bytes([100,200,50])==350
def test_linkage_walk(): assert S.chain_breaks([11,22,33],[11,22,33])==0 and S.chain_intact([11,22,33],[11,22,33]) is True and S.first_break([11,22,33],[11,22,33])==-1
def test_tamper_cases(): assert S.chain_breaks([11,99,33],[11,22,33])==1 and S.first_break([11,99,33],[11,22,33])==1 and S.chain_intact([11,99,33],[11,22,33]) is False
def test_genesis(): assert S.genesis_ok(4242,4242) is True and S.genesis_ok(4242,1111) is False
def test_quarantine(): assert S.quarantine_latched(1) is True and S.quarantine_latched(0) is False
def test_tamper_count(): assert S.tamper_count([0,1,0,1],1)==2 and S.count_over_size([100,900,200],500)==1 and S.max_receipt_bytes([100,900,200])==900
def test_seal_digest(): assert S.seal_digest('abc')=='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
def test_ordered():
    S.receipt_count([1]); assert S.last_call_ordered() is True
