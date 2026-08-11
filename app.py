import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="Enterprise Wine AI API")

# Model load karna
model = joblib.load("models/wine_model.pkl")

# Dataset se exact training column names uthana (Zero Error Guarantee)
df_sample = pd.read_csv("wine_dataset.csv")
FEATURE_NAMES = list(df_sample.columns[:-1])

# Static files mount karna
app.mount("/static", StaticFiles(directory="static"), name="static")

class WineInput(BaseModel):
    alcohol: float
    malic_acid: float
    ash: float
    alcalinity_of_ash: float
    magnesium: float
    total_phenols: float
    flavanoids: float
    nonflavanoid_phenols: float
    proanthocyanins: float
    color_intensity: float
    hue: float
    od280: float
    proline: float

@app.get("/")
def serve_home():
    return FileResponse("templates/index.html")

@app.post("/api/predict")
def predict_wine(data: WineInput):
    try:
        # Incoming values ko exact CSV wale column names ke sath DataFrame banana
        values = [
            data.alcohol, data.malic_acid, data.ash, data.alcalinity_of_ash,
            data.magnesium, data.total_phenols, data.flavanoids, 
            data.nonflavanoid_phenols, data.proanthocyanins, 
            data.color_intensity, data.hue, data.od280, data.proline
        ]
        
        df = pd.DataFrame([values], columns=FEATURE_NAMES)
        
        prediction = model.predict(df)[0]
        return {"status": "success", "prediction": int(prediction)}
    except Exception as e:
        return {"status": "error", "message": str(e)}