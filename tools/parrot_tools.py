"""Parrot OS tool wrappers integrated into Spe4rX."""
import shutil
from safety.safety import safe_run, RateLimiter

TOOLS = ["subfinder","httpx","katana","nuclei","ffuf","nmap","gobuster","dirb","sqlmap","nikto","amass","assetfinder","waybackurls","gau"]

def available():
    return {t: shutil.which(t) is not None for t in TOOLS}

def run_tool(name, args, timeout=300):
    if shutil.which(name) is None:
        return {"rc": -1, "stdout": "", "stderr": f"{name} not installed"}
    return safe_run([name] + args, timeout=timeout)

class ParrotToolbox:
    def __init__(self):
        self.rl = RateLimiter()
        self.status = available()

    def subfinder(self, domain):
        self.rl.wait(domain)
        return run_tool("subfinder", ["-d", domain, "-silent"])

    def httpx(self, hosts_file):
        return run_tool("httpx", ["-l", hosts_file, "-silent", "-json"])

    def katana(self, url):
        return run_tool("katana", ["-u", url, "-silent"])

    def nuclei(self, targets_file, templates=None):
        args = ["-l", targets_file, "-silent"]
        if templates: args += ["-t", templates]
        return run_tool("nuclei", args)

    def ffuf(self, url, wordlist):
        return run_tool("ffuf", ["-u", url, "-w", wordlist, "-mc", "200,204,301,302,307,401,403"])

    def nmap(self, host):
        self.rl.wait(host)
        return run_tool("nmap", ["-sV", "-T4", host])
