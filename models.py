from enum import Enum
from datetime import datetime
from pydantic import BaseModel

class JobStatus(str, Enum):
    queued = "queued"
    processing = "processing"
    done = "done"

class Job(BaseModel):
    id: int
    file_path: str
    status: JobStatus
    transcript: str | None = None
    created_at: datetime
