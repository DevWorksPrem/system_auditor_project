import json
import sys

from audit import Audit

def main():

    if len(sys.argv) != 2 and len(sys.argv) != 3:
        print("Usage: uv run system_auditor_cli.py <audit_file> [report_file]")
        return

    audit_file = sys.argv[1]

    with open(audit_file, encoding="utf-8") as file:
        definition = json.load(file)

    audit = Audit(definition)
    report = audit.run()
    print(report)

    if len(sys.argv) == 3:
        report_file = sys.argv[2]
        with open(report_file, "w", encoding="utf-8") as file:
            json.dump(report.to_dict(), file, indent=2)


if __name__ == "__main__":
    main()