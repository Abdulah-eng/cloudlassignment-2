from fastapi import FastAPI

import models  # noqa: F401
from router import router as student_router


app = FastAPI(title="EduTrack - Student Service")

app.include_router(student_router)


@app.get("/health")
def health():
    return {"status": "ok", "service": "student-service"}


