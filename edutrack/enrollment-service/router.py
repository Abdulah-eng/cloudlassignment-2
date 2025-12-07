from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import and_
from sqlalchemy.orm import Session

import models, schemas
from database import get_db


router = APIRouter(tags=["enrollments"])


@router.post(
    "/enroll",
    response_model=schemas.Enrollment,
    status_code=status.HTTP_201_CREATED,
)
def create_enrollment(
    enrollment_in: schemas.EnrollmentCreate,
    db: Session = Depends(get_db),
):
    existing = (
        db.query(models.Enrollment)
        .filter(
            and_(
                models.Enrollment.student_id == enrollment_in.student_id,
                models.Enrollment.course_id == enrollment_in.course_id,
            )
        )
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student already enrolled in this course",
        )
    enrollment = models.Enrollment(**enrollment_in.dict())
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment


@router.get(
    "/enrollments", response_model=List[schemas.Enrollment]
)
def list_enrollments(db: Session = Depends(get_db)):
    return db.query(models.Enrollment).all()


@router.get(
    "/enrollments/{enrollment_id}",
    response_model=schemas.Enrollment,
)
def get_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    enrollment = db.query(models.Enrollment).get(enrollment_id)
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found",
        )
    return enrollment


@router.delete(
    "/enrollments/{enrollment_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    enrollment = db.query(models.Enrollment).get(enrollment_id)
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found",
        )
    db.delete(enrollment)
    db.commit()
    return None


