# playground/predictor.py
import cv2
import mediapipe as mp
import pickle
import numpy as np
import os
from django.conf import settings

# --- Load the Model (only ONCE) ---
file_path = os.path.join(settings.BASE_DIR, "Models", "model_v2.p")
model = None

try:
    with open(file_path, 'rb') as f:
        data = pickle.load(f)
    if isinstance(data, dict):
        model = data['model']
    else:
        model = data
    print("--- MODEL LOADED SUCCESSFULLY ---")
except Exception as e:
    print(f"--- ERROR LOADING MODEL: {e} ---")

# --- Setup MediaPipe (only ONCE) ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True, max_num_hands=2, min_detection_confidence=0.3)


# --- This is your new prediction function ---
def get_prediction(frame):
    if model is None:
        return "Error: Model not loaded"

    data_container = []
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)
    predicted_fsl = "" # Default text

    if results.multi_hand_landmarks:
        # --- Data extraction (Your logic) ---
        hand1 = results.multi_hand_landmarks[0]
        for i in range(len(hand1.landmark)):
            data_container.extend([hand1.landmark[i].x, hand1.landmark[i].y])
            
        if len(results.multi_hand_landmarks) == 2:
            hand2 = results.multi_hand_landmarks[1]
            for i in range(len(hand2.landmark)):
                data_container.extend([hand2.landmark[i].x, hand2.landmark[i].y])
        else:
            data_container.extend([0.0] * 42) # Pad for second hand
        
        # --- Prediction ---
        try:
            prediction = model.predict([np.array(data_container)])
            predicted_fsl = prediction[0]
        except Exception as e:
            predicted_fsl = f"Prediction Error: {e}"

    return predicted_fsl