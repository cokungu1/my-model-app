from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

# We define what the input data should look like
class InputData(BaseModel):
    feature1: float
    feature2: float

@app.get("/")
def home():
    return {"message": "The API is alive! No model file needed yet."}

@app.post("/predict")
def predict(data: InputData):
    # This is "Mock Logic" - we are just adding numbers to test the connection
    fake_prediction = data.feature1 + data.feature2
    
    return {
        "prediction": fake_prediction,
        "status": "Success (using mock logic)"
    }

# This helps run it easily
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001) # Changed to 8001 to avoid conflict with frontend on 8000
