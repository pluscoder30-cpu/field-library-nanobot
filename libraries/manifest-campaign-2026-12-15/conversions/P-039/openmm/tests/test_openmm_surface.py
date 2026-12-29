import openmmfield as of
def test_bond_energy_at_rest(): assert of.bond_energy(1.5)==0.0
def test_bond_energy_stretched(): assert of.bond_energy(2.5)==50.0
def test_bond_force_restoring(): assert of.bond_force_scalar(2.5)==-100.0
def test_nonbonded_at_sigma(): assert of.nonbonded_energy(1.0)==0.0
def test_total_and_step():
    pos=[0.,0.,0., 1.5,0.,0.]; e=of.total_energy(pos,[(0,1)]); assert e==0.0
    p,v=of.verlet_step([0.,0.,0., 2.5,0.,0.],[0.,0.,0., 0.,0.,0.],[1.0,1.0],[(0,1)],0.01)
    assert p[0]>0.0 and p[3]<2.5
