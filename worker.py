import threading
import time
from db import get_next_queued_job
from models import JobStatus

def worker_loop():
    while True:
        job = get_next_queued_job()
        
        if job:
            print(f"[Worker] Processing job {job.id}...")

            time.sleep(3)

            job.transcript = f"Transcript for file {job.file_path}"
            job.status = JobStatus.done

            print(f"[Worker] Completed job {job.id}")
        else:
            time.sleep(1)


def start_worker():
    thread = threading.Thread(target=worker_loop, daemon=True)
    thread.start()
    print("[Worker] Background worker started")
