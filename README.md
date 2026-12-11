# ⚡ Spe4rX — AI-Assisted Bug Bounty Hunter

> Find high-signal vulnerabilities faster. Built for hunters, by hunters.

Spe4rX is an automated, AI-assisted bug bounty toolkit that separates **Recon**, **State**, and **Validation** so long-running agents never repeat work or lose evidence. It pairs deterministic recon tools with LLM triage, focusing on high-paying bug classes: **DOM XSS**, **auth/access-control (IDOR)**, and **JS secret/endpoint leakage**.

## ✨ Why Spe4rX?

- 🎯 **High-signal only** — no noisy generic scanning
- 🧠 **LLM triage** — ranks leads, never claims proof
- 🛡️ **Scope-gated** — blocks out-of-scope requests before they fire
- ⏱️ **Rate-limited** — 10 req/s per host, 2s probe pause
- 📋 **Human-in-the-loop** — every finding needs manual verification before submission
- 🌍 **Cross-platform** — Python, Java, C++
- 🔐 **Per-program scopes** — load scope per target program

## 🚀 Quick Start

```bash
git clone https://github.com/k33p9r1nd1n91-prog/Spe4rX.git
cd Spe4rX
pip install -r requirements.txt
python main.py --program github --domain example.com
```

## 🏗️ Architecture

```
scope -> recon engine -> state store -> checkers -> triage -> report draft -> human review
```

| Layer | Purpose |
|-------|---------|
| `safety/` | Scope gating, rate limiting, safe subprocess |
| `state/` | Persistent targets/endpoints/findings/evidence |
| `recon/` | subfinder/httpx/katana/nuclei wrappers |
| `checks/` | DOM XSS, auth/access, JS secrets |
| `triage/` | LLM ranking of candidate findings |
| `report/` | Draft reports for human review |
| `openvpn/` | VPN configs + [OpenVPN upstream](https://github.com/OpenVPN/openvpn) submodule for safe testing |

## 🎯 Bug Classes (v1)

- **DOM XSS** — source-to-sink analysis
- **Auth/Access Control** — IDOR, privilege escalation
- **JS Secret/Endpoint Leakage** — tokens, keys, endpoints

## 🔐 API Keys

Copy `config/api_keys.example.json` to `config/api_keys.json` (gitignored) or set env vars: `HACKERONE_TOKEN`, `GITHUB_TOKEN`, `OPENAI_API_KEY`.

## 🙏 Acknowledgements

Thank you to the developers and maintainers of the tools that make Spe4rX possible:

- **OpenVPN** — https://github.com/OpenVPN/openvpn — secure VPN for safe testing
- **ProjectDiscovery** — subfinder, httpx, nuclei — recon & probing
- **PortSwigger** — Web Security Academy — learning resource
- **TryHackMe / PentesterLab** — hands-on practice labs
- **OWASP** — security guidance and testing methodology

And to every open-source contributor whose work underpins this project.

MIT

---

> ⚠️ Only test targets you own or have explicit permission to test. Treat agent output as leads — verify manually before submitting.
