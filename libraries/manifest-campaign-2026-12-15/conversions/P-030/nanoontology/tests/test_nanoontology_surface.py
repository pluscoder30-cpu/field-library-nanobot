import nanoontology as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_terms(): assert S.term_id("Fe3O4")==1 and S.term_id("Si")==8 and S.term_name(1)=="Fe3O4" and S.term_name(8)=="Si"
def test_term_roundtrip(): assert all(S.term_name(S.term_id(n))==n for n in ["Fe3O4","Ag","Au","ZnO","TiO2","TiAgAu","CeO2","Si"])
def test_unresolved():
    try: S.term_id("Xx"); assert False
    except ValueError as e: assert str(e)=="unresolved term: Xx"
def test_term_id_range():
    for bad in (0,9,-1):
        try: S.term_name(bad); assert False
        except ValueError as e: assert str(e)=="term id out of range"
def test_class_rung(): assert S.class_of("Si")==3 and S.class_of("Ag")==1 and S.rung_of("CeO2")==6 and S.rung_of("Si")==2
def test_part_of(): assert S.part_of("Ag","Fe3O4") is True and S.part_of("TiAgAu","Au") is True and S.part_of("Ag","Au") is False and S.part_of("Si","Ag") is False
def test_spine(): assert S.spine_record("Ag")==(2,1,3) and S.spine_record("Si")==(8,3,2)
def test_spine_same(): assert S.spine_record("Au")==S.spine_record("Au")
def test_resolve_total(): assert S.resolve_count(["Ag","Au"])==2 and S.resolve_count([])==0 and S.spine_total(["Fe3O4","Si"])==9
def test_resolve_refusal():
    try: S.resolve_count(["Ag","Nope"]); assert False
    except ValueError as e: assert str(e)=="unresolved term: Nope"
def test_seal(): s=S.ontology_seal(["Ag","Au"]); assert S.seal_matches(["Ag","Au"],s) is True and S.seal_matches(["Ag"],s) is False
def test_order(): S.spine_total(["Ag"]); assert S.last_call_ordered() is True
