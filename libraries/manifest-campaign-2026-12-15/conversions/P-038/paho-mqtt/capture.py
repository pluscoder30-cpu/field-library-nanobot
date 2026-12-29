
import json, pahofield as m
pub = m.Publisher()
r1 = pub.publish("sensors/temp", b"\x01\x02hello", qos=1)
out = {"enc": [list(m.encode_remaining_length(n)) for n in (0, 127, 128, 16384, 2097151)],
       "packet": list(r1["packet"]), "pid": r1["packet_id"],
       "parsed": {k: (list(v) if isinstance(v, bytes) else v) for k, v in m.parse_publish_packet(r1["packet"]).items()},
       "matches": [m.topic_matches(f, t) for f, t in (("sensors/#", "sensors/t/1"), ("a/+", "a/b"), ("a/+", "a/b/c"))],
       "seq_ok": pub.sequence_ok()}
print(json.dumps(out, sort_keys=True))
