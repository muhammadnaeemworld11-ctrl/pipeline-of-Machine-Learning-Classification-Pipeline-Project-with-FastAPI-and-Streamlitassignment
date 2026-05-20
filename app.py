from fastapi import FastAPI
import pickle
import pandas as pd

app = FastAPI()

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.get("/")
def welcome_message():
    # Fixed: Dictionary format correct kiya (key: value pair)
    return {"message": "Welcome to ML API"}

@app.post("/pred")
def pred(
    age: int,
    workclass: str,
    fnlwgt: int,
    education: str,
    educational_num: int,
    marital_status: str,
    occupation: str,       # Correctly received here
    relationship: str,
    race: str,
    gender: str,
    capital_gain: int,
    capital_loss: int,
    hours_per_week: int,
    native_country: str
):
    # Fixed: Added "occupation" and matched exact column names with dataset (- instead of _)
    data = pd.DataFrame({
        "age": [age],
        "workclass": [workclass],
        "fnlwgt": [fnlwgt],
        "education": [education],
        "educational-num": [educational_num],   # Changed to hyphen
        "marital-status": [marital_status],     # Changed to hyphen
        "occupation": [occupation],             # Added missing column here!
        "relationship": [relationship],
        "race": [race],
        "gender": [gender],
        "capital-gain": [capital_gain],         # Changed to hyphen
        "capital-loss": [capital_loss],         # Changed to hyphen
        "hours-per-week": [hours_per_week],     # Changed to hyphen
        "native-country": [native_country]       # Changed to hyphen
    })
    
    prediction = model.predict(data)

    if prediction[0] == 1:
        result = 1
        income_class = ">50K"
    else:
        result = 0
        income_class = "<=50K"

    return {"prediction": result, "income_class": income_class}
