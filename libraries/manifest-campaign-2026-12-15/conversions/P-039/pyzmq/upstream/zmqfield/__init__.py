"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
class WouldBlock(Exception): pass
class Frame:
    def __init__(self, data=b""): self.data = bytes(data)
    def __eq__(self, other): return isinstance(other, Frame) and self.data == other.data
class Message:
    def __init__(self, frames): self.frames = [f if isinstance(f, Frame) else Frame(f) for f in frames]
    def __len__(self): return len(self.frames)
class Endpoint:
    def __init__(self): self.peer = None; self.queue = []
    def connect(self, other): self.peer = other; other.peer = self
    def send(self, data): self.peer.queue.append(Message([data]))
    def send_multipart(self, parts): self.peer.queue.append(Message(parts))
    def poll(self): return len(self.queue) > 0
    def recv(self):
        if not self.queue: raise WouldBlock("no message")
        return self.queue.pop(0).frames[0].data
    def recv_multipart(self):
        if not self.queue: raise WouldBlock("no message")
        return [f.data for f in self.queue.pop(0).frames]
def pair(): a, b = Endpoint(), Endpoint(); a.connect(b); return a, b
