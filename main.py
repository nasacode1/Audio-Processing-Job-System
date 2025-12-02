from fastapi import FastAPI, UploadFile, File, HTTPException
import os
from db import create_job, get_job
from worker import start_worker

app = FastAPI()

AUDIO_DIR = "audio_files"
os.makedirs(AUDIO_DIR, exist_ok=True)

@app.get("/")
def home():
    return {"message": "Audio job system running"}
 
@app.on_event("startup")
def startup_event():
    start_worker()

@app.post("/upload-audio")
async def upload_audio(file: UploadFile = File(...)):
    file_path = os.path.join(AUDIO_DIR, file.filename)
    
    with open(file_path, "wb") as f:
        f.write(await file.read())

    job = create_job(file_path)

    return {"job_id": job.id, "status": job.status}


@app.get("/job-status/{job_id}")
def job_status(job_id: int):
    job = get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status,
        "transcript": job.transcript
    }
