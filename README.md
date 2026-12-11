# Spe4rX

AI-assisted bug bounty hunter. Separates Recon, State, and Validation. Targets high-signal bug classes: DOM XSS, auth/access-control, JS secret/endpoint analysis.

## Structure

- `safety/` — scope gating, rate limiting, safe subprocess execution
- `state/` — persistent state store (targets, endpoints, findings)
- `recon/` — deterministic recon engine
- `checks/` — high-signal checkers
- `triage/` — LLM-assisted ranking (leads, not proof)
- `report/` — report drafts for human review
- `openvpn/` — OpenVPN server/client configs

## Usage

```
python main.py --scope scope.example.json --domain example.com
```

## Safety

- All requests gated by scope.
- Rate limited: 10 req/s per host, 2s pause between probes.
- No destructive payloads. Findings are leads verified manually before submission.
