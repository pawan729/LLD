import threading

class Cluster:

    def __init__(self,id,cpu,ram):
        self.id = id
        self.total_cpu = cpu
        self.total_ram = ram
        self.available_cpu = cpu
        self.available_ram = ram
        self.lock = threading.Lock()

    def check_resources(self, job):
        with self.lock:
            return self.available_cpu >= job.required_cpu and self.available_ram >= job.required_ram
        
    def allocate_resources(self, job):
        with self.lock:
            if self.check_resources(job):
                self.available_cpu -= job.required_cpu
                self.available_ram -= job.required_ram
                return True
            return False
        
    def release_resources(self, job):
        with self.lock:
            self.available_cpu += job.required_cpu
            self.available_ram += job.required_ram