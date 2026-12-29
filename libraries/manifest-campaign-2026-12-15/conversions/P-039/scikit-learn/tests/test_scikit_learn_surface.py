import sklearnfield as m
def test_linear_exact():
    r = m.LinearRegression().fit([[0.0], [1.0], [2.0], [3.0]], [1.0, 3.0, 5.0, 7.0])
    assert abs(r.intercept_ - 1.0) < 1e-9 and abs(r.coef_[0] - 2.0) < 1e-9
    assert abs(m.r2_score([1.0, 3.0, 5.0, 7.0], r.predict([[0.0], [1.0], [2.0], [3.0]])) - 1.0) < 1e-9
def test_predict():
    r = m.LinearRegression().fit([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0]], [1.0, 2.0, 3.0, 4.0])
    assert abs(r.predict([[2.0, 2.0]])[0] - 7.0) < 1e-9
def test_accuracy():
    assert m.accuracy_score([1, 0, 1, 1], [1, 0, 0, 1]) == 0.75
def test_kmeans():
    km = m.KMeans(2).fit([[0.0], [0.5], [10.0], [10.5]])
    assert km.labels_[0] == km.labels_[1] and km.labels_[2] == km.labels_[3] and km.labels_[0] != km.labels_[2]
def test_r2_imperfect():
    assert m.r2_score([1.0, 2.0, 3.0], [1.0, 2.0, 2.0]) < 1.0
