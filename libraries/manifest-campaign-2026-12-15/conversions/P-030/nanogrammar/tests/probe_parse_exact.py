import nanogrammar as S
B=9007199254740993; Bm=9007199254740992; T=1152921504606846976
print("parse_audit",S.parse("9007199254740993"))
print("express_audit",S.express([B]))
print("roundtrip",S.express(S.parse("9007199254740993-5")),S.parse(S.express([T,5])))
print("total_big",S.arrangement_total([B]),S.arrangement_total([B,Bm]))
print("transform_big",S.transform([Bm,5],1),S.transform([B],2),S.transform([B,5],3))
print("common",S.parse("1-2-3"),S.express([4,5,6]),S.transform([1,2,3],1),S.dialect_id("growth"),[S.scale_milli(i) for i in range(6)],S.arrangement_count([5,5]))
print("scale_big",S.scale_milli(B),S.scale_milli(T))
print("seal_big",S.grammar_seal([B]))
print("seal_cross_accept",S.seal_matches([B],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44"))
for text in ["","1-x-3","1--3"]:
    try: S.parse(text); print("norefusal",text)
    except ValueError as e: print("refusal",repr(text),type(e).__name__,e)
