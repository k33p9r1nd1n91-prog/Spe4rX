"""Import a HackerOne scope CSV into a program scope.json."""
import csv, json, sys, os

def main(csv_path, program_name, programs_root="programs"):
    hosts = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ident = row.get("identifier", "").strip()
            eligible = row.get("eligible_for_submission", "").lower() == "true"
            if eligible and ident:
                hosts.append(ident)
    out_dir = os.path.join(programs_root, program_name)
    os.makedirs(out_dir, exist_ok=True)
    scope = {"in_scope": hosts, "exclusions": [], "headers": {"X-HackerOne-Research": "k33p9r1nd1n91"}}
    with open(os.path.join(out_dir, "scope.json"), "w") as f:
        json.dump(scope, f, indent=2)
    print(f"Imported {len(hosts)} in-scope assets for {program_name}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
