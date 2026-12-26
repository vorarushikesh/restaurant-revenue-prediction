from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
import pandas as pd
import pickle

app = FastAPI()

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.get('/')
def home():
    return {'message': 'Hello'}

@app.post('/predict')
def predict_revenue(data: UserInput):
    input_df = pd.DataFrame([data.model_dump()])
    
    try:
        prediction = model.predict(input_df)
        return JSONResponse(status_code=200, content={'response': round(float(prediction[0]), 2)})
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})