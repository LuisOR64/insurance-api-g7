from pydantic import BaseModel, Field
from typing import Literal

class InsuranceIA(BaseModel):
    sex: float = Field(ge=0, le=1)
    smoker: float = Field(ge=0, le=1)
    region: Literal["northeast", "northwest", "southeast", "southwest"]
    # region_northeast: float = Field(ge=0, le=1)
    # region_northwest: float = Field(ge=0, le=1)
    # region_southeast: float = Field(ge=0, le=1)
    # region_southwest: float = Field(ge=0, le=1)
    age: float = Field(ge=1, le=150)
    bmi: float = Field(ge=1)
    children: float = Field(ge=1)