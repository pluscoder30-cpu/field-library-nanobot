"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

def encode_remaining_length(n):
    out = bytearray()
    while True:
        d = n % 128; n //= 128
        if n > 0: d |= 0x80
        out.append(d)
        if n == 0: break
    return bytes(out)
def decode_remaining_length(data, offset=0):
    mult = 1; value = 0; i = offset
    while True:
        d = data[i]; i += 1
        value += (d & 0x7F) * mult
        if not (d & 0x80): break
        mult *= 128
    return value, i - offset
def build_publish_packet(topic, payload, qos=0, retain=False):
    tb = topic.encode(); var = len(tb).to_bytes(2, "big") + tb + bytes(payload)
    fixed = bytes([0x30 | (qos << 1) | (1 if retain else 0)])
    return fixed + encode_remaining_length(len(var)) + var
def parse_publish_packet(data):
    b0 = data[0]; qos = (b0 >> 1) & 0x03; retain = bool(b0 & 0x01)
    rl, used = decode_remaining_length(data, 1)
    off = 1 + used
    tlen = int.from_bytes(data[off:off+2], "big"); off += 2
    topic = data[off:off+tlen].decode(); off += tlen
    return {"topic": topic, "payload": bytes(data[off:1+used+rl]), "qos": qos, "retain": retain}
def topic_matches(flt, topic):
    fp = flt.split("/"); tp = topic.split("/")
    for i, part in enumerate(fp):
        if part == "#": return True
        if i >= len(tp): return False
        if part != "+" and part != tp[i]: return False
    return len(fp) == len(tp)
class Publisher:
    def __init__(self): self._next_id = 1; self._ids = []
    def publish(self, topic, payload, qos=0):
        pid = self._next_id; self._next_id += 1; self._ids.append(pid)
        return {"packet": build_publish_packet(topic, payload, qos), "packet_id": pid}
    def sequence_ok(self):
        return all(b > a for a, b in zip(self._ids, self._ids[1:]))
