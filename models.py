from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Faculty(Base):
    __tablename__ = "Faculty"
    id =Column(Integer, primary_key=True)
    name = Column(String) 

class Staff(Base):
    __tablename__ = "Staff"
    id = Column(Integer, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)

class FGroup(Base):
    __tablename__ = "FGroup"
    id = Column(Integer, primary_key=True)
    faculty_id = Column(Integer, ForeignKey("Faculty.id"))
    number= Column(Integer)

class Student(Base):
    __tablename__ = "Student"
    id = Column(Integer, primary_key=True)
    group_id = Column(Integer, ForeignKey("FGroup.id"))
    first_name = Column(String)
    last_name = Column(String)

class Exam(Base):
    __tablename__ = "Exam"
    id = Column(Integer, primary_key=True)
    staff_id = Column(Integer, ForeignKey("Staff.id"))
    discipline = Column(String)

class HR_record(Base):
    __tablename__ = "HR_record"
    id = Column(Integer, primary_key=True)
    staff_id = Column(Integer, ForeignKey("Staff.id"))
    faculty_id = Column(Integer, ForeignKey("Faculty.id"))
    position = Column(String)

class Exam_record(Base):
    __tablename__ = "Exam_record"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("Student.id"))
    exam_id = Column(Integer, ForeignKey("Exam.id"))
    grade = Column(Integer)
    date = Column(String)