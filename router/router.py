from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.Insurance import Insurance
from models.InsuranceIA import InsuranceIA
from driver.driver import get_db
from driver.driver import insert_insurance, list_insurance, search_insurance, update_insurance, delete_insurance, predict_price

# from schemas import (
#     HousingCreate,
#     HousingPredictionResponse,
#     HousingResponse
# )

router = APIRouter(
    prefix="/insurance",
    tags=["Insurance"]
)
        
# @router.post("/price",response_model=HousingPredictionResponse)
# def housing_price(data: HousingCreate):
#     price = predict_price(data.rooms)

#     return {
#         "message": "precio predicho",
#         "habitaciones": data.rooms,
#         "precio": price
#     }
    
@router.post("/predict")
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

@router.post("/")
def make_insurance(data: InsuranceIA, db: Session = Depends(get_db)):    
    insurance: Insurance = insert_insurance(data, db)
    return insurance

@router.get("/")
def get_list_insurance(db: Session = Depends(get_db)):
    return list_insurance(db)

@router.get("/{id}")
def get_insurance_byid(id:int, db: Session = Depends(get_db)):
    return search_insurance(id, db)

@router.put("/{id}")
def update_insurance_dat(id: int, data: InsuranceIA, db: Session = Depends(get_db)):
    return update_insurance(id, data, db)

@router.delete("/{id}")
def delete_insurance_dat(id: int, db: Session = Depends(get_db)):
    return delete_insurance(id, db)
