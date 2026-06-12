from pydantic import BaseModel, Field

DEFAULT_MESSAGE = {
    "insert": "Complete, insurence was inserted",
    "update": "Complete, insurence was updated",
    "delete": "Complete, insurence was deleted"
}

class insurancePredict(BaseModel):
    sex: bool
    smoker: bool
    region: str
    age: int
    bmi: float
    children: int
    price: float

class insuranceResp(BaseModel):
    id: int
    sex: bool
    smoker: bool
    region: str
    age: int
    bmi: float
    children: int
    price: float

class insuranceMessegeResp(BaseModel):
    message: str
    obj: insuranceResp