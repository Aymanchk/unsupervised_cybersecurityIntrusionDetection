from flask import Flask, render_template, request, jsonify, send_file
import pickle
import numpy as np

app = Flask(__name__)

with open("kmeans_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chart")
def chart():
    return send_file("clusters.png", mimetype="image/png")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    X_new = np.array([[
        int(data["pkt"]),
        int(data["proto"]),
        int(data["logins"]),
        float(data["duration"]),
        int(data["enc"]),
        float(data["ip"]),
        int(data["fails"]),
        int(data["browser"]),
        int(data["unusual"])
    ]])

    X_scaled = scaler.transform(X_new)
    cluster = int(model.predict(X_scaled)[0])

    return jsonify({"cluster": cluster})

if __name__ == "__main__":
    app.run(debug=True)