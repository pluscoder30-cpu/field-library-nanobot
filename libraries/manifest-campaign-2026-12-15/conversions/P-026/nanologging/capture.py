import json, nanologging as S
c=S.LogChain(); c.append("reading",100); c.append("refusal",200); c.append("reading",300)
print(json.dumps({"length":c.length(),"verify":c.verify(),"readings":c.count_kind("reading"),"refusals":c.count_kind("refusal"),"last":c.last_hash()},sort_keys=True))
