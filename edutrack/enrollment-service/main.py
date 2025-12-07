from fastapi import FastAPI

import models  # noqa: F401
from router import router as enrollment_router


app = FastAPI(title="EduTrack - Enrollment Service")

app.include_router(enrollment_router)


@app.get("/health")
def health():
    return {"status": "ok", "service": "enrollment-service"}


