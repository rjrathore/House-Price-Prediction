from flask import Flask, render_template, request
import joblib
import pandas as pd
from pathlib import Path

app = Flask(__name__)

# Load trained model
MODEL_PATH = Path(__file__).resolve().parent / "house_price_model.pkl"
model = joblib.load(MODEL_PATH)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    total_sqft = float(request.form["total_sqft"])
    bath = float(request.form["bath"])
    balcony = float(request.form["balcony"])
    bhk = int(request.form["bhk"])
    area_type = request.form["area_type"]
    location = request.form["location"]

    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=model.feature_names_in_
    )

    input_data["total_sqft"] = total_sqft
    input_data["bath"] = bath
    input_data["balcony"] = balcony
    input_data["bhk"] = bhk

    location_feature = f"location_{location}"
    if location_feature not in input_data.columns:
        location_feature = "location_other"
    input_data[location_feature] = 1

    area_feature = "area_type_Super built-up  Area"
    input_data[area_feature] = 1 if area_type == "Super built-up Area" else 0

    return render_template(
        "index.html",
        prediction_text=f"Predicted Price: ₹ {model.predict(input_data)[0]:.2f} Lakhs"
    )



if __name__ == "__main__":
    app.run(debug=True)