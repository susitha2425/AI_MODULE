# app.py
from flask import Flask, request, jsonify
from src.multi_intent import predict_multi_intent

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "OK",
        "message": "Hybrid Transformer Home Automation API is running"
    })

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({
            "error": "Send JSON with key 'text'"
        }), 400

    text = data["text"].strip()

    if not text:
        return jsonify({
            "error": "Text cannot be empty"
        }), 400

    try:
        result = predict_multi_intent(text)
        return jsonify({
            "input": text,
            "prediction": result
        })
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
