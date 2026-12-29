
import math, dscribefield as m
POS=[(0.0,0.0,0.0),(1.4,0.2,0.0),(0.3,1.1,0.5)]; Z=[6.0,1.0,8.0]
def test_centre_of_mass():
    c=m.centre_of_mass(POS,[12.0,1.0,16.0]); assert abs(c[0]-(1.4+4.8)/29.0)<1e-9
def test_pairwise_count_and_value():
    d=m.pairwise_distances(POS); assert len(d)==3; assert abs(d[0]-math.sqrt(1.4**2+0.2**2))<1e-9
def test_coulomb_diagonal():
    cm=m.coulomb_matrix(POS,Z); assert abs(cm[0][0]-0.5*6.0**2.4)<1e-9
def test_coulomb_offdiag_symmetric():
    cm=m.coulomb_matrix(POS,Z); assert abs(cm[0][1]-cm[1][0])<1e-12; assert cm[0][1]>0
def test_descriptor_sorted_desc():
    v=m.descriptor_vector(POS,Z); assert v==sorted(v,reverse=True); assert len(v)==3
def test_descriptor_matches_norms():
    cm=m.coulomb_matrix(POS,Z); v=m.descriptor_vector(POS,Z)
    assert abs(v[0]-max(math.sqrt(sum(x*x for x in r)) for r in cm))<1e-9
def test_soap_positive_and_cutoff():
    s=m.soap_like(POS,Z); assert s>0
    far=[(0.0,0.0,0.0),(20.0,0.0,0.0)]; assert m.soap_like(far,[1.0,1.0])==0.0
def test_single_atom():
    assert m.pairwise_distances([(1.0,2.0,3.0)])==[]; assert len(m.descriptor_vector([(0,0,0)],[6.0]))==1
