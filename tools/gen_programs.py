"""Generate per-program scope.json placeholders from a list of program slugs."""
import json, os, sys

def main(list_path, programs_root="programs"):
    with open(list_path) as f:
        slugs = [l.strip() for l in f if l.strip()]
    os.makedirs(programs_root, exist_ok=True)
    for s in slugs:
        d = os.path.join(programs_root, s)
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, "scope.json")
        if not os.path.exists(p):
            with open(p, "w") as f:
                json.dump({"in_scope": [], "exclusions": [], "headers": {"X-HackerOne-Research": "k33p9r1nd1n91"}}, f, indent=2)
    print(f"Created/ensured {len(slugs)} program dirs")

if __name__ == "__main__":
    main(sys.argv[1])
