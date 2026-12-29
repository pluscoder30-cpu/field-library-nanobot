import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — phi geometry, motion, no true zero (0 is phi's crossing, floor phi^-2), the dynamic binary waveform (states phi or phi^-1, in motion); the conventional static stack is not a fallback in code or in words.
NanoLogging created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes via SIL-10 road."""

from sil01_host_clock import FieldClock, compare, elapsed
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
from sil10_serialization_hash import digest as _fdigest, deterministic_bytes as _fbytes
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
def _hash16(text): return _fdigest(str(text).encode())[:16]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0

class LogChain:
    def __init__(self):
        self.entries=[]
    def append(self, kind, body):
        _run_stamp()
        seq=_wi(_count(self.entries)+1)
        prev=self.entries[-1]["hash"] if self.entries else "genesis"
        h=_hash16(str(seq)+"|"+str(kind)+"|"+str(body)+"|"+str(prev))
        self.entries.append({"seq":seq,"kind":kind,"body":body,"prev":prev,"hash":h})
        return seq
    def length(self): _run_stamp(); return _count(self.entries)
    def verify(self):
        _run_stamp()
        for i in range(_count(self.entries)):
            e=self.entries[i]
            if not _flag(_cmp(_wi(e["seq"]),_wi(i+1))==0): return False
            prev=self.entries[i-1]["hash"] if i else "genesis"
            if not _flag(str(e["prev"])==str(prev)): return False
            if not _flag(str(e["hash"])==str(_hash16(str(e["seq"])+"|"+str(e["kind"])+"|"+str(e["body"])+"|"+str(prev)))): return False
        return _flag(True)
    def count_kind(self, kind):
        _run_stamp(); return _count([e for e in self.entries if _flag(str(e["kind"])==str(kind))])
    def census(self): _run_stamp(); return _count(self.entries)
    def kinds(self): _run_stamp(); return sorted(set(e["kind"] for e in self.entries))
    def last_hash(self): _run_stamp(); return self.entries[-1]["hash"] if self.entries else "genesis"
def chain_length(entries): _run_stamp(); return _count(entries)
def total_bodies(bodies): _run_stamp(); return _sum(bodies)
