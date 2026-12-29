import nanoreversible as S
BIG=9007199254740993; BIG2=9007199254740992; SPAN=40134946*9007199254740993
def show(label,v): print(label,repr(v))
def show_call(label,f,*a):
    try: print(label,repr(f(*a)))
    except Exception as e: print(label,type(e).__name__+": "+str(e))
show_call("restore BIG vs BIG2",S.restore,[BIG],[BIG2])
show_call("restore BIG vs BIG",S.restore,[BIG],[BIG])
show_call("restore_diff BIG vs BIG2",S.restore_diff,[BIG],[BIG2])
show_call("restore_diff tail BIG",S.restore_diff,[1],[1,BIG])
show_call("restore_diff tail -BIG",S.restore_diff,[1],[1,-BIG])
show_call("reversal_cost BIG",S.reversal_cost,BIG)
show_call("snapshot_total BIG+1",S.snapshot_total,[BIG,1])
show_call("snapshot_total invariant span",S.snapshot_total,[SPAN])
show_call("reverse invariant span",S.reverse,[SPAN])
show("seal BIG",S.snapshot_seal([BIG]))
show("seal BIG2",S.snapshot_seal([BIG2]))
show_call("seal_matches BIG own",S.seal_matches,[BIG],S.snapshot_seal([BIG]))
