
import freudfield as m
POS=[(0.0,0.0,0.0),(1.0,0.0,0.0),(0.0,1.5,0.0),(2.0,2.0,0.0)]
def test_neighbor_count():
    assert m.neighbor_count(POS, 1.2)[0] == 1
def test_neighbor_zero_cutoff():
    assert m.neighbor_count(POS, 0.5) == [0,0,0,0]
def test_msd_zero():
    assert m.msd(POS, POS) == 0.0
def test_msd_shift():
    cur=[(x+1.0,y,z) for (x,y,z) in POS]; assert abs(m.msd(POS, cur)-1.0) < 1e-9
def test_rdf_length():
    assert len(m.rdf(POS)) == 6
def test_rdf_nonneg():
    assert all(v >= 0 for v in m.rdf(POS))
def test_mean_distance():
    assert abs(m.mean_distance([(0,0,0),(3,0,0)]) - 3.0) < 1e-12
def test_periodic_distance():
    box=(10.0,10.0,10.0)
    assert m.neighbor_count([(0.1,0,0),(9.9,0,0)], 0.5, box) == [1,1]
