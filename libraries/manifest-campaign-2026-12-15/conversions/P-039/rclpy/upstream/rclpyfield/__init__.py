"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
class Context:
    def __init__(self): self.nodes = []; self.subs = {}
    def register(self, node): self.nodes.append(node)
    def subscribe(self, topic, cb): self.subs.setdefault(topic, []).append(cb)
    def publish(self, topic, msg):
        for cb in self.subs.get(topic, []): cb(msg)
    def count_subscribers(self, topic): return len(self.subs.get(topic, []))
    def topic_names(self): return sorted(self.subs.keys())
class Node:
    def __init__(self, ctx, name): self.ctx = ctx; self.name = name; ctx.register(self); self.received = []
    def create_subscription(self, topic): self.ctx.subscribe(topic, self.received.append)
    def publish(self, topic, value): self.ctx.publish(topic, {"data": float(value)})
