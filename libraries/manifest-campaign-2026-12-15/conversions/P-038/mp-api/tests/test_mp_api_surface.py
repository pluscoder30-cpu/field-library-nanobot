import mpapifield as mf

def test_query_fingerprint_deterministic_and_sensitive():
    q1 = mf.build_query(formula="Fe2O3", band_gap_min=1.0)
    q2 = mf.build_query(formula="Fe2O3", band_gap_min=1.0)
    q3 = mf.build_query(formula="Fe2O3", band_gap_min=2.0)
    assert mf.query_fingerprint(q1) == mf.query_fingerprint(q2)
    assert mf.query_fingerprint(q1) != mf.query_fingerprint(q3)
    assert len(mf.query_fingerprint(q1)) == 64

def test_filter_by_formula():
    out = mf.filter_records(mf.SAMPLE_RECORDS, mf.build_query(formula="Fe2O3"))
    assert [r["material_id"] for r in out] == ["mp-1", "mp-4"]

def test_filter_by_band_gap_and_hull():
    q = mf.build_query(band_gap_min=1.0, band_gap_max=3.0, max_energy_above_hull=0.05)
    out = mf.filter_records(mf.SAMPLE_RECORDS, q)
    assert [r["material_id"] for r in out] == ["mp-1", "mp-5"]

def test_filter_by_elements():
    out = mf.filter_records(mf.SAMPLE_RECORDS, mf.build_query(elements=["Si", "O"]))
    assert [r["material_id"] for r in out] == ["mp-3"]

def test_summarize_and_record_roundtrip():
    rec = mf.make_record("mp-9", "ZnO", 3.3, 0.03, 5.61, 47.0, 4)
    assert rec == {"material_id": "mp-9", "formula": "ZnO", "band_gap": 3.3,
                   "energy_above_hull": 0.03, "density": 5.61, "volume": 47.0, "nsites": 4}
    s = mf.summarize(mf.SAMPLE_RECORDS)
    assert s["count"] == 5
    assert abs(s["mean_band_gap"] - (2.1 + 0.0 + 5.5 + 1.9 + 3.0) / 5) < 1e-12
    assert s["min_energy_above_hull"] == 0.0
    assert s["max_density"] == 5.7
    assert mf.summarize([]) == {"count": 0, "mean_band_gap": 0.0, "min_energy_above_hull": 0.0, "max_density": 0.0}
