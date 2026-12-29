import nanoapi as S
ROUTES=["/api/calibration","/api/anatomy"]
def test_route_exists(): assert S.route_exists("/api/calibration",ROUTES) is True and S.route_exists("/api/nope",ROUTES) is False
def test_route_count(): assert S.route_count(ROUTES)==2
def test_on_schema(): assert S.on_schema(["a","b"],["b","a"]) is True
def test_off_schema_refused(): assert S.on_schema(["a"],["a","b"]) is False
def test_on_schema_duplicate_payload_refused(): assert S.on_schema(["a","a"],["a","b"]) is False
def test_on_schema_duplicate_collapsed(): assert S.on_schema(["a","a"],["a"]) is True
def test_on_schema_duplicate_free_control(): assert S.on_schema(["x","y"],["y","x"]) is True
def test_spine_own_field(): assert S.spine_write_allowed("eng1","field1",{"eng1":"field1"}) is True
def test_spine_other_field_refused(): assert S.spine_write_allowed("eng1","field2",{"eng1":"field1"}) is False
def test_tool_change(): assert S.tool_change_requires_approval("aaa","bbb") is True and S.tool_change_requires_approval("aaa","aaa") is False
def test_total_payload(): assert S.total_payload([10,20,30])==60
def test_max_payload(): assert S.max_payload([10,50,30])==50 and S.max_payload([])==0
def test_count_served(): assert S.count_routes_served(ROUTES,["/api/calibration","/x"])==1
def test_ui_no_plugin(): assert S.ui_imports_plugin(["nanoapi","nanostorage"]) is False
def test_ordered():
    S.route_count(ROUTES); assert S.last_call_ordered() is True
