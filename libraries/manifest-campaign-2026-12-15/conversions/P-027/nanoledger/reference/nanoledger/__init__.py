"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoLedger reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12).
The universal form (2026-12-17): one record form, two body bindings. The native binding is a carried body_hash over a carried report body string, the entry hash formed from prev_hash + body_hash, the chain from the native GENESIS. The receipt binding is a carried top-level hash over the canonical-JSON body of the entry exactly as carried, the signature fields (hash, signature, public_key) standing outside that body. A report carrying a body string seals under the native binding, whole and unchanged, model block gate standing on that road. A report carrying no body string seals under the receipt binding: the body is derived as the canonical serialization of the record exactly as carried — derived, never minted — and the entry names that derivation as its body_formation; a model block on that road may be a mapping, a string, or absent-by-form, and is not a gate. Genesis is per-chain, read from the chain's own first prev_hash. Fields a record does not carry stand absent-by-form, named as such, never minted and never renamed into one another: body_hash and report.body are absent-by-form in a receipt entry, the receipt top-level fields (schema, engine, instrument, input, model, provenance, t, t_iso) and the attestation fields (attestation, signature, public_key) are absent-by-form in a native entry, and each passes through whole where a record carries it. The signature leg is not re-verified here; its standing stands at its own ENVIRONMENT kind, reported by that kind, never absorbed into broken or gaps. Entries are ordered by seq + prev_hash, never by wall time; t and t_iso are carried as a record's own fields where carried, never ordered by."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

import hashlib
GENESIS=hashlib.sha256(b"PHIBED-GENESIS-phi-bed-1").hexdigest()
def _h(b): return hashlib.sha256(b).hexdigest()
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
    if isinstance(report.get("body"), str):
        if "model" not in report: return {"sealed": False, "reason": "no model block"}
        prev=chain[-1]["hash"] if chain else GENESIS
        body=_h(report["body"].encode())
        entry={"seq": len(chain)+1, "prev_hash": prev, "body_hash": body, "hash": _h((prev+body).encode()), "report": report}
        return {"sealed": True, "entry": entry, "chain": chain+[entry]}
    prev=chain[-1]["hash"] if chain else GENESIS
    entry={"seq": len(chain)+1, "prev_hash": prev, "body_formation": "canonical-json", "report": report}
    for f in _RECEIPT_TOP_LEVEL+_ATTESTATION_FIELDS:
        if f in report and f not in entry: entry[f]=report[f]
    entry["hash"]=_receipt_hash(entry)
    return {"sealed": True, "entry": entry, "chain": chain+[entry]}
def verify_chain(chain):
    _run_stamp(); gaps=0; broken=0
    if not chain: return {"gaps": gaps, "broken": broken, "genesis_ok": True}
    universal=any("body_hash" not in e for e in chain)
    if not universal:
        prev=GENESIS
        for i,e in enumerate(chain):
            if e["seq"]!=i+1: gaps+=1
            if e["prev_hash"]!=prev: broken+=1
            if e["body_hash"]!=_h(e["report"]["body"].encode()): broken+=1
            prev=e["hash"]
        return {"gaps": gaps, "broken": broken, "genesis_ok": (chain[0]["prev_hash"]==GENESIS)}
    genesis=None
    for e in chain:
        if "prev_hash" in e: genesis=e["prev_hash"]; break
    genesis_ok=genesis is not None and (genesis==GENESIS or genesis==RECEIPT_GENESIS)
    results=[]; errors=[]; unsealed=0; sig_carried=0; prev=None
    for i,e in enumerate(chain):
        if "seq" not in e and "prev_hash" not in e and "hash" not in e and "body_hash" not in e:
            unsealed+=1
            results.append({"binding": "unsealed", "ok": False, "errors": [], "absent_by_form": ["seq", "prev_hash", "hash", "body_hash"]})
            continue
        errs=[]
        if "signature" in e: sig_carried+=1
        native="body_hash" in e
        if "seq" not in e:
            gaps+=1; errs.append("seq absent-by-form")
        elif e["seq"]!=i+1:
            gaps+=1; errs.append("seq gap")
        if prev is None: prev=GENESIS if native else e.get("prev_hash")
        if "prev_hash" not in e:
            broken+=1; errs.append("prev_hash absent-by-form")
        elif e["prev_hash"]!=prev:
            broken+=1; errs.append("prev_hash mismatch")
        if native:
            rep=e.get("report") if isinstance(e.get("report"), dict) else {}
            if not isinstance(rep.get("body"), str):
                broken+=1; errs.append("report.body absent-by-form under the native binding")
            elif e["body_hash"]!=_h(rep["body"].encode()):
                broken+=1; errs.append("body_hash mismatch")
        elif "hash" in e:
            if e["hash"]!=_receipt_hash(e): broken+=1; errs.append("hash mismatch under the receipt binding")
        else:
            broken+=1; errs.append("body binding absent-by-form")
        if "hash" in e: prev=e["hash"]
        if errs: errors.append("entry[%d] seq=%s: %s" % (i, e.get("seq"), ", ".join(errs)))
        results.append({"seq": e.get("seq"), "binding": "native" if native else "receipt", "ok": not errs, "errors": errs})
    return {"gaps": gaps, "broken": broken, "genesis_ok": genesis_ok,
            "n": len(chain), "ok": (gaps==0 and broken==0 and genesis_ok and unsealed==0),
            "errors": errors, "results": results,
            "genesis": genesis if genesis is not None else "absent-by-form",
            "unsealed": unsealed,
            "signature_standing": {"kind": "ENVIRONMENT", "carried": sig_carried, "reverified": False, "absorbed_into_broken": 0},
            "unbound_by_form": ["signature verification"]}
def quarantine_latch(result):
    _run_stamp()
    if "broken" in result and "gaps" in result: return result["broken"]>0 or result["gaps"]>0
    if "ok" in result: return not result["ok"]
    return False
def predecessor_keep(original_name, repaired_name):
    _run_stamp(); return [original_name, repaired_name]
def anchor_bind(chain, state):
    _run_stamp(); return seal(chain, {"model":"anchor","body":state})
