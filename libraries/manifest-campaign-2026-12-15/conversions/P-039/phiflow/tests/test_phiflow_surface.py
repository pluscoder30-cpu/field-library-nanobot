import phiflowfield as m
def test_grid_and_gradient():
    g=m.phi_grid(5, dx=0.5); assert g==[0.0,0.5,1.0,1.5,2.0]
    gr=m.gradient([0.0,1.0,2.0,3.0]); assert all(abs(x-1.0)<1e-12 for x in gr)
def test_laplacian_and_divergence():
    lap=m.laplacian([0.0,1.0,0.0]); assert lap[1]==-2.0
    d=m.divergence([0.0,1.0,2.0,3.0]); assert all(abs(x-1.0)<1e-12 for x in d)
def test_advect_uniform_and_shift():
    assert m.advect([2.0]*5,[1.0]*5)==[2.0]*5
    out=m.advect([0.0,1.0,0.0,0.0],[1.0]*4,dt=1.0,dx=1.0); assert out[2]==1.0 and out[1]==0.0
def test_flow_step_and_pressure():
    out=m.flow_step([0.0,0.0,1.0,0.0,0.0],[0.0]*5)
    assert abs(m.total(out)-m.total([0.0,0.0,1.0,0.0,0.0]))<0.05
    assert m.pressure_mean([1.0,2.0,3.0])==2.0
    assert m.kinetic_energy([2.0])==2.0
def test_wave_step_and_energy():
    nxt=m.wave_step([0.0,1.0,0.0],[0.0,1.0,0.0],c=1.0,dt=0.1,dx=1.0)
    assert abs(nxt[1]-(2.0-1.0+0.01*(-2.0)))<1e-12
    assert m.wave_energy([1.0,1.0],[1.0,1.0])==0.0
