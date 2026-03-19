from flask import Flask, request, jsonify, send_file
import uuid
import json
from worker import task_queue, jobs

app = Flask(__name__)

# Load saved jobs
try:
    with open("jobs.json", "r") as f:
        jobs.update(json.load(f))
except:
    pass

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json.get("data")
    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "status": "queued",
        "result": None
    }

    task_queue.put((job_id, data))

    return jsonify({"job_id": job_id})

@app.route("/status/<job_id>")
def status(job_id):
    return jsonify(jobs.get(job_id, {"error": "Invalid job ID"}))

@app.route("/all-jobs")
def all_jobs():
    return jsonify(jobs)

if __name__ == "__main__":
    app.run(debug=True)