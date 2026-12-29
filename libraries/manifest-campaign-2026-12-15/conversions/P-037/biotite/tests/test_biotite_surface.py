import math
import biotitefield as bt

def test_sequence_gc_and_length():
    s = bt.Sequence("ACGTACGT")
    assert len(s) == 8 and s.gc_content() == 0.5

def test_complement():
    assert bt.Sequence("ACGT").complement().text == "ACGT"
    assert bt.Sequence("AAAC").complement().text == "GTTT"

def test_transcribe():
    assert bt.Sequence("ACGT").transcribe().text == "ACGU"

def test_bad_symbol_raises():
    try:
        bt.Sequence("ACGX"); assert False
    except ValueError:
        pass

COORDS = [(0.0, 0.0, 0.0), (3.0, 4.0, 0.0), (3.0, 4.0, 12.0)]

def test_centroid():
    a = bt.AtomArray(COORDS, ["C", "C", "O"])
    assert a.centroid() == (2.0, 8.0 / 3.0, 4.0)

def test_distance():
    a = bt.AtomArray(COORDS, ["C", "C", "O"])
    assert a.distance(0, 1) == 5.0 and a.distance(1, 2) == 12.0

def test_radius_of_gyration_positive():
    a = bt.AtomArray(COORDS, ["C", "C", "O"])
    assert a.radius_of_gyration() > 5.0

def test_bonds_cutoff():
    a = bt.AtomArray([(0.0, 0.0, 0.0), (1.4, 0.0, 0.0), (5.0, 0.0, 0.0)], ["C", "H", "O"])
    assert a.bonds() == [(0, 1)]
