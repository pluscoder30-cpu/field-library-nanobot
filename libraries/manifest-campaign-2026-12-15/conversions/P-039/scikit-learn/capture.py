import json, sklearnfield as m
r = m.LinearRegression().fit([[0.0], [1.0], [2.0], [3.0]], [1.0, 3.0, 5.0, 7.0])
km = m.KMeans(2).fit([[0.0], [0.5], [10.0], [10.5]])
out = {"coef": r.coef_, "intercept": r.intercept_, "pred": r.predict([[4.0]]), "centers": km.cluster_centers_, "labels": km.labels_, "acc": m.accuracy_score([1, 0, 1], [1, 0, 0])}
print(json.dumps(out, sort_keys=True))
