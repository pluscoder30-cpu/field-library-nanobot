
import json, grpcfield as m
msg = m.encode_string_field(1, "hello") + m.encode_string_field(2, "phi")
out={"varint": list(m.encode_varint(300)), "dec": m.decode_varint(m.encode_varint(300)),
     "frame": list(m.frame_message(b"abc")), "fields": m.decode_fields(msg),
     "call": list(m.channel_call("Get", b"x"))}
print(json.dumps(out, sort_keys=True))
