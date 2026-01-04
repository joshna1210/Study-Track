import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import accuracy_score, mean_absolute_error

# Load dataset
df = pd.read_csv("student_data.csv")

# -----------------------------
# FEATURES & TARGETS
# -----------------------------
X = df.drop(["burnout", "test_score"], axis=1)

y_classification = df["burnout"]      # Classification
y_regression = df["test_score"]       # Regression

# -----------------------------
# SPLIT DATA
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y_classification, test_size=0.2, random_state=42
)

# -----------------------------
# CLASSIFICATION MODEL
# -----------------------------
burnout_model = LogisticRegression(max_iter=1000)
burnout_model.fit(X_train, y_train)

burnout_predictions = burnout_model.predict(X_test)
accuracy = accuracy_score(y_test, burnout_predictions)

print("🔥 Burnout Classification Accuracy:", round(accuracy, 2))

# -----------------------------
# REGRESSION MODEL
# -----------------------------
score_model = LinearRegression()
score_model.fit(X, y_regression)

score_predictions = score_model.predict(X)
mae = mean_absolute_error(y_regression, score_predictions)

print("📊 Test Score Regression MAE:", round(mae, 2))
