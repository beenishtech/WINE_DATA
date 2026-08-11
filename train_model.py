import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Dataset load karna
print("1. Dataset load ho raha hai...")
data = pd.read_csv("wine_dataset.csv")

# 2. Features aur Target ko alag karna
X = data.iloc[:, :-1]
y = data.iloc[:, -1]

# 3. Train Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Model Training
print("2. Model train ho raha hai...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Model Evaluation
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"3. Model ki Accuracy: {accuracy * 100:.2f}%")

# 6. Model ko 'models' folder mein save karna (Professional Practice)
os.makedirs("models", exist_ok=True)
model_path = "models/wine_model.pkl"
joblib.dump(model, model_path)

print(f"Success! Trained Model save ho gaya hai yahan: '{model_path}'")