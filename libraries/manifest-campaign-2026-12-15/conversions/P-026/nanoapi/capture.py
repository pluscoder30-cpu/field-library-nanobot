import json, nanoapi as S
print(json.dumps({"route":S.route_exists("/api/calibration",["/api/calibration","/api/anatomy"]),"schema":S.on_schema(["a","b"],["a","b"]),"spine":S.spine_write_allowed("e1","f1",{"e1":"f1"}),"change":S.tool_change_requires_approval("a","b"),"total":S.total_payload([10,20])},sort_keys=True))
