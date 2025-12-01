from threading import Lock
from datetime import datetime
from models import Job, JobStatus

jobs: list[Job] = []

job_id_counter = 1

db_lock = Lock()

def create_job(file_path: str) -> Job:
    global job_id_counter

    with db_lock:  
        job = Job(
            id=job_id_counter,
            file_path=file_path,
            status=JobStatus.queued,
            transcript=None,
            created_at=datetime.utcnow()
        )
        jobs.append(job)
        job_id_counter += 1
        return job


def get_job(job_id: int) -> Job | None:
    for job in jobs:
        if job.id == job_id:
            return job
    return None


def get_next_queued_job() -> Job | None:
    with db_lock:
        for job in jobs:
            if job.status == JobStatus.queued:
                job.status = JobStatus.processing
                return job
    return None
