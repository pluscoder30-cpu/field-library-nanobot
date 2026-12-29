
import json, torchfield as m
def T(rows): return m.Tensor.from_rows(rows)
a = T([[1.0, 2.0], [3.0, 4.0]]); b = T([[5.0, 6.0], [7.0, 8.0]])
out = {"matmul": a.matmul(b).to_rows(), "relu": T([[1.0, -2.0]]).relu().to_rows(),
       "softmax": T([[1.0, 2.0], [0.5, 0.5]]).softmax_rows().to_rows(),
       "sum": a.sum_all(), "mean": a.mean_all(),
       "linear": m.linear(T([[1.0, 0.0]]), T([[2.0, 0.0], [0.0, 3.0]]), [0.5, -0.5]).to_rows(),
       "mse": m.mse_loss(T([[1.0, 2.0]]), T([[1.0, 4.0]]))}
print(json.dumps(out, sort_keys=True))
