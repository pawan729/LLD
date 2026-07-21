from cluster import Cluster
from cluster_manager import ClusterManager
from job import Job
from job_scheduler import JobScheduler


manager = (
    ClusterManager
    .get_instance()
)

manager.add_cluster(
    Cluster(
        "A",
        8,
        32
    )
)

manager.add_cluster(
    Cluster(
        "B",
        16,
        64
    )
)

jobs = [

    Job(
        "1",
        4,
        16,
        6,
        1
    ),

    Job(
        "2",
        2,
        8,
        9,
        2
    ),

    Job(
        "3",
        6,
        24,
        12,
        1
    )

]

scheduler = (
    JobScheduler()
)

scheduler.schedule_jobs(
    jobs
)