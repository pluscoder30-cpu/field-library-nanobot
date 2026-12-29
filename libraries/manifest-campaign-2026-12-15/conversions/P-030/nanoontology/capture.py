import json, nanoontology as S
print(json.dumps({"ag":S.term_id("Ag"),"name":S.term_name(6),"cls":S.class_of("Si"),"rung":S.rung_of("CeO2"),"part":S.part_of("Ag","Fe3O4"),"spine":S.spine_record("Au"),"total":S.spine_total(["Fe3O4","Si"]),"seal":S.ontology_seal(["Ag","Au"]),"match":S.seal_matches(["Ag","Au"],S.ontology_seal(["Ag","Au"])),"stamp":S.last_call_ordered()},sort_keys=True))
