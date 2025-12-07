from fastapi import FastAPI

import models  # noqa: F401
from router import router as course_router


app = FastAPI(title="EduTrack - Course Service")

app.include_router(course_router)


@app.get("/health")
def health():
    return {"status": "ok", "service": "course-service"}


