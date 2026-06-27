import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("healthcare_prediction.csv")

# Convert Gender to numeric values
encoder = LabelEncoder()
df["Gender"] = encoder.fit_transform(df["Gender"])

# Features and target
X = df[["Age", "Gender", "BloodPressure", "Glucose", "BMI"]]
y = df["Diabetes"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Predictions:", predictions)
print("Actual:", y_test.values)
print(f"Model Accuracy: {accuracy * 100:.2f}%")