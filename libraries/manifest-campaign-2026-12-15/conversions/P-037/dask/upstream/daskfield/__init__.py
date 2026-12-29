"""Dask core documented surface — upstream-semantics side (plain form).

Parallel / distributed computation at the documented surface: a task
graph (key -> (operation, args...), args naming other keys or
literals, nested tasks allowed), a dependency-first execution
order, graph evaluation, and partitioned array sums. Worker
processes and network endpoints stand outside as guest contracts.
Plain values throughout.
"""
OPS = {"add": lambda a, b: a + b, "sub": lambda a, b: a - b,
       "mul": lambda a, b: a * b, "neg": lambda a: -a}

def _deps(task, graph):
    out = []
    if isinstance(task, tuple):
        for a in task[1:]:
            if isinstance(a, str) and a in graph: out.append(a)
            elif isinstance(a, tuple): out += _deps(a, graph)
    return out

def order(graph):
    done = []; placed = set(); visiting = set()
    def visit(k):
        if k in placed: return
        if k in visiting: raise ValueError("cycle in task graph")
        visiting.add(k)
        for d in _deps(graph[k], graph): visit(d)
        visiting.discard(k)
        placed.add(k); done.append(k)
    for k in graph: visit(k)
    return done

def _eval(task, values, graph):
    if isinstance(task, tuple):
        args = []
        for a in task[1:]:
            if isinstance(a, str) and a in graph: args.append(values[a])
            elif isinstance(a, tuple): args.append(_eval(a, values, graph))
            else: args.append(a)
        return OPS[task[0]](*args)
    if isinstance(task, str) and task in graph: return values[task]
    return task

def compute(graph, *keys):
    values = {}
    for k in order(graph): values[k] = _eval(graph[k], values, graph)
    return tuple(values[k] for k in keys)

def partitioned_sum(values, npartitions):
    n = len(values); parts = []
    for i in range(npartitions):
        chunk = values[i * n // npartitions:(i + 1) * n // npartitions]
        parts.append(float(sum(chunk)))
    return parts
