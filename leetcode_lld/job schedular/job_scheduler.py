from cluster_manager import ClusterManager
from job import Job
from cluster import Cluster
import threading 
import heapq
import time

class JobScheduler:

    def __init__(self):
        self.job_queue = []
        self.cluster_manager = ClusterManager.get_instance()

    def validate_job(self,job:Job):
        if job.required_cpu <= 0 or job.required_ram <= 0 or job.execution_time_seconds <= 0:
            raise Exception("Invalid job parameters")

        cluster = self.cluster_manager.check_available_clusters(job)

        if cluster is None:
            raise Exception("No cluster available to run the job")
        
    def submit_job(self, job: Job):
        self.validate_job(job)

        heapq.heappush(self.job_queue, job)


    def schedule_jobs(self,jobs : list[Job]):
        for job in jobs:
            self.submit_job(job)

        threads = []
        while self.job_queue:
            job = heapq.heappop(self.job_queue)
            cluster = self.cluster_manager.get_available_clusters(job)

            if cluster is None:
                print("requeueing job ",job.id)
                heapq.heappush(self.job_queue, job)
                time.sleep(1)
                continue

                
            t = threading.Thread(target=self.execute_job,args=(job,cluster))
            t.start()
            threads.append(t)


        for t in threads:            
            t.join()


    def execute_job(self,job: Job,cluster : Cluster):
        start = time.time()
        print(
            f"Job {job.id} "
            f"started on "
            f"{cluster.id}"
        )
        time.sleep(job.execution_time_seconds)
        end = time.time()
        cluster.release_resources(job)
        print(
            f"Job {job.id} "
            f"finished on "
            f"{cluster.id} "
            f"in {end - start:.2f} seconds"
        )

