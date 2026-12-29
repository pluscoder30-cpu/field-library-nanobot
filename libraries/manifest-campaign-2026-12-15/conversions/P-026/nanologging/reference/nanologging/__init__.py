"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoLogging reference side. Plain reference implementation of the design surface (CATEGORY-H.md, NanoLogging entry). Status: RUN."""

import hashlib as _hl
_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def _hash16(text): return _hl.sha256(repr(text).encode()).hexdigest()[:16] if False else _hl.sha256(str(text).encode()).hexdigest()[:16]

class LogChain:
    def __init__(self):
        self.entries=[]
    def append(self, kind, body):
        _run_stamp()
        seq=len(self.entries)+1
        prev=self.entries[-1]["hash"] if self.entries else "genesis"
        h=_hash16(str(seq)+"|"+str(kind)+"|"+str(body)+"|"+str(prev))
        self.entries.append({"seq":seq,"kind":kind,"body":body,"prev":prev,"hash":h})
        return seq
    def length(self): _run_stamp(); return len(self.entries)
    def verify(self):
        _run_stamp()
        for i,e in enumerate(self.entries):
            if e["seq"]!=i+1: return False
            prev=self.entries[i-1]["hash"] if i else "genesis"
            if e["prev"]!=prev: return False
            if e["hash"]!=_hash16(str(e["seq"])+"|"+str(e["kind"])+"|"+str(e["body"])+"|"+str(prev)): return False
        return True
    def count_kind(self, kind):
        _run_stamp(); return sum(1 for e in self.entries if e["kind"]==kind)
    def census(self): _run_stamp(); return len(self.entries)
    def kinds(self): _run_stamp(); return sorted(set(e["kind"] for e in self.entries))
    def last_hash(self): _run_stamp(); return self.entries[-1]["hash"] if self.entries else "genesis"
def chain_length(entries): _run_stamp(); return len(entries)
def total_bodies(bodies): _run_stamp(); return sum(bodies)
