import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Load the model and feature list at startup
try:
    model = pickle.load(open('model.pkl', 'rb'))
    symptom_features = pickle.load(open('symptom_features.pkl', 'rb'))
except FileNotFoundError:
    print("Error: Please run train_model.py first to generate .pkl files.")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_symptoms', methods=['GET'])
def get_symptoms():
    # Return the full list of 489 symptoms for the frontend search bar
    return jsonify(symptom_features)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    user_selections = data.get('symptoms', [])
    
    # Create input vector (Binary: 1 if symptom present, 0 otherwise)
    input_vector = np.zeros(len(symptom_features))
    for s in user_selections:
        if s in symptom_features:
            idx = symptom_features.index(s)
            input_vector[idx] = 1
            
    # Model Prediction
    prediction = model.predict([input_vector])[0]
    proba = model.predict_proba([input_vector])
    confidence = np.max(proba) * 100
    
    return jsonify({
        "condition": str(prediction).replace('_', ' ').title(),
        "confidence": round(float(confidence), 2),
        "advice": "This is an AI-generated assessment. Please consult a doctor."
    })

if __name__ == '__main__':
    app.run(debug=True)