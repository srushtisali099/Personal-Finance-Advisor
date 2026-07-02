import os
import joblib

# Folder containing this file (backend)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "models")

expense_model = joblib.load(
    os.path.join(MODEL_DIR, "expense_model.pkl")
)

saving_model = joblib.load(
    os.path.join(MODEL_DIR, "saving_model.pkl")
)

print("✅ Models loaded successfully!")