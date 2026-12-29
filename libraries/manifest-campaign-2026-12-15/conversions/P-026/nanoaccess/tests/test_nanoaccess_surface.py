import nanoaccess as S
ALLOW=["status","scan","read"]
def test_allowed(): assert S.is_allowed("status",ALLOW) is True
def test_outside_refused(): assert S.attempt_command("shell",ALLOW) is False
def test_panel_write_refused(): assert S.panel_write("panel1") is False
def test_panel_read(): assert S.panel_read("panel1") is True
def test_unseated_refused(): assert S.door_attempt("stranger",["chris","phi"]) is False
def test_seated_door(): assert S.door_allowed("chris",["chris","phi"]) is True
def test_refusals_recorded():
    n=S.refusal_count(); S.attempt_command("badcmd",ALLOW); assert S.refusal_count()==n+1
def test_allowed_count(): assert S.allowed_count(["status","x","read"],ALLOW)==2
def test_refused_count(): assert S.refused_count(["status","x","y"],ALLOW)==2
def test_first_allowed(): assert S.first_allowed(["x","scan"],ALLOW)==1 and S.first_allowed(["x"],ALLOW)==-1
def test_scope(): assert S.scope_allowed("read",["read","write"]) is True and S.scope_allowed("admin",["read"]) is False
def test_ordered():
    S.is_allowed("status",ALLOW); assert S.last_call_ordered() is True
