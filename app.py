from fastapi import FastAPI
from fastapi.responses import JSONResponse
import numpy as np
import json
from schema.user_input import UserInput
from model.predict import predict_output, model, MODEL_VERSION
from schema.pydantic_response import PredictionResponse

app = FastAPI()

#human readable
@app.get('/')
def home():
   return {
      'message': 'Insurance Premium Prediction API'
   }


#machine readable
@app.get('/health')
def health_check():
   return {
      'status': 'OK',
      'version': MODEL_VERSION,
      'model_loaded': model is not None
   }

@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):
   user_input = {
      'income_lpa': [data.income_lpa],
      'bmi': [data.bmi],
      'city_tier': [data.city_tier],
      'occupation': [data.occupation],
      'lifestyle_risk': [data.lifestyle_risk],
      'age_group': [data.age_group]
   }
   
   try:
      prediction = predict_output(user_input)

      return JSONResponse(status_code=200, content={'response': prediction})
   
   except Exception as e:
      return JSONResponse(status_code=500, content = str(e))
   

