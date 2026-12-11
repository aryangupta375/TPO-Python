"""University DB - FastAPI CRUD app (SQLite + SQLAlchemy).
Run:  uvicorn main:app --reload      Docs: http://127.0.0.1:8000/docs
"""
from typing import List, Optional
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import ForeignKey, UniqueConstraint, create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

# ---------- DB setup ----------
engine = create_engine("sqlite:///university.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------- Models (tables) ----------
class Department(Base):
    __tablename__ = "departments"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    hod: Mapped[Optional[str]]


class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    year: Mapped[int] = mapped_column(default=1)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))


class Course(Base):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(unique=True)
    title: Mapped[str]
    credits: Mapped[int] = mapped_column(default=3)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))


class Enrollment(Base):
    __tablename__ = "enrollments"
    __table_args__ = (UniqueConstraint("student_id", "course_id"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"))
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id"))
    grade: Mapped[Optional[str]]


Base.metadata.create_all(engine)


# ---------- Schemas (request/response) ----------
class DepartmentIn(BaseModel):
    name: str
    hod: Optional[str] = None

class DepartmentOut(DepartmentIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


class StudentIn(BaseModel):
    name: str
    email: str
    year: int = 1
    department_id: int

class StudentOut(StudentIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


class CourseIn(BaseModel):
    code: str
    title: str
    credits: int = 3
    department_id: int

class CourseOut(CourseIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


class EnrollmentIn(BaseModel):
    student_id: int
    course_id: int
    grade: Optional[str] = None

class EnrollmentOut(EnrollmentIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


# ---------- Helpers ----------
def get_or_404(db: Session, model, obj_id: int):
    obj = db.get(model, obj_id)
    if not obj:
        raise HTTPException(404, f"{model.__name__} {obj_id} not found")
    return obj


def check_fk(db: Session, model, obj_id: int):
    if not db.get(model, obj_id):
        raise HTTPException(400, f"{model.__name__} {obj_id} does not exist")


def save(db: Session, obj=None):
    try:
        if obj is not None:
            db.add(obj)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Duplicate or invalid data (unique/foreign key violation)")
    if obj is not None:
        db.refresh(obj)
    return obj


app = FastAPI(title="University API")


# ---------- Departments ----------
@app.post("/departments", response_model=DepartmentOut, status_code=201, tags=["Departments"])
def create_department(data: DepartmentIn, db: Session = Depends(get_db)):
    return save(db, Department(**data.model_dump()))

@app.get("/departments", response_model=List[DepartmentOut], tags=["Departments"])
def list_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@app.get("/departments/{dept_id}", response_model=DepartmentOut, tags=["Departments"])
def get_department(dept_id: int, db: Session = Depends(get_db)):
    return get_or_404(db, Department, dept_id)

@app.put("/departments/{dept_id}", response_model=DepartmentOut, tags=["Departments"])
def update_department(dept_id: int, data: DepartmentIn, db: Session = Depends(get_db)):
    obj = get_or_404(db, Department, dept_id)
    for k, v in data.model_dump().items():
        setattr(obj, k, v)
    return save(db, obj)

@app.delete("/departments/{dept_id}", status_code=204, tags=["Departments"])
def delete_department(dept_id: int, db: Session = Depends(get_db)):
    obj = get_or_404(db, Department, dept_id)
    if db.query(Student).filter_by(department_id=dept_id).first() or \
       db.query(Course).filter_by(department_id=dept_id).first():
        raise HTTPException(409, "Department still has students/courses")
    db.delete(obj)
    db.commit()


# ---------- Students ----------
@app.post("/students", response_model=StudentOut, status_code=201, tags=["Students"])
def create_student(data: StudentIn, db: Session = Depends(get_db)):
    check_fk(db, Department, data.department_id)
    return save(db, Student(**data.model_dump()))

@app.get("/students", response_model=List[StudentOut], tags=["Students"])
def list_students(department_id: Optional[int] = None, year: Optional[int] = None,
                  skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    q = db.query(Student)
    if department_id:
        q = q.filter_by(department_id=department_id)
    if year:
        q = q.filter_by(year=year)
    return q.offset(skip).limit(limit).all()

@app.get("/students/{student_id}", response_model=StudentOut, tags=["Students"])
def get_student(student_id: int, db: Session = Depends(get_db)):
    return get_or_404(db, Student, student_id)

@app.put("/students/{student_id}", response_model=StudentOut, tags=["Students"])
def update_student(student_id: int, data: StudentIn, db: Session = Depends(get_db)):
    obj = get_or_404(db, Student, student_id)
    check_fk(db, Department, data.department_id)
    for k, v in data.model_dump().items():
        setattr(obj, k, v)
    return save(db, obj)

@app.delete("/students/{student_id}", status_code=204, tags=["Students"])
def delete_student(student_id: int, db: Session = Depends(get_db)):
    obj = get_or_404(db, Student, student_id)
    db.query(Enrollment).filter_by(student_id=student_id).delete()
    db.delete(obj)
    db.commit()


# ---------- Courses ----------
@app.post("/courses", response_model=CourseOut, status_code=201, tags=["Courses"])
def create_course(data: CourseIn, db: Session = Depends(get_db)):
    check_fk(db, Department, data.department_id)
    return save(db, Course(**data.model_dump()))

@app.get("/courses", response_model=List[CourseOut], tags=["Courses"])
def list_courses(department_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(Course)
    if department_id:
        q = q.filter_by(department_id=department_id)
    return q.all()

@app.get("/courses/{course_id}", response_model=CourseOut, tags=["Courses"])
def get_course(course_id: int, db: Session = Depends(get_db)):
    return get_or_404(db, Course, course_id)

@app.put("/courses/{course_id}", response_model=CourseOut, tags=["Courses"])
def update_course(course_id: int, data: CourseIn, db: Session = Depends(get_db)):
    obj = get_or_404(db, Course, course_id)
    check_fk(db, Department, data.department_id)
    for k, v in data.model_dump().items():
        setattr(obj, k, v)
    return save(db, obj)

@app.delete("/courses/{course_id}", status_code=204, tags=["Courses"])
def delete_course(course_id: int, db: Session = Depends(get_db)):
    obj = get_or_404(db, Course, course_id)
    db.query(Enrollment).filter_by(course_id=course_id).delete()
    db.delete(obj)
    db.commit()


# ---------- Enrollments (student <-> course) ----------
@app.post("/enrollments", response_model=EnrollmentOut, status_code=201, tags=["Enrollments"])
def enroll(data: EnrollmentIn, db: Session = Depends(get_db)):
    check_fk(db, Student, data.student_id)
    check_fk(db, Course, data.course_id)
    return save(db, Enrollment(**data.model_dump()))

@app.get("/enrollments", response_model=List[EnrollmentOut], tags=["Enrollments"])
def list_enrollments(student_id: Optional[int] = None, course_id: Optional[int] = None,
                     db: Session = Depends(get_db)):
    q = db.query(Enrollment)
    if student_id:
        q = q.filter_by(student_id=student_id)
    if course_id:
        q = q.filter_by(course_id=course_id)
    return q.all()

@app.put("/enrollments/{enr_id}", response_model=EnrollmentOut, tags=["Enrollments"])
def update_grade(enr_id: int, data: EnrollmentIn, db: Session = Depends(get_db)):
    obj = get_or_404(db, Enrollment, enr_id)
    obj.grade = data.grade
    return save(db, obj)

@app.delete("/enrollments/{enr_id}", status_code=204, tags=["Enrollments"])
def unenroll(enr_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Enrollment, enr_id))
    db.commit()