# Bengaluru House Price Prediction

A machine-learning project that predicts house prices in Bengaluru based on property details such as location, area, BHK, bathrooms, balconies, and area type.

## Features

- Data cleaning and feature engineering using Pandas
- Bengaluru house-price model training
- Linear Regression, Decision Tree, and Random Forest comparison
- Flask web interface
- Streamlit web interface
- Location and area-type input support

## Project Structure

- `model.ipynb` - Loads, cleans, encodes, trains, evaluates, and saves the model
- `Bengaluru_House_Data.csv` - House price dataset
- `house_price_model.pkl` - Saved trained model
- `app.py` - Flask web application
- `app2.py` - Streamlit web application
- `templates/index.html` - Flask HTML page
- `static/style.css` - Application styling
- `requirements.txt` - Python dependencies

## Dataset

The project uses the Bengaluru House Price Prediction dataset. It contains approximately 13,320 rows and fields including location, size, total square feet, bathrooms, balconies, area type, and price.

The target value is `price`, expressed in lakhs.

## Installation

Run these commands from the project directory:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Flask Application

```bash
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Run the Streamlit Application

```bash
streamlit run app2.py
```

The application page will open automatically in the browser.

## How the Model Works

1. The notebook loads the Bengaluru house dataset.
2. Missing or unusable rows and columns are removed.
3. Text values such as `2 BHK` are converted into numeric BHK values.
4. Square-foot ranges are converted into a single average value.
5. Location and area type are converted using one-hot encoding.
6. The data is divided into training and test sets.
7. Linear Regression, Decision Tree, and Random Forest models are compared.
8. The best model is saved as `house_price_model.pkl`.

Linear Regression gave the best R² score in the notebook, approximately `0.96`.

## Prediction Inputs

Enter:

- Total square feet
- BHK
- Number of bathrooms
- Number of balconies
- Area type
- Location

The result is displayed in lakhs.

## Limitations

- The model is trained on Bengaluru property data and may not give accurate results elsewhere.
- The saved model expects the exact encoded columns used during training.
- Uncommon locations are handled as `location_other`.
- Predictions are estimates and should not be treated as official property valuations.
