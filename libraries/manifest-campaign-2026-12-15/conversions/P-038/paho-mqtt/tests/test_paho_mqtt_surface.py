
import pahofield as m
def test_remaining_length_roundtrip():
    for n in (0, 127, 128, 16383, 16384, 2097151, 268435455):
        enc = m.encode_remaining_length(n); val, used = m.decode_remaining_length(enc)
        assert val == n and used == len(enc)
def test_publish_roundtrip():
    p = m.build_publish_packet("sensors/temp", b"\x01\x02hello", qos=1, retain=True)
    d = m.parse_publish_packet(p)
    assert d["topic"] == "sensors/temp" and d["payload"] == b"\x01\x02hello" and d["qos"] == 1 and d["retain"] is True
def test_topic_matches():
    assert m.topic_matches("sensors/#", "sensors/temp/room1")
    assert m.topic_matches("sensors/+", "sensors/temp")
    assert not m.topic_matches("sensors/+", "sensors/temp/room1")
    assert not m.topic_matches("actuators/+", "sensors/temp")
    assert m.topic_matches("#", "a/b/c")
def test_publisher_sequence():
    pub = m.Publisher(); ids = [pub.publish("a/b", b"x")["packet_id"] for _ in range(3)]
    assert ids == [1, 2, 3]; assert pub.sequence_ok()
