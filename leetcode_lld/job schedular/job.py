from dataclasses import dataclass

@dataclass
class Job:
    id: str
    required_cpu: int
    required_ram: int
    execution_time_seconds: int
    priority: int

    def __lt__(self, other):
        return self.priority > other.priority


