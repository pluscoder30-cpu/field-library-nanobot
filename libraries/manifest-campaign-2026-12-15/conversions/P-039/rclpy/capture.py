import json, rclpyfield as m
ctx = m.Context(); a = m.Node(ctx, "talker"); l = m.Node(ctx, "listener")
l.create_subscription("chatter"); a.publish("chatter", 2.5); a.publish("chatter", 3.5)
out = {"received": l.received, "subs": ctx.count_subscribers("chatter"), "topics": ctx.topic_names()}
print(json.dumps(out, sort_keys=True))
