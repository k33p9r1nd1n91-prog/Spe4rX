"""High-signal checkers."""
import re
from pathlib import Path

SECRET_PATTERNS = [
    (re.compile(r'(?i)(api[_-]?key|apikey|secret|token|password)\s*[:=]\s*["\']([^"\']{8,})["\']'), "hardcoded secret"),
    (re.compile(r'(?i)https?://[^\s"\']*:[^\s"\']*@[^\s"\']*'), "creds in URL"),
    (re.compile(r'AKIA[0-9A-Z]{16}'), "AWS access key"),
    (re.compile(r'ghp_[A-Za-z0-9]{36}'), "GitHub PAT"),
]

class JsSecretsChecker:
    def scan_text(self, text, source):
        findings = []
        for pat, label in SECRET_PATTERNS:
            for m in pat.finditer(text):
                findings.append({"type": "js_secret", "label": label, "match": m.group(0)[:120], "source": source})
        # endpoint extraction
        eps = set(re.findall(r'["\'](/api/[A-Za-z0-9_\-/]+)["\']', text))
        for e in eps:
            findings.append({"type": "js_endpoint", "label": "api endpoint", "match": e, "source": source})
        return findings

    def scan_file(self, path):
        p = Path(path)
        text = p.read_text(errors="ignore")
        return self.scan_text(text, str(p))


class DomXssChecker:
    SOURCES = ["location.hash", "location.search", "document.URL", "window.name"]
    SINKS = ["innerHTML", "document.write", "eval", "setTimeout", "setInterval"]

    def analyze(self, text, source):
        results = []
        for s in self.SOURCES:
            if s in text:
                for k in self.SINKS:
                    if k in text:
                        results.append({"type": "dom_xss_candidate", "source": s, "sink": k, "file": source})
        return results


class AuthAccessChecker:
    """Requires two owned accounts. Read-only verification only."""
    def __init__(self, session_a, session_b):
        self.a = session_a
        self.b = session_b

    def probe_idor(self, url_template, id_a, id_b):
        # returns candidate if resource of A accessible by B
        ra = self.a.get(url_template.format(id=id_a))
        rb = self.b.get(url_template.format(id=id_b))
        if ra.status_code == 200 and rb.status_code == 200:
            return {"type": "idor_candidate", "url": url_template, "note": "both accounts returned 200; verify content differs"}
        return None
