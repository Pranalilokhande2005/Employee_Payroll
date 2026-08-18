from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..crud import generate_payslip

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/payslips/generate/")
def create_payslip(employee_id: int, month: str, year: int, db: Session = Depends(get_db)):
    try:
        payslip = generate_payslip(db, employee_id, month, year)
        return payslip
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

