from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# load model
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    tenure = float(request.form["tenure"])
    monthly = float(request.form["monthly"])
    total = float(request.form["total"])

    features = np.array([[tenure, monthly, total]])

    prediction = model.predict(features)

    if prediction == 1:
        result = "Customer Will Churn"
    else:
        result = "Customer Will Stay"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)