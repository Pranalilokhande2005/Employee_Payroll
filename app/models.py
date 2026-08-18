from sqlalchemy import Column, Integer, String, Date, ForeignKey, DECIMAL, DateTime
from sqlalchemy.orm import relationship
from .database import Base

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    department = Column(String)
    designation = Column(String)
    date_joined = Column(Date)
    salaries = relationship("Salary", back_populates="employee", cascade="all, delete")
    payslips = relationship("Payslip", back_populates="employee", cascade="all, delete")

class Salary(Base):
    __tablename__ = "salaries"
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    base_salary = Column(DECIMAL(10, 2))
    bonus = Column(DECIMAL(10, 2))
    deductions = Column(DECIMAL(10, 2))
    employee = relationship("Employee", back_populates="salaries")

class Payslip(Base):
    __tablename__ = "payslips"
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    month = Column(String)
    year = Column(Integer)
    total_salary = Column(DECIMAL(10, 2))
    tax_deducted = Column(DECIMAL(10, 2))
    net_salary = Column(DECIMAL(10, 2))
    generated_on = Column(DateTime)
    employee = relationship("Employee", back_populates="payslips")

