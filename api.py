from fastapi import FastAPI
from model_ia.model import predict_price, InsuranceIA
from router import router
from driver.driver_db import Base, engine

app = FastAPI()

app.include_router(router.router)

@app.get("/")
def index():
    return {
        "name": "kagari"
        }

@app.post("/insurance_IA")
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

# Base.metadata.create_all(engine)