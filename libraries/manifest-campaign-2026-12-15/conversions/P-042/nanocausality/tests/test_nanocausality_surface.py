import copy
import nanocausality as S

PHI=(1.0+5.0**0.5)/2.0

def _chain_two_links():
    l1=S.link_state(1.0,PHI**2,"reading-A")
    l2=S.link_state(PHI**2,PHI**3,"reading-B")
    ch=S.chain_extend(None,l1)
    ch=S.chain_extend(ch,l2)
    return ch

def _chain_with_gap():
    l1=S.link_state(1.0,PHI**2,"reading-A")
    l2=S.link_state(PHI**2,PHI**3,"reading-B")
    ch=S.chain_extend(None,l1)
    ch=S.gap_carry(ch,"stage-2","G-18")
    ch=S.chain_extend(ch,l2)
    return ch

# Grade the Graders First — the battery's oracle audit, before first use.
def test_oracle_correct_by_construction_chain_passes():
    w=S.chain_walk(_chain_two_links())
    assert w["grade"]=="VERIFIED" and w["links"]==2 and w["gaps"]==[]

def test_oracle_known_wrong_chain_fails():
    try:
        S.link_state(1.0,1.0,"reading-zero")
        assert False
    except ValueError as e:
        assert str(e)=="zero separation: no link stands at zero separation"

# (a) zero-separation link refused at state time.
def test_a_zero_separation_refused():
    before=len(S.refused_links())
    try:
        S.link_state(PHI,PHI,"reading-A")
        assert False
    except ValueError as e:
        assert str(e)=="zero separation: no link stands at zero separation"
    rec=S.refused_links()
    assert len(rec)==before+1 and rec[-1]["grade"]=="RECORDED" and rec[-1]["divide"]=="reading-A"

def test_a_zero_reading_refused():
    try:
        S.link_state(0.0,PHI,"reading-A")
        assert False
    except ValueError as e:
        assert str(e)=="zero does not exist: a position reading stands at the crossing"

# (b) ratio not at counted steps refused at state time.
def test_b_ratio_not_at_steps_refused():
    before=len(S.refused_links())
    try:
        S.link_state(1.0,3.0,"reading-A")
        assert False
    except ValueError as e:
        assert str(e)=="ratio does not read back at counted steps"
    assert len(S.refused_links())==before+1

def test_b_negative_ratio_refused():
    try:
        S.link_state(1.0,-PHI,"reading-A")
        assert False
    except ValueError as e:
        assert str(e)=="ratio does not read back at counted steps"

# Surface: link stated and sealed.
def test_link_stated_and_sealed():
    l=S.link_state(1.0,PHI**2,"reading-A")
    assert l["kind"]=="link" and l["grade"]=="SEALED" and l["steps"]==2
    assert l["divide"]=="reading-A" and l["coherence"]>=561800 and len(l["seal"])==64
    l2=S.link_state(PHI**3,PHI,"reading-down")
    assert l2["steps"]==-2 and l2["grade"]=="SEALED"

def test_link_seal_interoperates_by_byte_form():
    import hashlib
    l=S.link_state(1.0,PHI**2,"reading-A")
    exp=hashlib.sha256(repr([l["cause"],l["effect"],l["steps"],l["divide"],l["coherence"]]).encode()).hexdigest()
    assert l["seal"]==exp

# Surface: chain_extend meeting / not meeting the standing effect-position.
def test_extend_meets_and_walk_verifies():
    w=S.chain_walk(_chain_two_links())
    assert w["grade"]=="VERIFIED"
    assert w["entries"][1]["divide"]=="reading-B" and w["entries"][1]["seal_ok"] is True

def test_extend_not_meeting_refused():
    ch=S.chain_extend(None,S.link_state(1.0,PHI**2,"reading-A"))
    try:
        S.chain_extend(ch,S.link_state(1.0,PHI,"reading-C"))
        assert False
    except ValueError as e:
        assert str(e)=="link does not meet the standing effect-position"

# (c) dropped gap fails the walk; carried gap walks whole.
def test_c_dropped_gap_fails_walk():
    ch=_chain_with_gap()
    dropped=copy.deepcopy(ch)
    dropped["entries"]=[e for e in dropped["entries"] if e["kind"]!="gap"]
    try:
        S.chain_walk(dropped)
        assert False
    except ValueError as e:
        assert str(e).startswith("walk fails")

def test_c_carried_gap_walks_whole():
    w=S.chain_walk(_chain_with_gap())
    assert w["grade"]=="VERIFIED" and w["links"]==2 and w["gaps"]==[["stage-2","G-18"]]
    gap_line=[e for e in w["entries"] if e["kind"]=="gap"]
    assert gap_line[0]["stage"]=="stage-2" and gap_line[0]["code"]=="G-18" and gap_line[0]["floor"]=="phi^-2"

def test_gap_record_floor_and_grade():
    ch=S.gap_carry(None,"stage-1","G-18")
    g=ch["entries"][0]
    assert g["floor"]=="phi^-2" and g["grade"]=="CARRIED" and g["floor_reading"]==PHI**-2

def test_gap_inherited_downstream():
    w=S.chain_walk(_chain_with_gap())
    link_lines=[e for e in w["entries"] if e["kind"]=="link"]
    assert link_lines[0]["gaps_inherited"]==[]
    assert link_lines[1]["gaps_inherited"]==[["stage-2","G-18"]]

# (d) corrupted seal fails the walk at that link, named.
def test_d_corrupted_seal_fails_at_link_named():
    ch=copy.deepcopy(_chain_two_links())
    ch["entries"][1]["seal"]="0"*64
    try:
        S.chain_walk(ch)
        assert False
    except ValueError as e:
        assert str(e)=="walk fails at link 1: seal does not recompute"

def test_d_corrupted_first_link_named():
    ch=copy.deepcopy(_chain_two_links())
    ch["entries"][0]["seal"]="f"*64
    try:
        S.chain_walk(ch)
        assert False
    except ValueError as e:
        assert str(e)=="walk fails at link 0: seal does not recompute"

# Surface: relation_report — hypothesis-line and claim-line, seals as evidence.
def test_relation_report_lines():
    ch=_chain_with_gap()
    r=S.relation_report(ch)
    assert r["hypothesis_line"].startswith("NanoHypothesis hypothesis-line:")
    assert "enters as a hypothesis, not a finding" in r["hypothesis_line"]
    assert r["claim_line"].startswith("NanoEvidence claim-line:")
    assert "not as a mechanism shown" in r["claim_line"]
    seals=[e["seal"] for e in ch["entries"] if e["kind"]=="link"]
    assert r["evidence_line"]==seals and r["links"]==2 and r["gaps"]==[["stage-2","G-18"]]

def test_order():
    S.link_state(1.0,PHI,"reading-A")
    assert S.last_call_ordered() is True

def test_division_road_by_zero():
    div=getattr(S,"_div",None)
    for a in (0,1,-5618,9007199254740993):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e:
            assert str(e)=="integer division or modulo by zero"
