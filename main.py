from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles  # <-- Import this
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib
import numpy as np

# --- 1. Initialize the App ---
app = FastAPI(title="California House Price Predictor API")

# --- 2. Mount the Static Files Directory ---
# This is the crucial line!
# It tells FastAPI to serve all files from the 'static' directory
# at the URL path '/static'
app.mount("/static", StaticFiles(directory="static"), name="static")


# --- 3. Load the Model ---
try:
    model = joblib.load('model.joblib')
    print("Model loaded successfully.")
except FileNotFoundError:
    print("Error: 'model.joblib' not found. Run train.py first.")
    model = None

# --- 4. Define the Input Data Shape (for the /predict API) ---
class HouseFeatures(BaseModel):
    avg_rooms: float
    med_income: float
    
    class Config:
        json_schema_extra = {
            "example": {"avg_rooms": 6.2, "med_income": 8.3}
        }

# --- 5. Define Endpoints ---

# This endpoint serves our main 'index.html' page
@app.get("/", response_class=FileResponse)
async def read_root():
    return "index.html"

# This API endpoint is UNCHANGED.
# Our new 'script.js' file will call this.
@app.post("/predict")
def predict_price(features: HouseFeatures):
    if model is None:
        return {"error": "Model not loaded."}
        
    try:
        input_data = np.array([[features.avg_rooms, features.med_income]])
        prediction = model.predict(input_data)
        return {"predicted_price": prediction[0]}
    except Exception as e:
        return {"error": str(e)}