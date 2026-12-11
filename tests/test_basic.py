import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from safety.safety import ScopeManager, RateLimiter
from checks.checkers import JsSecretsChecker, DomXssChecker

def test_scope():
    sm = ScopeManager("scope.example.json") if False else None
    import json, tempfile, pathlib
    p = pathlib.Path(tempfile.mktemp(suffix=".json"))
    p.write_text('{"in_scope":["github.com"],"exclusions":["blog.github.com"],"headers":{}}')
    sm = ScopeManager(str(p))
    assert sm.in_scope("api.github.com")
    assert not sm.in_scope("blog.github.com")
    assert not sm.in_scope("evil.com")
    p.unlink()

def test_js_secrets():
    c = JsSecretsChecker()
    res = c.scan_text('const key = "AKIAIOSFODNN7EXAMPLE";', "test.js")
    assert any(r["type"]=="js_secret" for r in res)

def test_dom_xss():
    c = DomXssChecker()
    res = c.analyze("location.hash; element.innerHTML = x;", "t.js")
    assert len(res) > 0
