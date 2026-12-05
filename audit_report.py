class AuditReport:

    def __init__(self, results, audit_id, audit_description):
        self.results = results
        self.audit_id = audit_id
        self.audit_description = audit_description  

    @property
    def passed(self):
        for result in self.results:
            if not result.passed:
                return False
        return True

    def to_dict(self):
        checks = []
        for result in self.results:
             checks.append(result.to_dict())
        return {
            "audit_id": self.audit_id,
            "audit_description": self.audit_description,
            "checks": checks,
            "passed": self.passed,
        }

    def __str__(self):
        
        lines = ["System Auditor", "-" * 24, ""]

        for result in self.results:
            lines.append(str(result))
            lines.append("")

        if self.passed:
            lines.append("OVERALL: PASS")
            lines.append("Host meets specification.")
        else:
            lines.append("OVERALL: FAIL")
            lines.append("Host does not meet specification.")

        return "\n".join(lines)