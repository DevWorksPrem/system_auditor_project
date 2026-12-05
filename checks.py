"""System checks that measure host resources and evaluate requirements."""

from abc import ABC, abstractmethod

import psutil
from check_result import CheckResult

GIB = 1024 ** 3

# Add SystemCheck, DiskCheck, MemoryCheck, and create_check.
class SystemCheck(ABC):
    def __init__(self,requirement,description):
        self.requirement = requirement
        self.description = description

    @abstractmethod
    def measure(self):
        pass

    def run(self) -> CheckResult:
        measured = self.measure()
        passed = measured >= self.requirement
        return CheckResult(
            name = self.name,
            description = self.description,
            measured = measured,
            requirement = self.requirement,
            passed = passed
        )

class DiskCheck(SystemCheck):
    
    name = "Disk Space"
    
    def measure(self) -> float:
        return psutil.disk_usage("/").free / GIB    

class MemoryCheck(SystemCheck):
    
    name = "Memory"

    def measure(self) -> float:
        return psutil.virtual_memory().total / GIB

 # Define SystemCheck before CPUCheck because CPUCheck inherits from it.

class CPUCheck(SystemCheck):
    """Check the number of logical CPUs."""

    name = "CPUs"

    def measure(self) -> int:
        """Return the logical CPU count."""
        return psutil.cpu_count()

def create_check(specifics):

    check_types = {
        "disk" : DiskCheck,
        "memory" : MemoryCheck,
        "cpu" : CPUCheck
    }
    check_type = specifics["type"]
    requirement = specifics["requirement"]
    description = specifics["description"]

    if check_type not in check_types:
        raise ValueError(f"Unknown check type: {check_type}")

    check_class = check_types[check_type]
    return check_class(requirement, description)