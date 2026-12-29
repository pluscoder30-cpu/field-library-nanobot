import joblibfield as jf

def test_cache_key_deterministic_and_sensitive():
    assert jf.cache_key((1.0, 2.0)) == jf.cache_key((1.0, 2.0))
    assert jf.cache_key((1.0, 2.0)) != jf.cache_key((1.0, 3.0))
    assert len(jf.cache_key(("f", 1.5))) == 64

def test_parallel_map():
    assert jf.parallel_map("square", [1.0, 2.0, 3.0]) == [1.0, 4.0, 9.0]
    assert jf.parallel_map("double", [0.5, -1.0]) == [1.0, -2.0]

def test_cache_hit_then_expiry():
    c = jf.MemoryCache()
    v, hit = jf.cached_call(c, "square", 4.0)
    assert v == 16.0 and hit is False
    v, hit = jf.cached_call(c, "square", 4.0)
    assert v == 16.0 and hit is True
    c.advance(20)
    v, hit = jf.cached_call(c, "square", 4.0)
    assert v == 16.0 and hit is False

def test_cache_miss_absent_key():
    c = jf.MemoryCache()
    assert c.get("no-such-key") is None

def test_cached_values_match_plain():
    c = jf.MemoryCache()
    for x in (2.0, 3.5, -1.25):
        v, _ = jf.cached_call(c, "increment", x)
        assert v == x + 1.0
