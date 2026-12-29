import rclpyfield as m
def test_pub_sub():
    ctx = m.Context(); talker = m.Node(ctx, "talker"); listener = m.Node(ctx, "listener")
    listener.create_subscription("chatter"); talker.publish("chatter", 2.5)
    assert listener.received == [{"data": 2.5}]
def test_counts():
    ctx = m.Context(); a = m.Node(ctx, "a"); b = m.Node(ctx, "b")
    a.create_subscription("t"); b.create_subscription("t")
    assert ctx.count_subscribers("t") == 2 and ctx.count_subscribers("none") == 0
def test_topics():
    ctx = m.Context(); a = m.Node(ctx, "a"); a.create_subscription("zeta"); a.create_subscription("alpha")
    assert ctx.topic_names() == ["alpha", "zeta"]
def test_no_cross_talk():
    ctx = m.Context(); a = m.Node(ctx, "a"); l = m.Node(ctx, "l"); l.create_subscription("one")
    a.publish("two", 1.0); assert l.received == []
def test_multiple_messages():
    ctx = m.Context(); a = m.Node(ctx, "a"); l = m.Node(ctx, "l"); l.create_subscription("n")
    for i in range(3): a.publish("n", float(i))
    assert [r["data"] for r in l.received] == [0.0, 1.0, 2.0]
