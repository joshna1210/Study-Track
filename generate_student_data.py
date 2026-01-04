import pandas as pd
import numpy as np

# Keep results consistent
np.random.seed(42)

DAYS = 120  # Number of student records

data = {
    "study_hours": np.random.normal(4, 1.2, DAYS).clip(0, 10),
    "sleep_hours": np.random.normal(7, 1, DAYS).clip(3, 9),
    "screen_time": np.random.normal(5, 1.5, DAYS).clip(1, 10),
    "attendance": np.random.randint(60, 100, DAYS),
    "assignment_delay": np.random.randint(0, 120, DAYS),
    "mood": np.random.randint(1, 6, DAYS),
}

df = pd.DataFrame(data)

# Burnout label (classification)
df["burnout"] = (
    (df["sleep_hours"] < 6) &
    (df["screen_time"] > 6) &
    (df["study_hours"] < 3)
).astype(int)

# Test score (regression)
df["test_score"] = (
    df["study_hours"] * 10 +
    df["sleep_hours"] * 5 -
    df["screen_time"] * 3 +
    np.random.normal(0, 5, DAYS)
).clip(0, 100)

# Save CSV file
df.to_csv("student_data.csv", index=False)

print("✅ student_data.csv created successfully")
print(df.head())
