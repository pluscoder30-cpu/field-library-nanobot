
import math, torchfield as m
def T(rows): return m.Tensor.from_rows(rows)
def test_matmul():
    y = T([[1.0, 2.0], [3.0, 4.0]]).matmul(T([[5.0, 6.0], [7.0, 8.0]]))
    assert y.to_rows() == [[19.0, 22.0], [43.0, 50.0]]
def test_elementwise_and_relu():
    a = T([[1.0, -2.0], [3.0, -4.0]])
    assert a.add(a).to_rows() == [[2.0, -4.0], [6.0, -8.0]]
    assert a.mul(a).to_rows() == [[1.0, 4.0], [9.0, 16.0]]
    assert a.relu().to_rows() == [[1.0, 0.0], [3.0, 0.0]]
def test_transpose_and_reductions():
    a = T([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    assert a.transpose().to_rows() == [[1.0, 4.0], [2.0, 5.0], [3.0, 6.0]]
    assert a.sum_all() == 21.0 and a.mean_all() == 3.5
def test_softmax_rows():
    s = T([[1.0, 2.0], [0.5, 0.5]]).softmax_rows().to_rows()
    assert abs(sum(s[0]) - 1.0) < 1e-12 and abs(s[1][0] - 0.5) < 1e-12
    assert abs(s[0][1] - math.exp(2.0)/(math.exp(1.0) + math.exp(2.0))) < 1e-12
def test_linear_and_mse():
    y = m.linear(T([[1.0, 0.0], [0.0, 1.0]]), T([[2.0, 0.0], [0.0, 3.0]]), [0.5, -0.5])
    assert y.to_rows() == [[2.5, -0.5], [0.5, 2.5]]
    assert m.mse_loss(T([[1.0, 2.0]]), T([[1.0, 4.0]])) == 2.0
