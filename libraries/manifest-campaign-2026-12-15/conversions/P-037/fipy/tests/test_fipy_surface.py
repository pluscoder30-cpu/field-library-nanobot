
import fipyfield as m
def test_mass_conserved():
    v=[0.0,0.0,1.0,0.0,0.0]; out=m.diffuse(v, steps=10)
    assert abs(m.total_mass(out)-m.total_mass(v)) < 1e-9
def test_peak_decays():
    v=[0.0,0.0,1.0,0.0,0.0]; assert m.max_value(m.diffuse(v, steps=5)) < 1.0
def test_uniform_unchanged():
    assert m.diffuse([2.0]*5, steps=3) == [2.0]*5
def test_flux_sign():
    f=m.face_fluxes([1.0,0.0]); assert f[0] > 0
def test_flux_uniform_zero():
    assert m.face_fluxes([1.0,1.0,1.0]) == [0.0,0.0]
def test_steady_linear():
    s=m.steady_state(5); assert s[0]==1.0 and s[-1]==0.0 and abs(s[2]-0.5)<1e-12
def test_diffuse_spreads():
    out=m.diffuse([0.0,0.0,1.0,0.0,0.0], steps=2); assert out[1] > 0 and out[3] > 0
def test_mass_dx():
    assert m.total_mass([1.0,2.0], dx=0.5) == 1.5
