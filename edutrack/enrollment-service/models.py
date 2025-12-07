from sqlalchemy import Column, ForeignKey, Integer

from database import Base, engine


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False, index=True)


# Create tables
#Base.metadata.create_all(bind=engine)


