import joblib
import numpy as np
import pandas as pd

from pydantic import BaseModel, Field
from typing import Literal, Annotated
from fastapi import FastAPI
from fastapi.responses import JSONResponse


# load the model and the scalar

model = joblib.load('Fastapi_and_Pydantic/ml_and_fastapi/logistic-clf.pkl')

scalar = joblib.load('Fastapi_and_Pydantic/ml_and_fastapi/scalar.pkl')

app = FastAPI()


# pydantic schema

class UserInput(BaseModel):

    sepal_length: Annotated[float, Field(..., gt = 0, description= "sepal length of the iris flower")]

    sepal_width: Annotated[float, Field(..., gt = 0, description= "sepal width of the iris flower")]

    petal_length: Annotated[float, Field(..., gt = 0, description= "petal length of the iris flower")]

    petal_width: Annotated[float, Field(..., gt = 0, description= "sepal width of the iris flower")]


# home endpoint
@app.get('/')
def home():
    return {'message': 'iris species predictor'}


MODEL_VERSION = '1.0.0' # ideally this will be from mlflow

# machine readable health check

@app.get('/health')
def health_check():
    return {
        'status': 'ok',
        'version': MODEL_VERSION,
        'model_loaded': model is not None
    }

# post endpoint for prediction

@app.post('/predict')
def predict_species(data: UserInput):

    df = pd.DataFrame({
        "sepal_length": [data.sepal_length],
        "sepal_width": [data.sepal_width],
        "petal_length": [data.petal_length],
        "petal_width": [data.petal_width]
    })


    scaled_data = scalar.transform(df)

    pred = model.predict(scaled_data)

    return JSONResponse(status_code = 200, content = {"species is":pred[0]})

    # return {'predicted_species': pred[0]}