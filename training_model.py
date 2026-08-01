import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load the dataset
df = pd.read_csv("housing.csv")

# Features (X) and Target (y)
X = df.drop(["Price", "Address"], axis=1)
y = df["Price"]

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create the Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Predict on the test data
predictions = model.predict(X_test)

# Calculate R² Score
score = r2_score(y_test, predictions)

# Print the results
print("=" * 40)
print("Model Trained Successfully")
print("=" * 40)
print(f"R² Score: {score:.4f}")

# Save the trained model
joblib.dump(model, "house_pred.pkl")

print("Model Saved Successfully as 'house_pred.pkl'")