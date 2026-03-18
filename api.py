from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import xgboost as xgb
import numpy as np

# Initialize the API
app = FastAPI(title="Real-Time Fraud Shield API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the core AI engine (the Booster) directly to bypass the wrapper bug!
booster = xgb.Booster()
booster.load_model("fraud_model.json")

# Define what the incoming transaction data looks like
class TransactionData(BaseModel):
    features: list[float] 

@app.post("/evaluate_risk")
def evaluate(transaction: TransactionData):
    # 1. Convert the incoming list of numbers into a 2D NumPy array
    input_data = np.array(transaction.features).reshape(1, -1)
    
    # 2. Package it and forcefully apply the EXACT feature names the AI remembers!
    dmatrix = xgb.DMatrix(input_data, feature_names=booster.feature_names)
    
    # 3. Predict the probability of fraud (returns a decimal between 0 and 1)
    # Cast to float() so FastAPI can convert it to JSON properly
    fraud_probability = float(booster.predict(dmatrix)[0])
    
    # Real-Time Anomaly Scoring logic
    if fraud_probability > 0.80:
        action = "Block"
    elif fraud_probability > 0.40:
        action = "Flag"
    else:
        action = "Approve"
        
    # Send the decision back to the digital wallet
    return {
        "risk_score": fraud_probability,
        "recommended_action": action
    }