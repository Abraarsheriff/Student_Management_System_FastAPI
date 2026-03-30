from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey, Float
from sqlalchemy.orm import sessionmaker, DeclarativeBase, relationship

# Renamed DB file to match the new context
SQLALCHEMY_DATABASE_URL = "sqlite:///./student_management.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

class Employee(Base): # Keeping name 'Employee' so main.py doesn't break, but table is 'Students'
    __tablename__ = 'Students'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True) 
    department_id = Column(Integer, ForeignKey("Departments.id"))
    marks = Column(Integer) # Changed from Float to Integer to match model.py
    date_of_joining = Column(Date, nullable=True)
    
    department = relationship("Department", back_populates="employees")
    projects = relationship("EmployeeProject", back_populates="employee")

class Department(Base):
    __tablename__ = 'Departments'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True, unique=True)
    teacher = Column(String) # Changed from 'manager' to 'teacher' to match model.py
    location = Column(String)
    
    employees = relationship("Employee", back_populates="department")

class Project(Base):
    __tablename__ = 'Projects'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    description = Column(String)
    start_date = Column(Date)
    end_date = Column(Date, nullable=True)
    marks = Column(Integer) # Changed from 'budget' to 'marks' to match model.py
    
    employees = relationship("EmployeeProject", back_populates="project")

class EmployeeProject(Base):
    __tablename__ = 'StudentsProjects'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("Students.id"))  # Change this from employee_id
    project_id = Column(Integer, ForeignKey("Projects.id"))
    role = Column(String)
    hours_per_week = Column(Integer)
    
    employee = relationship("Employee", back_populates="projects")
    project = relationship("Project", back_populates="employees")

Base.metadata.create_all(bind=engine)
