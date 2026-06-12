from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.Insurance import Insurance
from models.InsuranceIA import InsuranceIA
from driver.driver import get_db
from driver.driver import insert_insurance, list_insurance, search_insurance, update_insurance, delete_insurance, predict_price
from models.schemas import insuranceResp, insurancePredict, insuranceMessegeResp, DEFAULT_MESSAGE

router = APIRouter(
    prefix="/insurance",
    tags=["Insurance"]
)

@router.post("/predict", response_model = insurancePredict)
def insurance_IA(insuranceIA: InsuranceIA):
    price = predict_price(insuranceIA)

    return {
        "sex": insuranceIA.sex,
        "smoker": insuranceIA.smoker,
        "region": insuranceIA.region,
        "age": insuranceIA.age,
        "bmi": insuranceIA.bmi,
        "children": insuranceIA.children, 
        "price": price
    }

@router.post("/", response_model = insuranceMessegeResp)
def make_insurance(data: InsuranceIA, db: Session = Depends(get_db)):    
    insurance: Insurance = insert_insurance(data, db)
    return {
        "message": DEFAULT_MESSAGE["insert"],
        "obj": insurance
    }

@router.get("/", response_model = list[insuranceResp])
def get_list_insurance(db: Session = Depends(get_db)):
    return list_insurance(db)

@router.get("/{id}", response_model = insuranceResp)
def get_insurance_byid(id:int, db: Session = Depends(get_db)):
    return search_insurance(id, db)

@router.put("/{id}", response_model = insuranceMessegeResp)
def update_insurance_dat(id: int, data: InsuranceIA, db: Session = Depends(get_db)):
    return {
        "message": DEFAULT_MESSAGE["update"],
        "obj": update_insurance(id, data, db)
    }

@router.delete("/{id}", response_model = insuranceMessegeResp)
def delete_insurance_dat(id: int, db: Session = Depends(get_db)):
    return {
        "message": DEFAULT_MESSAGE["delete"],
        "obj": delete_insurance(id, db)
    }

