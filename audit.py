from audit_report import AuditReport
from checks import create_check


class Audit:
    def __init__(self, definition):
             
        audit_id = definition["audit_id"]
        audit_description = definition["audit_description"]
        specifications = definition["checks"]

        if not isinstance(audit_id, str) or not audit_id.strip():
            raise ValueError("audit_id must be a non-empty string")
        if not isinstance(audit_description, str) or not audit_description.strip():
            raise ValueError("audit_description must be a non-empty string")
        if not isinstance(specifications, list):
            raise ValueError("checks must be a list")

        self.audit_id = audit_id
        self.audit_description = audit_description
        self.checks = []
        for specification in specifications:
            self.checks.append(create_check(specification))

    def run(self):
        
        results = []
        for check in self.checks:
            results.append(check.run())
        return AuditReport(results, self.audit_id, self.audit_description)