from driver.driver_db import SessionLocal
from sqlalchemy.orm import Session
from models.Insurance import Insurance
from models.InsuranceIA import InsuranceIA
from model_ia.model import predict_price

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def insurance_constructor(data: InsuranceIA):
    return Insurance(
        sex = bool(data.sex),
        smoker = bool(data.smoker),
        region = data.region,
        age = int(data.age),
        bmi = data.bmi,
        children = int(data.children)
    )

def list_insurance(db: Session):
    return db.query(Insurance).all()

def search_insurance(id: int, db: Session):
    insurance: Insurance = db.query(Insurance).filter(Insurance.id == id).first()

    if not insurance:
        # raise HTTPException(status_code=404, detail="Registro no encontrado")
        insurance = Insurance()

    return insurance

def insert_insurance(data: InsuranceIA, db: Session):

    # print(data.region)
    price = predict_price(data)

    # insurance = Insurance(
    #     sex = bool(data.sex),
    #     smoker = bool(data.smoker),
    #     region = data.region,
    #     age = int(data.age),
    #     bmi = data.bmi,
    #     children = int(data.children),
    #     price = price
    # )

    insurance = insurance_constructor(data)
    insurance.price = price
    
    db.add(insurance)
    db.commit()
    db.refresh(insurance)

    return insurance

def update_insurance(id: int, data: InsuranceIA, db: Session):
    insurance: Insurance = db.query(Insurance).filter(Insurance.id == id).first()
    
    if insurance:
        # insurance_id = insurance.id
        price = predict_price(data)
        # insurance = insurance_constructor(data)
        insurance.sex = data.sex
        insurance.smoker = data.smoker
        insurance.region = data.region
        insurance.age = data.age
        insurance.bmi = data.bmi
        insurance.children = data.children
        insurance.price = price
        # insurance.id = insurance_id
        db.commit()
        db.refresh(insurance)
    else:
        insurance = Insurance()
    
    return insurance

def delete_insurance(id: int, db: Session):
    insurance: Insurance = db.query(Insurance).filter(Insurance.id == id).first()

    if insurance:
        db.delete(insurance)
        db.commit()
    else:
        insurance = Insurance()

    return insurance