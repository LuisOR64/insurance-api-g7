import joblib
import numpy as np
import sklearn
from models.InsuranceIA import InsuranceIA

loaded_model = joblib.load('model_ia/model/model.pkl')
loaded_scaler_X = joblib.load('model_ia/model/scaler_X.pkl')
loaded_scaler_y = joblib.load('model_ia/model/scaler_y.pkl')

def predict_price(insuranceIA:InsuranceIA) -> float:
    
    region_northeast = 1.0 if str(insuranceIA.region) == "northeast" else 0.0
    region_northwest = 1.0 if str(insuranceIA.region) == "northwest" else 0.0
    region_southeast = 1.0 if str(insuranceIA.region) == "southeast" else 0.0
    region_southwest = 1.0 if str(insuranceIA.region) == "southwest" else 0.0

    input_data = np.array([insuranceIA.sex, insuranceIA.smoker, region_northeast, region_northwest, region_southeast, region_southwest, insuranceIA.age, insuranceIA.bmi, insuranceIA.children]).reshape(1, -1)

    input_scaled = loaded_scaler_X.transform(input_data)

    predicted_charge_scaled = loaded_model.predict(input_scaled)

    predicted_charge = loaded_scaler_y.inverse_transform(predicted_charge_scaled.reshape(-1, 1))

    return predicted_charge[0][0]