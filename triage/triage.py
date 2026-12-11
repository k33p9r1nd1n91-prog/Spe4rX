"""LLM triage layer: ranks candidate findings, never claims proof."""
class TriageEngine:
    def __init__(self, provider=None):
        self.provider = provider  # callable(prompt)->str, optional

    PRIORITY = {"js_secret": 5, "dom_xss_candidate": 4, "idor_candidate": 4, "js_endpoint": 2}

    def rank(self, candidates):
        out = []
        for c in candidates:
            score = self.PRIORITY.get(c.get("type"), 1)
            out.append({**c, "priority": score, "confidence": "lead", "next_step": self._next_step(c)})
        out.sort(key=lambda x: x["priority"], reverse=True)
        return out

    def _next_step(self, c):
        t = c.get("type")
        if t == "js_secret":
            return "Verify secret is live and in scope; check rotation/impact."
        if t == "dom_xss_candidate":
            return "Manually confirm source reaches sink without sanitization."
        if t == "idor_candidate":
            return "Compare response bodies; confirm cross-account data exposure."
        if t == "js_endpoint":
            return "Probe endpoint with owned accounts; check authz."
        return "Manual verification required."

    def summarize(self, ranked):
        lines = []
        for r in ranked:
            lines.append(f"[P{r['priority']}] {r['type']} :: {r.get('match', r.get('source',''))} -> {r['next_step']}")
        return "\n".join(lines)
