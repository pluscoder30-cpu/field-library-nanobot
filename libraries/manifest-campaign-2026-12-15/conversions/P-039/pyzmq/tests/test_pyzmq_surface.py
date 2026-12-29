import zmqfield as m
def test_pair_roundtrip():
    a, b = m.pair(); a.send(b"hello"); assert b.poll(); assert b.recv() == b"hello"
def test_multipart():
    a, b = m.pair(); a.send_multipart([b"topic", b"payload"]); assert b.recv_multipart() == [b"topic", b"payload"]
def test_poll_empty_and_block():
    a, b = m.pair(); assert not b.poll()
    try: b.recv(); assert False
    except m.WouldBlock: pass
def test_ordering():
    a, b = m.pair()
    for i in range(3): a.send(bytes([65+i]))
    assert [b.recv() for _ in range(3)] == [b"A", b"B", b"C"]
def test_frame_equality():
    assert m.Frame(b"x") == m.Frame(b"x") and m.Frame(b"x") != m.Frame(b"y")
