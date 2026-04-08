from flask import Flask, request, jsonify
import joblib
import numpy as np
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.evaluation.logging_setup import log_prediction

app = Flask(__name__)

model_path = "C:\\ElectricityProject\\models\\random_forest.joblib"
model = joblib.load(model_path)

@app.route('/')
def home():
    return "Energy Demand Prediction API is running! Port 5001"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True)
        features = np.array(data['features']).reshape(1, -1)
        if features.shape[1] != 13:
            return jsonify({'error': f'Expected 13, got {features.shape[1]}'}), 400
        pred = model.predict(features)
        log_prediction(pred[0])
        return jsonify({'prediction': pred.tolist()})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/predict_batch', methods=['POST'])
def predict_batch():
    try:
        data = request.get_json(force=True)
        features = np.array(data['features'])
        if features.shape[1] != 13:
            return jsonify({'error': f'Expected 13, got {features.shape[1]}'}), 400
        preds = model.predict(features)
        log_prediction(preds.tolist())
        return jsonify({'predictions': preds.tolist()})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting server on port 5001...")
    app.run(host='0.0.0.0', port=5001, debug=True)