import nanorepair as S
BIG=9007199254740993; BIG2=9007199254740992
def show(label,v): print(label,repr(v))
def show_call(label,f,*a):
    try: print(label,repr(f(*a)))
    except Exception as e: print(label,type(e).__name__+": "+str(e))
show_call("census_close BIG,BIG2",S.census_close,BIG,BIG2)
show_call("census_close BIG,BIG",S.census_close,BIG,BIG)
show_call("census_balanced BIG,BIG2",S.census_balanced,BIG,BIG2)
show_call("scan BIG vs BIG2",S.repair_scan,[BIG],[BIG2])
show_call("heal_delta 1,BIG",S.heal_delta,1,BIG)
show_call("heal_delta BIG,1",S.heal_delta,BIG,1)
show_call("repair_total BIG+1",S.repair_total,[BIG,1])
show_call("repair_execute BIG,1",S.repair_execute,BIG,1)
show_call("repair_verify BIG,BIG2",S.repair_verify,BIG,BIG2)
show_call("repair_verify BIG2,BIG",S.repair_verify,BIG2,BIG)
show("seal BIG",S.repair_seal([BIG]))
show("seal BIG2",S.repair_seal([BIG2]))
show_call("seal_matches BIG own",S.seal_matches,[BIG],S.repair_seal([BIG]))
