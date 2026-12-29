import nanoresource as S
def test_ledger_count(): assert S.ledger_count([1,1,1,1])==4
def test_granted_served(): assert S.total_granted([100,200,50])==350 and S.total_served([80,200,50])==330
def test_owed(): assert S.owed_amount(350,330)==20 and S.owed_amount(100,100)==0
def test_balance(): assert S.ledger_balanced(350,330,20) is True and S.ledger_balanced(350,330,21) is False
def test_addressing_cost(): assert S.addressing_cost_kb(3,24)==72 and S.addressing_cost_kb(1,24)==24
def test_tiers(): assert S.count_tier([1,3,1,3],3)==2 and S.first_tier([1,3,1],3)==1
def test_stock(): assert S.max_stock([5,40,9])==40 and S.min_stock([5,40,9])==5 and S.count_over_reserve([5,40,9],10)==1 and S.has_stock(40,40) is True
def test_ordered():
    S.ledger_count([1]); assert S.last_call_ordered() is True
