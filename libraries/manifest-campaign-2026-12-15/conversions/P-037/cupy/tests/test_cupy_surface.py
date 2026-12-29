import cupyfield as cp

def test_add_mul():
    a = cp.array([[1.0, 2.0], [3.0, 4.0]])
    assert a.add(10.0).to_list() == [[11.0, 12.0], [13.0, 14.0]]
    assert a.mul(a).to_list() == [[1.0, 4.0], [9.0, 16.0]]

def test_matmul():
    a = cp.array([[1.0, 2.0], [3.0, 4.0]])
    b = cp.array([[5.0, 6.0], [7.0, 8.0]])
    assert a.matmul(b).to_list() == [[19.0, 22.0], [43.0, 50.0]]

def test_transpose_reshape():
    a = cp.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    assert a.transpose().to_list() == [[1.0, 4.0], [2.0, 5.0], [3.0, 6.0]]
    assert a.reshape((3, 2)).to_list() == [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]

def test_reductions():
    a = cp.array([1.0, 2.0, 3.0, 4.0])
    assert a.sum() == 10.0 and a.mean() == 2.5 and a.max() == 4.0

def test_scalar_mul_and_shape():
    a = cp.array([[2.0, 4.0]])
    assert a.shape == (1, 2) and a.mul(0.5).to_list() == [[1.0, 2.0]]
