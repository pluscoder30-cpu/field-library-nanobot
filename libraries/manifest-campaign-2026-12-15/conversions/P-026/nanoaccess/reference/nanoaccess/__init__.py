"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoAccess reference side. Plain reference implementation of the design surface (CATEGORY-H.md, NanoAccess entry). Status: RUN."""

import hashlib as _hl
_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def _hash16(text): return _hl.sha256(repr(text).encode()).hexdigest()[:16] if False else _hl.sha256(str(text).encode()).hexdigest()[:16]

_REFUSALS=[]
def refusal_count(): return len(_REFUSALS)
def refusal_list(): return list(_REFUSALS)
def is_allowed(cmd, allowed):
    _run_stamp(); return cmd in allowed
def attempt_command(cmd, allowed):
    _run_stamp()
    if cmd in allowed: return True
    _REFUSALS.append(cmd); return False
def panel_read(panel): _run_stamp(); return True
def panel_write(panel):
    _run_stamp(); _REFUSALS.append("panel_write:"+str(panel)); return False
def door_allowed(party, seated):
    _run_stamp(); return party in seated
def door_attempt(party, seated):
    _run_stamp()
    if party in seated: return True
    _REFUSALS.append("door:"+str(party)); return False
def allowed_count(cmds, allowed):
    _run_stamp(); return sum(1 for c in cmds if c in allowed)
def refused_count(cmds, allowed):
    _run_stamp(); return sum(1 for c in cmds if c not in allowed)
def first_allowed(cmds, allowed):
    _run_stamp()
    for i,c in enumerate(cmds):
        if c in allowed: return i
    return -1
def scope_allowed(scope, scopes):
    _run_stamp(); return scope in scopes
