from flask import Flask, request, jsonify
import joblib
import numpy as np

model = joblib.load("model.pkl")
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['features']
    pred = model.predict(np.array(data).reshape(1,-1))
    return jsonify({"prediction": int(pred[0])})

@app.route('/')
def home():
    return "ML Model is running"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
