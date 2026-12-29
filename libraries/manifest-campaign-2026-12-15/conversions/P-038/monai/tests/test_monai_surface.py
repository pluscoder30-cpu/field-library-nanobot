import monaifield as mo

IMG = [[0.0, 1.0, 2.0], [3.0, 4.0, 5.0]]

def test_mean_std():
    im = mo.Image(IMG)
    assert abs(mo.mean(im) - 2.5) < 1e-12
    assert mo.std(im) > 1.7

def test_scale_intensity():
    im = mo.scale_intensity(mo.Image(IMG), 2.0)
    assert im.rows()[1][2] == 10.0 and abs(mo.mean(im) - 5.0) < 1e-12

def test_flip_and_rotate():
    im = mo.Image(IMG)
    assert mo.flip_horizontal(im).rows()[0] == [2.0, 1.0, 0.0]
    r = mo.rotate90(im)
    assert r.shape == (3, 2) and r.rows()[0] == [3.0, 0.0]

def test_threshold():
    im = mo.threshold(mo.Image(IMG), 3.0)
    assert im.rows() == [[0.0, 0.0, 0.0], [1.0, 1.0, 1.0]]

def test_dice():
    a = mo.Image([[1.0, 1.0], [0.0, 0.0]])
    b = mo.Image([[1.0, 0.0], [0.0, 0.0]])
    assert abs(mo.dice(a, b) - 2.0 / 3.0) < 1e-12
    assert mo.dice(a, a) == 1.0
