from cluster import Cluster
from job import Job
import threading

import cluster

class ClusterManager:

    _instance = None
    _lock = threading.Lock()
    clusters : list[Cluster]

    def __init__(self):
        self.clusters = []

    @classmethod
    def get_instance(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = ClusterManager()
            return cls._instance
        
    def add_cluster(self, cluster):
        self.clusters.append(cluster)
    
    def check_available_clusters(self, job : Job):
        for cluster in self.clusters:
            if cluster.check_resources(job):
                return cluster
        return None
    
    def get_available_clusters(self, job : Job):
        for cluster in self.clusters:
            if cluster.allocate_resources(job):
                return cluster
        return None
        
        
    

