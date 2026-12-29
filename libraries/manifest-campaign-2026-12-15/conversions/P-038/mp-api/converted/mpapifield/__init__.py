import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""mp-api documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — query quantities and every
material record's carried quantities stand resident in a
ResidentArray, and every deciding computation (filter judgements,
summary quantities) is made over the resident readback alone;
SIL-12 scalar values — each carried quantity is read back through
its WaveScalar classical limit; SIL-10 serialisation / hash — the
query fingerprint is the digest of the deterministic bytes built
over the resident readback alone: every fingerprint-bound value —
numeric, string, boolean, none, sequence and mapping — is seated in
the field form first and the bytes are built over those readbacks
alone; SIL-09 network / host I/O — the outside Materials Project
database endpoint stands as a guest contract, named in the record,
never claimed converted; the records exercised here are
incoming/test-side data, named in those terms, seated in the field
form on intake as field-addressed NanoMaterialDB records carrying
provenance (their query fingerprint).
"""
from sil07_value_arrays import ResidentArray
from sil10_serialization_hash import digest, deterministic_bytes
from sil12_scalar_values import WaveScalar

def _w(x): return float(WaveScalar(float(x)).classical)

def _seat_string(text):
    store = ResidentArray([float(b) for b in text.encode("utf-8")])
    readback = store.to_list()
    return bytes(int(round(_w(b))) for b in readback).decode("utf-8")

def _seat_value(value):
    if isinstance(value, bool):
        readback = ResidentArray([1.0 if value else -1.0]).to_list()
        return {"t": "bool", "v": _w(readback[0]) > 0.0}
    if isinstance(value, (int, float)):
        readback = ResidentArray([float(value)]).to_list()
        return {"t": "num", "v": _w(readback[0])}
    if isinstance(value, str):
        return {"t": "str", "v": _seat_string(value)}
    if value is None:
        readback = ResidentArray([1.0]).to_list()
        return {"t": "none", "v": _w(readback[0])}
    if isinstance(value, dict):
        entries = []
        for k in value:
            entries.append([_seat_string(str(k)), _seat_value(value[k])])
        entries.sort(key=lambda e: e[0])
        count = _w(ResidentArray([float(len(entries))]).to_list()[0])
        return {"t": "map", "n": int(count), "entries": entries}
    if isinstance(value, (list, tuple)):
        items = [_seat_value(v) for v in value]
        count = _w(ResidentArray([float(len(items))]).to_list()[0])
        return {"t": "seq", "n": int(count), "items": items}
    return {"t": "str", "v": _seat_string(repr(value))}

def _seat_query(query):
    return _seat_value(dict(query))

def build_query(formula=None, band_gap_min=None, band_gap_max=None,
                max_energy_above_hull=None, elements=None):
    q = {}
    if formula is not None: q["formula"] = _seat_string(str(formula))
    if band_gap_min is not None: q["band_gap_min"] = _w(ResidentArray([float(band_gap_min)]).to_list()[0])
    if band_gap_max is not None: q["band_gap_max"] = _w(ResidentArray([float(band_gap_max)]).to_list()[0])
    if max_energy_above_hull is not None: q["max_energy_above_hull"] = _w(ResidentArray([float(max_energy_above_hull)]).to_list()[0])
    if elements is not None: q["elements"] = sorted(_seat_string(str(e)) for e in elements)
    return q

def query_fingerprint(query):
    payload = deterministic_bytes(_seat_query(query))
    return digest(payload)

_FIELDS = ("material_id", "formula", "band_gap", "energy_above_hull", "density", "volume", "nsites")
_NUMERIC = ("band_gap", "energy_above_hull", "density", "volume")

def make_record(material_id, formula, band_gap, energy_above_hull, density, volume, nsites):
    mid = _seat_string(str(material_id)); form = _seat_string(str(formula))
    nums = ResidentArray([float(band_gap), float(energy_above_hull), float(density), float(volume)]).to_list()
    ns = int(_w(ResidentArray([float(nsites)]).to_list()[0]))
    return {"material_id": mid, "formula": form,
            "band_gap": _w(nums[0]), "energy_above_hull": _w(nums[1]),
            "density": _w(nums[2]), "volume": _w(nums[3]), "nsites": ns}

SAMPLE_RECORDS = [
    make_record("mp-1", "Fe2O3", 2.1, 0.01, 5.24, 305.0, 30),
    make_record("mp-2", "FeO", 0.0, 0.05, 5.7, 82.0, 8),
    make_record("mp-3", "SiO2", 5.5, 0.0, 2.65, 113.0, 9),
    make_record("mp-4", "Fe2O3", 1.9, 0.12, 5.1, 298.0, 30),
    make_record("mp-5", "TiO2", 3.0, 0.02, 4.23, 62.0, 6),
]

def _elements_of(formula):
    import re
    seated = _seat_string(formula)
    return set(re.findall(r"[A-Z][a-z]?", seated))

def _record_row(r):
    """Seat one record's carried quantities resident; return readbacks."""
    nums = ResidentArray([float(r[f]) for f in _NUMERIC]).to_list()
    return {"material_id": _seat_string(str(r["material_id"])), "formula": _seat_string(str(r["formula"])),
            "band_gap": _w(nums[0]), "energy_above_hull": _w(nums[1]),
            "density": _w(nums[2]), "volume": _w(nums[3]),
            "nsites": int(_w(ResidentArray([float(r["nsites"])]).to_list()[0]))}

def filter_records(records, query):
    q = _seat_value(dict(query))
    # Rebuild the deciding query quantities from the seated readback alone.
    qd = {}
    if q["t"] == "map":
        for k, v in q["entries"]:
            if v["t"] == "num": qd[k] = v["v"]
            elif v["t"] == "str": qd[k] = v["v"]
            elif v["t"] == "seq": qd[k] = [i["v"] for i in v["items"]]
    out = []
    for r in records:
        rb = _record_row(r)
        if "formula" in qd and rb["formula"] != qd["formula"]: continue
        if "band_gap_min" in qd and rb["band_gap"] < qd["band_gap_min"]: continue
        if "band_gap_max" in qd and rb["band_gap"] > qd["band_gap_max"]: continue
        if "max_energy_above_hull" in qd and rb["energy_above_hull"] > qd["max_energy_above_hull"]: continue
        if "elements" in qd and not set(qd["elements"]).issubset(_elements_of(rb["formula"])): continue
        out.append(rb)
    return out

def summarize(records):
    rows = [_record_row(r) for r in records]
    n = int(_w(ResidentArray([float(len(rows))]).to_list()[0]))
    if n == 0:
        return {"count": 0, "mean_band_gap": 0.0, "min_energy_above_hull": 0.0, "max_density": 0.0}
    gaps = ResidentArray([r["band_gap"] for r in rows]).to_list()
    hulls = ResidentArray([r["energy_above_hull"] for r in rows]).to_list()
    dens = ResidentArray([r["density"] for r in rows]).to_list()
    return {"count": n,
            "mean_band_gap": _w(sum(_w(g) for g in gaps) / n),
            "min_energy_above_hull": _w(min(_w(h) for h in hulls)),
            "max_density": _w(max(_w(d) for d in dens))}
