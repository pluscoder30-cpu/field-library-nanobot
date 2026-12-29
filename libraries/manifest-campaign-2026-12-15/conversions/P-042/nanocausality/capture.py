import json, nanocausality as S
PHI=(1.0+5.0**0.5)/2.0
l1=S.link_state(1.0,PHI**2,"reading-A")
l2=S.link_state(PHI**2,PHI**3,"reading-B")
ch=S.chain_extend(None,l1)
ch=S.gap_carry(ch,"stage-2","G-18")
ch=S.chain_extend(ch,l2)
w=S.chain_walk(ch)
r=S.relation_report(ch)
try:
    S.link_state(1.0,1.0,"reading-zero")
    refused="not refused"
except ValueError as e:
    refused=str(e)
print(json.dumps({"link1":l1,"link2":l2,"chain_seal":ch["seal"],"walk":w,"report":r,"refused":refused,"refusals":S.refused_links(),"stamp":S.last_call_ordered()},sort_keys=True))
