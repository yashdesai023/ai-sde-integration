import joblib
import numpy as np
from pathlib import Path  # <-- Import pathlib

def load_model():
    """
    Loads the model from the 'model_assets' directory using a
    reliable path relative to this file.
    """
    try:
        # 1. Get the path to this file (model_service.py)
        CURRENT_FILE_PATH = Path(__file__)
        
        # 2. Get the directory this file is in (services/)
        SERVICES_DIR = CURRENT_FILE_PATH.parent
        
        # 3. Get the project root directory (modular_backend_refactor/)
        #    (which is one level up from 'services/')
        PROJECT_ROOT = SERVICES_DIR.parent
        
        # 4. Build the full, reliable path to the model file
        MODEL_PATH = PROJECT_ROOT / "model_assets" / "titanic_model.pkl"
        
        # 5. Load the model
        model = joblib.load(MODEL_PATH)
        print(f"Model loaded successfully from {MODEL_PATH}")
        return model
        
    except FileNotFoundError:
        print(f"ERROR: Model file not found at {MODEL_PATH}")
        print("Please ensure 'titanic_model.pkl' is in the 'model_assets' directory.")
        return None
    except Exception as e:
        print(f"ERROR: An error occurred while loading the model: {e}")
        return None

def make_prediction(model, passenger_data):
    """
    Makes a survival prediction based on passenger data.
    
    'passenger_data' is assumed to be a Pydantic model
    (like 'Passenger' from your main.py) with attributes:
    Pclass, Sex, Age, Fare
    """
    if model is None:
        return {"error": "Model is not loaded."}

    # --- CRITICAL: Feature Engineering ---
    # The features here MUST match the exact features
    # your model was trained on, in the same order.
    
    # 1. Encode 'Sex'
    sex_encoded = 1 if passenger_data.Sex.lower() == "male" else 0
    
    # 2. Prepare the feature array
    #    This assumes your model was trained on:
    #    [Pclass, Sex (encoded), Age, Fare]
    try:
        features = np.array([[
            passenger_data.Pclass,
            sex_encoded,
            passenger_data.Age,
            passenger_data.Fare
        ]])

        # 3. Make prediction
        prediction = model.predict(features)[0]
        
        # 4. Get probability
        #    predict_proba returns [prob_of_0, prob_of_1]
        probability = model.predict_proba(features)[0]
        
        # Return the probability of the *predicted* class
        prob_of_outcome = probability[int(prediction)]

        return {
            "Survived": bool(prediction),
            "Probability": round(float(prob_of_outcome), 3)
        }
        
    except Exception as e:
        print(f"ERROR during prediction: {e}")
        return {"error": "Failed to make prediction. Check server logs."}
