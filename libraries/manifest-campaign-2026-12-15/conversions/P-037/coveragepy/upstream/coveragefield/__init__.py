"""Coverage.py core documented surface — upstream-semantics side (plain form).

Test-coverage measurement at the documented surface: a source text
is executed under a line tracer over given calls; the report carries
per-line hit counts, the covered / missing executable lines, the
coverage fraction and the executed line-to-line arcs. Plain values
and a plain dict of counts throughout.
"""
import sys

def _executable_lines(source):
    code = compile(source, "<coveragefield>", "exec")
    lines = set(); stack = [code]
    while stack:
        c = stack.pop()
        for _s, _e, ln in c.co_lines():
            if ln is not None and ln >= 1: lines.add(ln)
        stack.extend(k for k in c.co_consts if hasattr(k, "co_lines"))
    return lines

def measure(source, calls):
    """calls: list of (function_name, args_tuple). Returns the report dict."""
    hits = {}; arcs = set(); last = {}
    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<coveragefield>": return None
        if event == "line":
            ln = frame.f_lineno
            hits[ln] = hits.get(ln, 0) + 1
            key = id(frame)
            if key in last: arcs.add((last[key], ln))
            last[key] = ln
            return tracer
        if event == "call": return tracer
        return None
    ns = {}
    code = compile(source, "<coveragefield>", "exec")
    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        exec(code, ns)
        for name, args in calls:
            ns[name](*args)
    finally:
        sys.settrace(old)
    executable = _executable_lines(source)
    covered = {ln for ln in executable if hits.get(ln, 0) > 0}
    total = len(executable)
    return {"hits": {k: hits[k] for k in sorted(hits)},
            "covered": sorted(covered), "missing": sorted(executable - covered),
            "total": total, "percent": (len(covered) / total) if total else 1.0,
            "arcs": sorted(arcs)}
