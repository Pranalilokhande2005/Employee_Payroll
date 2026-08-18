from fastapi import FastAPI
from .database import engine, Base
from .routers import employee, salary, payslip

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(employee.router)
app.include_router(salary.router)
app.include_router(payslip.router)
app.include_router(salary.router, prefix="/salary")

