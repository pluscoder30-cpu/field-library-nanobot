"""mp-api documented surface — upstream-semantics side (plain form).

Materials Project database access at the documented surface: a query
definition over summary criteria, a deterministic query fingerprint
(serialisation / hash leg), material records as returned by the
database, filtering of records by a query, and a summary over a
record set. Plain values throughout. The outside Materials Project
database endpoint is the upstream side's own service and stands
outside this surface as a guest contract; the records exercised here
are incoming/test-side data, named in those terms.
"""
import hashlib, json

def _canon(obj):
    return json.dumps(obj, sort_keys=True, default=repr).encode()

def build_query(formula=None, band_gap_min=None, band_gap_max=None,
                max_energy_above_hull=None, elements=None):
    q = {}
    if formula is not None: q["formula"] = str(formula)
    if band_gap_min is not None: q["band_gap_min"] = float(band_gap_min)
    if band_gap_max is not None: q["band_gap_max"] = float(band_gap_max)
    if max_energy_above_hull is not None: q["max_energy_above_hull"] = float(max_energy_above_hull)
    if elements is not None: q["elements"] = sorted(str(e) for e in elements)
    return q

def query_fingerprint(query):
    return hashlib.sha256(_canon(query)).hexdigest()

_FIELDS = ("material_id", "formula", "band_gap", "energy_above_hull", "density", "volume", "nsites")

def make_record(material_id, formula, band_gap, energy_above_hull, density, volume, nsites):
    return {"material_id": str(material_id), "formula": str(formula),
            "band_gap": float(band_gap), "energy_above_hull": float(energy_above_hull),
            "density": float(density), "volume": float(volume), "nsites": int(nsites)}

# Incoming/test-side data, named in those terms: sample material
# records in the shape the database returns, exercised on this desk.
SAMPLE_RECORDS = [
    make_record("mp-1", "Fe2O3", 2.1, 0.01, 5.24, 305.0, 30),
    make_record("mp-2", "FeO", 0.0, 0.05, 5.7, 82.0, 8),
    make_record("mp-3", "SiO2", 5.5, 0.0, 2.65, 113.0, 9),
    make_record("mp-4", "Fe2O3", 1.9, 0.12, 5.1, 298.0, 30),
    make_record("mp-5", "TiO2", 3.0, 0.02, 4.23, 62.0, 6),
]

def _elements_of(formula):
    import re
    return set(re.findall(r"[A-Z][a-z]?", formula))

def filter_records(records, query):
    out = []
    for r in records:
        if "formula" in query and r["formula"] != query["formula"]: continue
        if "band_gap_min" in query and r["band_gap"] < query["band_gap_min"]: continue
        if "band_gap_max" in query and r["band_gap"] > query["band_gap_max"]: continue
        if "max_energy_above_hull" in query and r["energy_above_hull"] > query["max_energy_above_hull"]: continue
        if "elements" in query and not set(query["elements"]).issubset(_elements_of(r["formula"])): continue
        out.append(dict(r))
    return out

def summarize(records):
    n = len(records)
    if n == 0:
        return {"count": 0, "mean_band_gap": 0.0, "min_energy_above_hull": 0.0, "max_density": 0.0}
    return {"count": n,
            "mean_band_gap": sum(r["band_gap"] for r in records) / n,
            "min_energy_above_hull": min(r["energy_above_hull"] for r in records),
            "max_density": max(r["density"] for r in records)}
