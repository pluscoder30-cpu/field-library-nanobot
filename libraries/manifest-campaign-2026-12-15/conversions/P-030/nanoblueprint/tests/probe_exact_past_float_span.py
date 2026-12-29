import nanoblueprint as S
BIG=9007199254740993; BIG2=9007199254740992; M60=1152921504606846976
def show(label,v): print(label,repr(v))
def show_call(label,f,*a):
    try: print(label,repr(f(*a)))
    except Exception as e: print(label,type(e).__name__+": "+str(e))
show_call("check BIG vs BIG2",S.blueprint_check,[BIG],[BIG2])
show_call("check BIG vs BIG",S.blueprint_check,[BIG],[BIG])
show_call("gap BIG vs BIG2",S.blueprint_gap_count,[BIG],[BIG2])
show_call("ready BIG vs BIG2",S.blueprint_ready,[BIG],[BIG2])
show_call("draft_checked BIG",S.blueprint_draft_checked,[BIG],[1])
show_call("plan_total BIG+1",S.plan_total,[BIG,1])
show_call("plan_total M60-1",S.plan_total,[M60,-1])
show_call("plan_max BIG,BIG2",S.plan_max,[BIG,BIG2])
show("seal BIG",S.blueprint_seal([BIG]))
show("seal BIG2",S.blueprint_seal([BIG2]))
show_call("seal_matches BIG own",S.seal_matches,[BIG],S.blueprint_seal([BIG]))
show_call("seal_matches BIG2 vs BIG seal",S.seal_matches,[BIG2],S.blueprint_seal([BIG]))
