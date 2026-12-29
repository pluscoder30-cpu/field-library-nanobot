import nanoblueprintcompiler as S
BIG=9007199254740993; BIG2=9007199254740992; M60=1152921504606846976
def show(label,v): print(label,repr(v))
def show_call(label,f,*a):
    try: print(label,repr(f(*a)))
    except Exception as e: print(label,type(e).__name__+": "+str(e))
show("compile [1,1,1,BIG]",S.compile([1,1,1,BIG]))
show("compile [1,1,1,BIG2]",S.compile([1,1,1,BIG2]))
show_call("seal_matches BIG own",S.seal_matches,[1,1,1,BIG],S.compile([1,1,1,BIG]))
show_call("seal_matches BIG2 vs BIG seal",S.seal_matches,[1,1,1,BIG2],S.compile([1,1,1,BIG]))
show_call("program_total BIG+1",S.program_total,[BIG,1])
show_call("program_total M60+1",S.program_total,[M60,1])
show_call("dose_owed BIG,1",S.dose_owed,BIG,1)
show_call("dose_owed 1,BIG",S.dose_owed,1,BIG)
show_call("dose_balanced BIG,BIG2,1",S.dose_balanced,BIG,BIG2,1)
show_call("dose_balanced BIG,BIG,1",S.dose_balanced,BIG,BIG,1)
show_call("validate [1,1,1,BIG]",S.validate_program,[1,1,1,BIG])
