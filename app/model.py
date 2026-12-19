import joblib
import numpy as np
import json

model = joblib.load("ml/customer_purchase_model.pkl")

def predict_customer(data):
    features = np.array([[
        data.age,
        data.salary,
        data.visits,
        data.previous_purchases
    ]])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    return {
        "prediction": int(prediction),
        "probability": round(float(probability), 4)
    }
