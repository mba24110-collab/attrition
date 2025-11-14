from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('featurecolumn.json') as f:
    feature_columns = json.load(f)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    return jsonify({"prediction": "placeholder"})

if __name__ == '__main__':
    app.run(debug=True)
