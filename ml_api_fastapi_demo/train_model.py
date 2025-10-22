# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

# Select features
features = ["Pclass", "Sex", "Age", "Fare"]
target = "Survived"

df = df[features + [target]].dropna()

# Encode categorical feature
df["Sex"] = LabelEncoder().fit_transform(df["Sex"])

# Split data
X = df[features]
y = df[target]

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X, y)

# Save model
joblib.dump(model, "titanic_model.pkl")
print("✅ Model trained and saved as titanic_model.pkl")
