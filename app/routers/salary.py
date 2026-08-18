from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Salary, Employee  # Assuming your ORM models

router = APIRouter()

class SalaryCreate(BaseModel):
    employee_id: int
    base_salary: float
    bonus: float = 0
    deductions: float = 0

@router.post("/add")
def add_salary(salary: SalaryCreate, db: Session = Depends(get_db)):
    # Check if employee exists
    employee = db.query(Employee).filter(Employee.id == salary.employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    # Create salary record
    salary_record = Salary(
        employee_id=salary.employee_id,
        base_salary=salary.base_salary,
        bonus=salary.bonus,
        deductions=salary.deductions
    )
    db.add(salary_record)
    db.commit()
    db.refresh(salary_record)
    return {"msg": "Salary added", "salary_id": salary_record.id}

