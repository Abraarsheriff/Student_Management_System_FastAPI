from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, Employee, Department, Project, EmployeeProject
from model import (
    StudentDetails, StudentaddDetails,
    DepartmentDetails, DepartmentaddDetails,
    ProjectDetails, ProjectaddDetails,
    StudentProjectDetails, StudentProjectaddDetails
)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# === STUDENT ENDPOINTS ===
@app.post("/post_students", response_model=StudentaddDetails)
def create_student(data: StudentDetails, db: Session = Depends(get_db)):
    new_student = Employee(**data.model_dump()) # Note: database.py still calls this 'Employee'
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

@app.get("/get_students", response_model=list[StudentaddDetails])
def read_students(db: Session = Depends(get_db)):
    return db.query(Employee).all()

@app.put("/update_students/{id}", response_model=StudentaddDetails)
def update_student(id: int, data: StudentDetails, db: Session = Depends(get_db)):
    student = db.query(Employee).filter(Employee.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    for key, value in data.model_dump().items():
        setattr(student, key, value)
    db.commit()
    return student

@app.delete("/delete_students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Employee).filter(Employee.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted"}

# === DEPARTMENT ENDPOINTS ===
@app.post("/post_departments", response_model=DepartmentaddDetails)
def create_department(data: DepartmentDetails, db: Session = Depends(get_db)):
    new_dept = Department(**data.model_dump())
    db.add(new_dept)
    db.commit()
    db.refresh(new_dept)
    return new_dept

@app.get("/get_departments", response_model=list[DepartmentaddDetails])
def read_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@app.put("/update_departments/{id}", response_model=DepartmentaddDetails)
def update_department(id: int, data: DepartmentDetails, db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    for key, value in data.model_dump().items():
        setattr(dept, key, value)
    db.commit()
    return dept

@app.delete("/delete_departments/{id}")
def delete_department(id: int, db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    db.delete(dept)
    db.commit()
    return {"message": "Department deleted"}

# === PROJECT ENDPOINTS ===
@app.post("/post_projects", response_model=ProjectaddDetails)
def create_project(data: ProjectDetails, db: Session = Depends(get_db)):
    new_proj = Project(**data.model_dump())
    db.add(new_proj)
    db.commit()
    db.refresh(new_proj)
    return new_proj

@app.get("/get_projects", response_model=list[ProjectaddDetails])
def read_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()

@app.put("/update_projects/{id}", response_model=ProjectaddDetails)
def update_project(id: int, data: ProjectDetails, db: Session = Depends(get_db)):
    proj = db.query(Project).filter(Project.id == id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    for key, value in data.model_dump().items():
        setattr(proj, key, value)
    db.commit() # Fixed: was db.comment()
    return proj

@app.delete("/delete_projects/{id}")
def delete_project(id: int, db: Session = Depends(get_db)):
    proj = db.query(Project).filter(Project.id == id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(proj)
    db.commit()
    return {"message": "Project deleted"}

# === STUDENT-PROJECT ENDPOINTS ===
@app.post("/post_student-projects", response_model=StudentProjectaddDetails)
def create_student_project(data: StudentProjectDetails, db: Session = Depends(get_db)):
    new_assign = EmployeeProject(**data.model_dump())
    db.add(new_assign)
    db.commit()
    db.refresh(new_assign)
    return new_assign

@app.get("/get_student-projects", response_model=list[StudentProjectaddDetails])
def read_student_projects(db: Session = Depends(get_db)):
    return db.query(EmployeeProject).all()

@app.put("/update_student-projects/{id}", response_model=StudentProjectaddDetails)
def update_student_project(id: int, data: StudentProjectDetails, db: Session = Depends(get_db)):
    assign = db.query(EmployeeProject).filter(EmployeeProject.id == id).first()
    if not assign:
        raise HTTPException(status_code=404, detail="Assignment not found")
    for key, value in data.model_dump().items():
        setattr(assign, key, value)
    db.commit()
    return assign

@app.delete("/delete_student-projects/{id}")
def delete_student_project(id: int, db: Session = Depends(get_db)):
    assign = db.query(EmployeeProject).filter(EmployeeProject.id == id).first()
    if not assign:
        raise HTTPException(status_code=404, detail="Assignment not found")
    db.delete(assign)
    db.commit()
    return {"message": "Assignment deleted"}
