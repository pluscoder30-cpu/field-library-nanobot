import json, zmqfield as m
a, b = m.pair(); a.send(b"hello"); a.send_multipart([b"t", b"p"])
out = {"first": b.recv().decode(), "multi": [p.decode() for p in b.recv_multipart()], "poll_after": b.poll()}
print(json.dumps(out, sort_keys=True))
