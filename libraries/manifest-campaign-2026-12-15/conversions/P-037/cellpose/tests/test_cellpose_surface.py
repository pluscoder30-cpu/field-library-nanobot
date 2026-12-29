IMG = [[0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
       [0.0, 9.0, 9.0, 0.0, 8.0, 0.0],
       [0.0, 9.0, 9.0, 0.0, 8.0, 0.0],
       [0.0, 0.0, 0.0, 0.0, 8.0, 0.0],
       [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]
import cellposefield as cp

def test_two_regions():
    labels, regions = cp.segment(IMG, 5.0)
    assert len(regions) == 2
    assert cp.region_areas(regions) == [4, 3]

def test_labels_match_regions():
    labels, regions = cp.segment(IMG, 5.0)
    assert labels[1][1] == 1 and labels[1][4] == 2 and labels[0][0] == 0

def test_centroids():
    _, regions = cp.segment(IMG, 5.0)
    assert regions[0]["centroid"] == (1.5, 1.5)
    assert abs(regions[1]["centroid"][0] - 2.0) < 1e-9
    assert abs(regions[1]["centroid"][1] - 4.0) < 1e-9

def test_diameter():
    _, regions = cp.segment(IMG, 5.0)
    assert abs(regions[0]["diameter"] - 2.256758334191025) < 1e-9

def test_threshold_above_all():
    labels, regions = cp.segment(IMG, 99.0)
    assert regions == [] and all(v == 0 for row in labels for v in row)

def test_diagonal_not_connected():
    img = [[9.0, 0.0], [0.0, 9.0]]
    _, regions = cp.segment(img, 5.0)
    assert len(regions) == 2
