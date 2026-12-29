import nanologging as S
def _chain():
    c=S.LogChain(); c.append("reading",100); c.append("refusal",200); c.append("reading",300); return c
def test_length(): assert _chain().length()==3
def test_verify_linkage(): assert _chain().verify() is True
def test_census_agrees(): c=_chain(); assert c.census()==c.length()==3
def test_count_kind(): assert _chain().count_kind("reading")==2 and _chain().count_kind("refusal")==1
def test_refusal_same_grammar(): c=_chain(); assert set(c.entries[1].keys())==set(c.entries[0].keys())
def test_seq_gapless(): c=_chain(); assert [e["seq"] for e in c.entries]==[1,2,3]
def test_hash_recompute(): c=_chain(); assert c.verify() is True
def test_kinds(): assert _chain().kinds()==["reading","refusal"]
def test_empty_verify(): assert S.LogChain().verify() is True and S.LogChain().length()==0
def test_total_bodies(): assert S.total_bodies([10,20,30])==60
def test_ordered():
    S.total_bodies([1]); assert S.last_call_ordered() is True
