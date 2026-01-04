from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
from sklearn.linear_model import LogisticRegression, LinearRegression

from burnout_index import calculate_burnout_index

app = FastAPI(
    title="StudyPulse AI API",
    description="Backend for predicting student burnout and academic performance",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


df = pd.read_csv("student_data.csv")

X = df.drop(["burnout", "test_score"], axis=1)
y_burnout = df["burnout"]
y_score = df["test_score"]

burnout_model = LogisticRegression(max_iter=1000)
burnout_model.fit(X, y_burnout)

score_model = LinearRegression()
score_model.fit(X, y_score)

class StudentInput(BaseModel):
    study_hours: float
    sleep_hours: float
    screen_time: float
    attendance: int
    assignment_delay: int
    mood: int
@app.get("/")
def home():
    return {"message": "StudyPulse AI backend is running 🚀"}

@app.post("/analyze")
def analyze_student(data: StudentInput):
    input_data = [[
        data.study_hours,
        data.sleep_hours,
        data.screen_time,
        data.attendance,
        data.assignment_delay,
        data.mood
    ]]

    burnout_prediction = int(burnout_model.predict(input_data)[0])
    predicted_score = float(score_model.predict(input_data)[0])

    burnout_index = calculate_burnout_index(data.dict())

    if burnout_index < 1:
        risk = "Low"
    elif burnout_index < 2:
        risk = "Medium"
    else:
        risk = "High"

    return {
        "predicted_score": round(predicted_score, 2),
        "burnout_prediction": burnout_prediction,
        "burnout_index": burnout_index,
        "risk_level": risk
    }
