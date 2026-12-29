import mujocofield as mf
def test_actuator_force():
    assert mf.actuator_force(2.0) == 20.0 and mf.actuator_force(-1.5, gain=4.0) == -6.0
def test_actuator_forces_pairs():
    assert mf.actuator_forces([1.0, 2.0, 3.0], [10.0, 5.0, 2.0]) == [10.0, 10.0, 6.0]
def test_contact_floor():
    assert abs(mf.contact_force(0.0) - 100.0 * mf.PHI_INV2) < 1e-9
    assert mf.contact_force(1.0) == 100.0
    assert abs(mf.contact_forces([0.0, 0.5])[0] - 100.0 * mf.PHI_INV2) < 1e-9 and mf.contact_forces([0.0, 0.5])[1] == 50.0
def test_kinetic_energy():
    assert mf.kinetic_energy([3., 4., 0.], [2.0]) == 25.0
def test_joint_and_body_step():
    q, v = mf.joint_step(1.0, 0.0, 4.0, 2.0, 0.5)
    assert v == 1.0 and q == 1.5
    p, vv = mf.step([0., 0., 0.], [1., 0., 0.], [0., 0., 0.], [1.0], 0.5)
    assert p == [0.5, 0.0, 0.0] and vv == [1.0, 0.0, 0.0]
