"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

OPS = {"add": lambda a, b: a+b, "mul": lambda a, b: a*b, "neg": lambda a: -a, "square": lambda a: a*a}
class Job:
    def __init__(self, name, op, inputs):
        self.name = name; self.op = op; self.inputs = list(inputs)
class Flow:
    def __init__(self, jobs): self.jobs = list(jobs)
    def order(self):
        names = {j.name for j in self.jobs}; done = []; seen = set()
        remaining = list(self.jobs)
        while remaining:
            progressed = False
            for j in list(remaining):
                deps = [i for i in j.inputs if i in names]
                if all(d in seen for d in deps):
                    done.append(j.name); seen.add(j.name); remaining.remove(j); progressed = True
            if not progressed: raise ValueError("cycle or missing dependency")
        return done
def run_flow(flow, values):
    store = dict(values); by_name = {j.name: j for j in flow.jobs}
    for name in flow.order():
        j = by_name[name]; args = [store[i] for i in j.inputs]
        store[name] = OPS[j.op](*args)
    return store
def flow_output(flow, values, name):
    return run_flow(flow, values)[name]
