import lammpsfield as lf, math
def test_pair_energy_minimum():
    assert abs(lf.pair_energy(2**(1/6))+1.0)<1e-9
def test_pair_energy_at_sigma():
    assert lf.pair_energy(1.0)==0.0
def test_total_energy_two_particles():
    assert abs(lf.total_energy([0.,0.,0., 1.5,0.,0.])-lf.pair_energy(1.5))<1e-9
def test_forces_equal_opposite():
    f=lf.compute_forces([0.,0.,0., 1.5,0.,0.]); assert abs(f[0]+f[3])<1e-9 and f[1]==0.0 and f[2]==0.0
def test_verlet_step_moves():
    p,v=lf.verlet_step([0.,0.,0., 2.,0.,0.],[0.,0.,0., 0.,0.,0.],[1.0,1.0],0.01)
    assert p[0]>0.0 and p[3]<2.0
