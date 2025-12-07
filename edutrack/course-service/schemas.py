from typing import Optional

from pydantic import BaseModel


class CourseBase(BaseModel):
    title: str
    description: str
    credits: int


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    credits: Optional[int] = None


class Course(CourseBase):
    id: int

    class Config:
        orm_mode = True


