import naparifield as nf
IMG=[0.,1.,2.,3., 4.,5.,6.,7.]
def test_mean(): assert nf.mean_intensity(IMG)==3.5
def test_contrast(): assert nf.contrast(IMG)==7.0
def test_max_projection(): assert nf.max_projection(IMG,2,4)==[4.0,5.0,6.0,7.0]
def test_mean_projection(): assert nf.mean_projection(IMG,2,4)==[2.0,3.0,4.0,5.0]
def test_blend(): assert nf.blend([0.,10.],[10.,0.],0.5)==[5.0,5.0]
