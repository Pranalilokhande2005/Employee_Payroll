
from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional

class EmployeeBase(BaseModel):
    name: str
    email: str
    department: str
    designation: str
    date_joined: date

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    class Config:
        orm_mode = True

class SalaryBase(BaseModel):
    employee_id: int
    base_salary: float
    bonus: float
    deductions: float

class Salary(SalaryBase):
    id: int
    class Config:
        orm_mode = True

class PayslipBase(BaseModel):
    employee_id: int
    month: str
    year: int
    total_salary: float
    tax_deducted: float
    net_salary: float
    generated_on: datetime

class Payslip(PayslipBase):
    id: int
    class Config:
        orm_mode = True
