import json, nanoaccess as S
print(json.dumps({"allowed":S.is_allowed("status",["status","scan"]),"refused":S.attempt_command("shell",["status"]),"panel_write":S.panel_write("p1"),"door":S.door_allowed("chris",["chris"]),"count":S.allowed_count(["status","x","scan"],["status","scan"]),"first":S.first_allowed(["x","scan"],["scan"])},sort_keys=True))
