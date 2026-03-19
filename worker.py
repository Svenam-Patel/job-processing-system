import threading
import time
import json
from queue import Queue

task_queue = Queue()
jobs = {}

def save_jobs():
    with open("jobs.json", "w") as f:
        json.dump(jobs, f, indent=4)

def worker():
    while True:
        job_id, data = task_queue.get()

        jobs[job_id]["status"] = "processing"
        save_jobs()

        time.sleep(3)

        # ALWAYS SUCCESS (for demo)
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["result"] = f"{data} completed successfully"

        save_jobs()
        task_queue.task_done()

threading.Thread(target=worker, daemon=True).start()