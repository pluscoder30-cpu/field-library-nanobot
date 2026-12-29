import simpleitkfield as sf
IMG=[0.,10.,20.,30., 40.,50.,60.,70., 80.,90.,100.,110.]
def test_mean(): assert sf.mean_intensity(IMG)==55.0
def test_threshold(): assert sf.threshold(IMG,50)==[0.0]*5+[1.0]*7
def test_dice_identical():
    m=sf.threshold(IMG,50); assert sf.dice(m,m)==1.0
def test_dice_disjoint(): assert sf.dice([1.,0.],[0.,1.])==0.0
def test_centroid_and_translate():
    m=[0.,0.,0.,0., 0.,1.,1.,0., 0.,1.,1.,0., 0.,0.,0.,0.]
    c=sf.mask_centroid(m,4,4); assert c==[1.5,1.5]
    t=sf.translate([1.,0.,0.,0.],2,2,1,1); assert t==[0.0,0.0,0.0,1.0]
