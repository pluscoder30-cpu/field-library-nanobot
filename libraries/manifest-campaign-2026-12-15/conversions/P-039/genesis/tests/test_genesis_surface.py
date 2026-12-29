import genesisfield as gf
def test_spring_energy_at_rest(): assert gf.spring_energy(1.0)==0.0
def test_spring_energy_stretched(): assert gf.spring_energy(2.0)==50.0
def test_spring_force_restoring(): assert gf.spring_force_scalar(2.0)==-100.0
def test_kinetic_energy(): assert gf.kinetic_energy([3.,4.,0.],[2.0])==25.0
def test_total_and_scene_step():
    e={"positions":[0.,0.,0., 1.,0.,0.],"velocities":[0.,0.,0., 0.,0.,0.],"masses":[1.0,1.0],"bonds":[(0,1)]}
    assert gf.total_energy(e["positions"],e["velocities"],e["masses"],e["bonds"])==0.0
    assert gf.scene_energy([e])==0.0
    e2={"positions":[0.,0.,0., 2.,0.,0.],"velocities":[0.,0.,0., 0.,0.,0.],"masses":[1.0,1.0],"bonds":[(0,1)]}
    out=gf.scene_step([e2],0.01); p=out[0]["positions"]
    assert p[0]>0.0 and p[3]<2.0 and p[2]<0.0
