"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
class Runtime:
    def __init__(self): self.funcs = {}; self.objects = {}; self.tasks = {}; self.counter = 0; self.order = []
    def remote(self, name, fn): self.funcs[name] = fn
    def put(self, value):
        self.counter += 1; self.objects[self.counter] = value; return self.counter
    def get(self, oid): return self.objects[oid]
    def submit(self, name, *args):
        self.counter += 1; tid = self.counter
        result = self.funcs[name](*args); self.tasks[tid] = result; self.order.append(tid); return tid
    def get_result(self, tid): return self.tasks[tid]
    def execution_order(self): return list(self.order)
