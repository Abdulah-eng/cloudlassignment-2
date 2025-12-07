from sqlalchemy import Column, Integer, String

from database import Base, engine


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    age = Column(Integer, nullable=False)


# Create tables
Base.metadata.create_all(bind=engine)


