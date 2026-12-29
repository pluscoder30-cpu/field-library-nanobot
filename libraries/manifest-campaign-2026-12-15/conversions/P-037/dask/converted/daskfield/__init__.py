import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Dask core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the task graph's dependency
structure stands as rows in a ResidentArray (key index, dependency
index) in the holographic store, and the execution order is judged
from the resident readback; task values are computed through the
form — each operation's operands land in ResidentArrays, the
operation resolves in the form (ResidentArray add / mul, with
negation carried as a resident multiply by the waveform's other
state, -1), and the result is read back before it stands as a
value; computed values stand in a ResidentArray in graph order and
results are read back from it; partitioned sums — the input lands
resident, each partition's sum resolves in the form as the resident
store's own sum over its readback, and the partition sums stand as
a ResidentArray of partition rows; SIL-12 scalar values — numeric
task results and partition sums are carried as WaveScalars at
their readback; SIL-01 host clock — the scheduling judgement in
compute() stands on FieldClock readings: each task takes a field
stamp as it is scheduled, and compute() judges, by comparing those
FieldClock readings (never a side counter), that every dependency's
stamp precedes its dependent's stamp, raising if the order the
clock records is violated; SIL-09 network/host I/O — worker
processes and network endpoints a real deployment binds to stand
outside as guest contracts, named, never claimed converted.
Computation forms: holographic address space computation for the
graph, values and partitions; resonance-based computation for the
carried scalars; his physics computation for the scheduling stamps.
"""
from sil01_host_clock import FieldClock, compare as _clock_compare
from sil07_value_arrays import ResidentArray
from sil09_network_io import GuestContract, split_dependencies
from sil12_scalar_values import WaveScalar

GUEST_ENDPOINTS = split_dependencies(
    ["dask-graphs"], endpoints=[GuestContract("worker-process", "guest contract"),
                                GuestContract("scheduler-endpoint", "guest contract")])

def _w(x): return float(WaveScalar(float(x)).classical)

def _apply(op, args):
    """One task operation, resolved in the field form.

    The operands land in ResidentArrays; the operation resolves in
    the form (add / mul on the resident arrays, subtraction as
    addition of the resident negation, negation as a resident
    multiply by -1); the result is read back through the store and
    carried as a WaveScalar read-back."""
    a = ResidentArray([float(args[0])])
    if op == "neg":
        res = a.mul(ResidentArray([-1.0]))
    else:
        b = ResidentArray([float(args[1])])
        if op == "add": res = a.add(b)
        elif op == "mul": res = a.mul(b)
        elif op == "sub": res = a.add(b.mul(ResidentArray([-1.0])))
        else: raise ValueError("unknown task operation: %r" % (op,))
    return _w(res.to_list()[0])

def _deps(task, graph):
    out = []
    if isinstance(task, tuple):
        for a in task[1:]:
            if isinstance(a, str) and a in graph: out.append(a)
            elif isinstance(a, tuple): out += _deps(a, graph)
    return out

class _Graph:
    """Dependency rows resident (SIL-07); order judged from the readback."""
    def __init__(self, graph):
        self.keys = list(graph)
        self._idx = {k: i for i, k in enumerate(self.keys)}
        rows = []
        for k in self.keys:
            for d in _deps(graph[k], graph):
                rows.append((float(self._idx[k]), float(self._idx[d])))
        self._edges = ResidentArray([v for r in rows for v in r])
    def order(self):
        flat = self._edges.to_list()
        # Rows stand in (key insertion, dependency appearance) order;
        # the visiting order over the readback matches the
        # upstream-semantics depth-first order exactly.
        prereq = {i: [] for i in range(len(self.keys))}
        for i in range(0, len(flat), 2):
            a, b = int(flat[i]), int(flat[i + 1])
            if b not in prereq[a]: prereq[a].append(b)
        placed = set(); visiting = set(); done = []
        def visit(i):
            if i in placed: return
            if i in visiting: raise ValueError("cycle in task graph")
            visiting.add(i)
            for d in prereq[i]: visit(d)
            visiting.discard(i)
            placed.add(i); done.append(self.keys[i])
        for i in range(len(self.keys)): visit(i)
        return done

def order(graph):
    return _Graph(graph).order()

def _eval(task, values, graph):
    """Evaluate one task through the form: referenced values are the
    resident read-backs compute() seated, literals pass through _w,
    and every operation resolves in _apply's ResidentArrays."""
    if isinstance(task, tuple):
        args = []
        for a in task[1:]:
            if isinstance(a, str) and a in graph: args.append(values[a])
            elif isinstance(a, tuple): args.append(_eval(a, values, graph))
            else: args.append(_w(a))
        return _apply(task[0], args)
    if isinstance(task, str) and task in graph: return values[task]
    return _w(task)

def compute(graph, *keys):
    g = _Graph(graph); seq = g.order()
    # SIL-01 scheduling judgement: each task takes a FieldClock stamp
    # as it is scheduled, in the judged order; the judgement compares
    # FieldClock readings — every dependency's stamp must precede
    # its dependent's — and raises where the clock's order is broken.
    clock = FieldClock(); stamps = {}
    for k in seq: stamps[k] = clock.now()
    for k in seq:
        for d in _deps(graph[k], graph):
            if _clock_compare(stamps[d], stamps[k]) != -1 or stamps[d] >= stamps[k]:
                raise ValueError("scheduling order violated by field clock")
    values = {}
    for k in seq: values[k] = _eval(graph[k], values, graph)
    store = ResidentArray([float(values[k]) for k in seq])
    read = store.to_list()
    by_key = {k: _w(read[i]) for i, k in enumerate(seq)}
    return tuple(by_key[k] for k in keys)

def partitioned_sum(values, npartitions):
    # The input lands resident; partitions are taken from the
    # readback and each partition's sum resolves in the form as the
    # resident store's own sum over that partition's residence.
    store_in = ResidentArray([float(v) for v in values])
    read_in = store_in.to_list()
    n = len(read_in); parts = []
    for i in range(npartitions):
        chunk = read_in[i * n // npartitions:(i + 1) * n // npartitions]
        parts.append(float(ResidentArray(chunk).sum()))
    store = ResidentArray(parts)
    return [_w(v) for v in store.to_list()]
