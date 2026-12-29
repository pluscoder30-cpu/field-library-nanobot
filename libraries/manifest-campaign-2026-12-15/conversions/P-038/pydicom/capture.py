
import json, struct, pydicomfield as m
ELS = [(0x0010, 0x0010, "PN", "Doe^John"), (0x0028, 0x0010, "US", 4), (0x0028, 0x0011, "US", 4),
       (0x7FE0, 0x0010, "OW", struct.pack("<8H", 0, 20, 40, 60, 80, 100, 120, 140))]
enc = m.encode_dataset(ELS)
out = {"encoded_len": len(enc), "roundtrip": [(g, e, vr, list(v) if isinstance(v, bytes) else v) for g, e, vr, v in m.decode_dataset(enc)],
       "pixels": m.pixel_array(ELS), "windowed": m.apply_window([0, 40, 80, 140], 40, 80),
       "stats": m.pixel_stats(m.pixel_array(ELS))}
print(json.dumps(out, sort_keys=True))
