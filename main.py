"""Main orchestrator wiring recon -> state -> checks -> triage -> report."""
import argparse, json
from pathlib import Path
from safety.safety import ScopeManager, RateLimiter
from state.store import StateStore
from recon.engine import ReconEngine
from checks.checkers import JsSecretsChecker, DomXssChecker
from triage.triage import TriageEngine
from report.generator import ReportGenerator

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", default="scope.example.json", help="scope JSON file")
    ap.add_argument("--state", default="./state/data", help="state dir")
    ap.add_argument("--out", default="./reports", help="report output dir")
    ap.add_argument("--program", help="program name (loads programs/<name>/scope.json)")
    ap.add_argument("--domain", help="target domain for recon")
    args = ap.parse_args()

    if args.program:
        from state.program_scope import ProgramScope
        scope_data = ProgramScope().load(args.program)
        import tempfile, json, pathlib
        tmp = pathlib.Path(tempfile.mktemp(suffix=".json"))
        tmp.write_text(json.dumps(scope_data))
        scope = ScopeManager(str(tmp))
    else:
        scope = ScopeManager(args.scope)
    rl = RateLimiter()
    st = StateStore(args.state)
    recon = ReconEngine(scope, rl, st)
    triage = TriageEngine()
    reporter = ReportGenerator(args.out)

    candidates = []
    if args.domain:
        subs = recon.run_subfinder(args.domain)
        eps = recon.run_httpx(subs[:50])
        print(f"recon: {len(subs)} subs, {len(eps)} live endpoints")

    # run checks over any provided JS files via stdin list? placeholder: scan state dir js
    js_checker = JsSecretsChecker()
    dom = DomXssChecker()
    for f in Path(".").rglob("*.js"):
        candidates += js_checker.scan_file(f)
        candidates += dom.analyze(f.read_text(errors="ignore"), str(f))

    ranked = triage.rank(candidates)
    print(triage.summarize(ranked))
    for i, r in enumerate(ranked):
        r["id"] = i
        st.add_finding(r)
        reporter.draft(r)
    print(f"findings: {len(ranked)}")

if __name__ == "__main__":
    main()
