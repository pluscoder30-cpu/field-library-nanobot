import matminerfield as mf

def test_parse_fractions():
    fr = mf.parse_composition("Fe2O3")
    assert abs(fr["Fe"] - 0.4) < 1e-12 and abs(fr["O"] - 0.6) < 1e-12
    assert abs(sum(fr.values()) - 1.0) < 1e-12

def test_formula_mass():
    assert abs(mf.formula_mass("H2O") - (2 * 1.008 + 15.999)) < 1e-9
    assert abs(mf.formula_mass("Fe2O3") - (2 * 55.845 + 3 * 15.999)) < 1e-9

def test_featurize_oxide():
    f = mf.featurize("Fe2O3")
    assert f["n_elements"] == 2.0 and f["is_oxide"] == 1.0
    assert abs(f["oxygen_fraction"] - 0.6) < 1e-12
    assert abs(f["mean_atomic_number"] - (0.4 * 26 + 0.6 * 8)) < 1e-9

def test_featurize_non_oxide():
    f = mf.featurize("Si")
    assert f["is_oxide"] == 0.0 and f["n_elements"] == 1.0
    assert abs(f["mean_electronegativity"] - 1.90) < 1e-12

def test_unknown_element_raises():
    try:
        mf.parse_composition("Xx2")
    except ValueError:
        return
    raise AssertionError("expected ValueError")
