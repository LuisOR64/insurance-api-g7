from sqlalchemy import Column, Integer, Float, String, Boolean
from driver.driver_db import Base

class Insurance(Base):
    __tablename__ = "insurance"
    
    id = Column(Integer, primary_key=True, index=True)
    sex = Column(Boolean, default=True, nullable=False)
    smoker = Column(Boolean, default=False, nullable=False)
    region = Column(String(10), nullable=False)
    # region_northeast: float = Field(ge=0, le=1)
    # region_northwest: float = Field(ge=0, le=1)
    # region_southeast: float = Field(ge=0, le=1)
    # region_southwest: float = Field(ge=0, le=1)
    age = Column(Integer, nullable=False)
    bmi = Column(Float, nullable=False)
    children = Column(Integer, nullable=False)
    price = Column(Float, nullable=True)