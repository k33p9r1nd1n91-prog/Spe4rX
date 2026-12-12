"""Import a Burp Suite scope JSON into a program scope.json."""
import json, sys, os, re

def host_from_regex(rx):
    # extract host pattern, strip anchors
    return rx.replace("^", "").replace("$", "")

def main(path, program_name, programs_root="programs"):
    data = json.load(open(path))
    scope = data["target"]["scope"]
    hosts = set()
    for inc in scope.get("include", []):
        if inc.get("enabled"):
            h = host_from_regex(inc["host"])
            hosts.add(h)
    out = os.path.join(programs_root, program_name)
    os.makedirs(out, exist_ok=True)
    obj = {"in_scope": sorted(hosts), "exclusions": [], "headers": {"X-HackerOne-Research": "k33p9r1nd1n91"}}
    with open(os.path.join(out, "scope.json"), "w") as f:
        json.dump(obj, f, indent=2)
    print(f"Imported {len(hosts)} hosts for {program_name}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
