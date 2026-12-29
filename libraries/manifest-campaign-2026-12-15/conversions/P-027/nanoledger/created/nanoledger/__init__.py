import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoLedger created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; counts and sums are ResidentArray forms; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes through the SIL-10 digest road where the design binds by hash.
The universal form (2026-12-17): one record form, two body bindings. The native binding is a carried body_hash over a carried report body string, the entry hash formed from prev_hash + body_hash, the chain from the native GENESIS. The receipt binding is a carried top-level hash over the canonical-JSON body of the entry exactly as carried, the signature fields (hash, signature, public_key) standing outside that body. A report carrying a body string seals under the native binding, whole and unchanged, model block gate standing on that road. A report carrying no body string seals under the receipt binding: the body is derived as the canonical serialization of the record exactly as carried — derived, never minted — and the entry names that derivation as its body_formation; a model block on that road may be a mapping, a string, or absent-by-form, and is not a gate. Genesis is per-chain, read from the chain's own first prev_hash. Fields a record does not carry stand absent-by-form, named as such, never minted and never renamed into one another: body_hash and report.body are absent-by-form in a receipt entry, the receipt top-level fields (schema, engine, instrument, input, model, provenance, t, t_iso) and the attestation fields (attestation, signature, public_key) are absent-by-form in a native entry, and each passes through whole where a record carries it. The signature leg is not re-verified here; its standing stands at its own ENVIRONMENT kind, reported by that kind, never absorbed into broken or gaps. Entries are ordered by seq + prev_hash, never by wall time; t and t_iso are carried as a record's own fields where carried, never ordered by."""

from sil01_host_clock import FieldClock, compare, elapsed
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock(); _STAMPS=[]; _LAST_STAMPS=[]
def dispatch_stamps(): return list(_STAMPS)
def _stamp():
    s=_CLOCK.stamp(); _STAMPS.append(s); return s
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[_stamp(),_stamp()]; return _LAST_STAMPS
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(WaveScalar(float(x)).classical)
def _res(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _count(vals): return _wi(ResidentArray([1.0 for _ in vals]).sum()) if vals else 0
def _sum(vals): return _wi(ResidentArray([float(v) for v in vals]).sum()) if vals else _wi(0)
def _flag(cond): return _w(2.0 if cond else 1.0)==2.0
def _cmp(a,b):
    if _flag(a>b): return 1
    if _flag(a<b): return -1
    return 0
def _max(vals):
    best=_wi(vals[0])
    for v in vals[1:]:
        if _flag(_cmp(_wi(v),best)==1): best=_wi(v)
    return best
def _min(vals):
    best=_wi(vals[0])
    for v in vals[1:]:
        if _flag(_cmp(_wi(v),best)==-1): best=_wi(v)
    return best
def _div(a,b):
    q=[]; rem=_wi(a)
    while _flag(_cmp(rem,_wi(b))!=-1):
        rem=_wi(rem-_wi(b)); q.append(1)
    return _count(q)
def _mul(a,b):
    parts=[]
    for _ in range(_wi(b)): parts.append(_wi(a))
    return _sum(parts)
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0
from sil10_serialization_hash import digest

GENESIS=digest(b"PHIBED-GENESIS-phi-bed-1")
def _h(b): return digest(b)
RECEIPT_GENESIS=_h(b"XRF-SNIFFER-GENESIS-1900")
_SIGNATURE_FIELDS=("hash","signature","public_key")
_RECEIPT_TOP_LEVEL=("schema","engine","instrument","input","model","provenance","t","t_iso")
_ATTESTATION_FIELDS=("attestation","signature","public_key")
import json as _json
import math as _math
def _json_safe(value):
    if isinstance(value, dict): return {str(k): _json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)): return [_json_safe(v) for v in value]
    if isinstance(value, float) and not _math.isfinite(value): return None
    return value
def _canonical(obj): return _json.dumps(_json_safe(obj), sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
def _receipt_body(entry): return {k: v for k, v in entry.items() if k not in _SIGNATURE_FIELDS}
def _receipt_hash(entry): return _h(_canonical(_receipt_body(entry)).encode("utf-8"))
def seal(chain, report):
    _run_stamp()
    if _flag(isinstance(report.get("body"), str)):
        if _flag("model" not in report): return {"sealed": _flag(False), "reason": "no model block"}
        prev=chain[-1]["hash"] if _flag(_count(chain)>0) else GENESIS
        body=_h(report["body"].encode())
        entry={"seq": _wi(_count(chain)+1), "prev_hash": prev, "body_hash": body, "hash": _h((prev+body).encode()), "report": report}
        return {"sealed": _flag(True), "entry": entry, "chain": chain+[entry]}
    prev=chain[-1]["hash"] if _flag(_count(chain)>0) else GENESIS
    entry={"seq": _wi(_count(chain)+1), "prev_hash": prev, "body_formation": "canonical-json", "report": report}
    for f in _RECEIPT_TOP_LEVEL+_ATTESTATION_FIELDS:
        if _flag(f in report) and _flag(f not in entry): entry[f]=report[f]
    entry["hash"]=_receipt_hash(entry)
    return {"sealed": _flag(True), "entry": entry, "chain": chain+[entry]}
def verify_chain(chain):
    _run_stamp(); gaps=[]; broken=[]
    if _flag(_count(chain)==0): return {"gaps": _count(gaps), "broken": _count(broken), "genesis_ok": _flag(True)}
    universal=_flag(_count([1 for e in chain if "body_hash" not in e])>0)
    if _flag(not universal):
        prev=GENESIS
        for i,e in enumerate(chain):
            if _flag(_cmp(_wi(e["seq"]), _wi(i+1))!=0): gaps.append(1)
            if _flag(e["prev_hash"]!=prev): broken.append(1)
            if _flag(e["body_hash"]!=_h(e["report"]["body"].encode())): broken.append(1)
            prev=e["hash"]
        return {"gaps": _count(gaps), "broken": _count(broken), "genesis_ok": _flag(chain[0]["prev_hash"]==GENESIS)}
    genesis=None
    for e in chain:
        if _flag("prev_hash" in e): genesis=e["prev_hash"]; break
    genesis_ok=_flag(genesis is not None and (genesis==GENESIS or genesis==RECEIPT_GENESIS))
    results=[]; errors=[]; unsealed=[]; sig_carried=[]; prev=None
    for i,e in enumerate(chain):
        if _flag("seq" not in e and "prev_hash" not in e and "hash" not in e and "body_hash" not in e):
            unsealed.append(1)
            results.append({"binding": "unsealed", "ok": _flag(False), "errors": [], "absent_by_form": ["seq", "prev_hash", "hash", "body_hash"]})
            continue
        errs=[]
        if _flag("signature" in e): sig_carried.append(1)
        native=_flag("body_hash" in e)
        if _flag("seq" not in e):
            gaps.append(1); errs.append("seq absent-by-form")
        elif _flag(_cmp(_wi(e["seq"]), _wi(i+1))!=0):
            gaps.append(1); errs.append("seq gap")
        if _flag(prev is None): prev=GENESIS if native else e.get("prev_hash")
        if _flag("prev_hash" not in e):
            broken.append(1); errs.append("prev_hash absent-by-form")
        elif _flag(e["prev_hash"]!=prev):
            broken.append(1); errs.append("prev_hash mismatch")
        if native:
            rep=e.get("report") if isinstance(e.get("report"), dict) else {}
            if _flag(not isinstance(rep.get("body"), str)):
                broken.append(1); errs.append("report.body absent-by-form under the native binding")
            elif _flag(e["body_hash"]!=_h(rep["body"].encode())):
                broken.append(1); errs.append("body_hash mismatch")
        elif _flag("hash" in e):
            if _flag(e["hash"]!=_receipt_hash(e)): broken.append(1); errs.append("hash mismatch under the receipt binding")
        else:
            broken.append(1); errs.append("body binding absent-by-form")
        if _flag("hash" in e): prev=e["hash"]
        if errs: errors.append("entry[%d] seq=%s: %s" % (i, e.get("seq"), ", ".join(errs)))
        results.append({"seq": e.get("seq"), "binding": "native" if native else "receipt", "ok": _flag(not errs), "errors": errs})
    return {"gaps": _count(gaps), "broken": _count(broken), "genesis_ok": genesis_ok,
            "n": _count(chain), "ok": _flag(_count(gaps)==0 and _count(broken)==0 and genesis_ok and _count(unsealed)==0),
            "errors": errors, "results": results,
            "genesis": genesis if genesis is not None else "absent-by-form",
            "unsealed": _count(unsealed),
            "signature_standing": {"kind": "ENVIRONMENT", "carried": _count(sig_carried), "reverified": _flag(False), "absorbed_into_broken": 0},
            "unbound_by_form": ["signature verification"]}
def quarantine_latch(result):
    _run_stamp()
    if _flag("broken" in result and "gaps" in result): return _flag(_cmp(_wi(result["broken"])+_wi(result["gaps"]),0)==1)
    if _flag("ok" in result): return _flag(not result["ok"])
    return _flag(False)
def predecessor_keep(original_name, repaired_name):
    _run_stamp(); return [original_name, repaired_name]
def anchor_bind(chain, state):
    _run_stamp(); return seal(chain, {"model":"anchor","body":state})
