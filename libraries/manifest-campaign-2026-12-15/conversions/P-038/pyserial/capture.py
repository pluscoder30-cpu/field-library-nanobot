
import json, pyserialfield as m
CFG = {"baudrate": 9600, "bytesize": 8, "parity": "N", "stopbits": 1}
log = m.TransferLog(); log.record(5); log.record(7)
out = {"frame": list(m.encode_frame(b"HELLO")), "decoded": m.decode_frame(m.encode_frame(b"HELLO")).decode(),
       "checksum": m.checksum(b"AB"), "bits": m.bits_per_byte(CFG),
       "t100": m.transfer_time_seconds(100, CFG), "ordered": log.ordered(),
       "cfg": m.validate_config(CFG)}
print(json.dumps(out, sort_keys=True))
