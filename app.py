from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load Model
with open("models/random_forest_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load Label Encoder
with open("models/label_encoder.pkl", "rb") as file:
    encoder = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    N = float(request.form["N"])
    P = float(request.form["P"])
    K = float(request.form["K"])
    temperature = float(request.form["temperature"])
    humidity = float(request.form["humidity"])
    ph = float(request.form["ph"])
    rainfall = float(request.form["rainfall"])

    data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

    prediction = model.predict(data)

    crop = encoder.inverse_transform(prediction)[0]

    return render_template(
        "result.html",
        prediction=crop
    )


if __name__ == "__main__":
    app.run(debug=True)