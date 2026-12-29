import vedofield as vf
TET=[0.,0.,0., 1.,0.,0., 0.,1.,0., 0.,0.,1.]
FACES=[0,2,1, 0,1,3, 0,3,2, 1,2,3]
def test_centroid():
    c=vf.centroid(TET); assert all(abs(a-b)<1e-9 for a,b in zip(c,[0.25,0.25,0.25]))
def test_bounding_box():
    assert vf.bounding_box(TET)==[0.0,0.0,0.0,1.0,1.0,1.0]
def test_surface_area():
    assert abs(vf.surface_area(TET,FACES)-(1.5+ (3**0.5)/2))<1e-9
def test_signed_volume():
    assert abs(abs(vf.signed_volume(TET,FACES))-1.0/6.0)<1e-9
def test_point_cloud_mean():
    assert vf.point_cloud_mean([0.,0.,0., 2.,2.,2.])==[1.0,1.0,1.0]
