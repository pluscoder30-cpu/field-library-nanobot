import braxfield as bf
def test_step_free():
    p,v=bf.step([0.,0.,0.],[1.,0.,0.],[0.,0.,0.],[1.0],0.5)
    assert p==[0.5,0.0,0.0] and v==[1.0,0.0,0.0]
def test_step_force():
    p,v=bf.step([0.,0.,0.],[0.,0.,0.],[2.,0.,0.],[1.0],1.0)
    assert v==[2.0,0.0,0.0] and p==[2.0,0.0,0.0]
def test_kinetic_energy():
    assert bf.kinetic_energy([3.,4.,0.],[2.0])==25.0
def test_momentum():
    assert bf.momentum([1.,2.,3., -1.,0.,1.],[1.0,2.0])==[-1.0,2.0,5.0]
def test_gravity_step():
    p,v=bf.gravity_step([0.,0.,10.],[0.,0.,0.],[1.0],1.0)
    assert abs(v[2]+9.81)<1e-9 and abs(p[2]-(10.0-9.81))<1e-9
