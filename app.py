from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("house_price_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    total_sqft = float(request.form["total_sqft"])
    bath = float(request.form["bath"])
    balcony = float(request.form["balcony"])
    bhk = int(request.form["bhk"])
    area_type = int(request.form["area_type"])

    # Temporary prediction
    prediction = model.predict([[total_sqft, bath, balcony, bhk, area_type]])

    return render_template(
        "index.html",
        prediction_text=f"Predicted Price: {prediction[0]:.2f} Lakhs"
    )



if __name__ == "__main__":
    app.run(debug=True)