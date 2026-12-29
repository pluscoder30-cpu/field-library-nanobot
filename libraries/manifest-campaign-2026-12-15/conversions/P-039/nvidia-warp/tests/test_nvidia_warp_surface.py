import warpfield as wf, math
def test_saxpy(): assert wf.saxpy(2.0,[1.,2.,3.],[10.,10.,10.])==[12.0,14.0,16.0]
def test_dot(): assert wf.dot([1.,2.,3.],[4.,5.,6.])==32.0
def test_add(): assert wf.add([1.,-1.],[2.,2.])==[3.0,1.0]
def test_mul(): assert wf.mul([2.,3.],[4.,0.5])==[8.0,1.5]
def test_norm(): assert abs(wf.norm([3.,4.])-5.0)<1e-12
