from sqlalchemy.orm import Session
from . import models, schemas

def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_emp = models.Employee(**employee.dict())
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp

def get_employees(db: Session):
    return db.query(models.Employee).all()

def create_salary(db: Session, salary: schemas.SalaryBase):
    db_sal = models.Salary(**salary.dict())
    db.add(db_sal)
    db.commit()
    db.refresh(db_sal)
    return db_sal

def create_payslip(db: Session, payslip: schemas.PayslipBase):
    db_ps = models.Payslip(**payslip.dict())
    db.add(db_ps)
    db.commit()
    db.refresh(db_ps)
    return db_ps
from datetime import datetime
from .utils import calculate_tax

def generate_payslip(db: Session, employee_id: int, month: str, year: int):
    # Fetch salary info for employee
    salary = db.query(models.Salary).filter(models.Salary.employee_id == employee_id).first()
    if not salary:
        raise Exception("Salary details not found for employee")

    total_salary = float(salary.base_salary) + float(salary.bonus) - float(salary.deductions)
    tax = calculate_tax(total_salary)
    net_salary = total_salary - tax

    payslip = models.Payslip(
        employee_id=employee_id,
        month=month,
        year=year,
        total_salary=total_salary,
        tax_deducted=tax,
        net_salary=net_salary,
        generated_on=datetime.now()
    )
    db.add(payslip)
    db.commit()
    db.refresh(payslip)
    return payslip

