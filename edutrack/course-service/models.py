from sqlalchemy import Column, Integer, String

from database import Base, engine


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    credits = Column(Integer, nullable=False)


# Create tables
Base.metadata.create_all(bind=engine)


