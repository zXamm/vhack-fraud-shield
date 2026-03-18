# Real-Time Fraud Shield API
**V HACK 2026 Submission - Case Study 2 (Digital Trust)**
**Team:** Solo

## Overview
This project is a hybrid Fraud Detection Engine designed to protect unbanked digital wallet users. It combines a rule-based frontend gateway with a machine learning backend (XGBoost) to score transactions in real-time.

## Files Included
* `api.py`: The FastAPI server and AI deployment logic.
* `index.html`: The interactive Digital Wallet prototype.
* `fraud_model.json`: Our pre-trained XGBoost model (trained using SMOTE for class balancing).
* `requirements.txt`: Project dependencies.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Start the API server: `uvicorn api:app --reload`
3. Open `index.html` in any web browser to test the prototype.
