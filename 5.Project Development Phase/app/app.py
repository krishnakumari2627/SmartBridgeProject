from flask import Flask, render_template, request
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Get project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model and scaler paths
MODEL_PATH = os.path.join(
    BASE_DIR, "models", "loan_prediction_model.pkl"
)

SCALER_PATH = os.path.join(
    BASE_DIR, "models", "scaler.pkl"
)

# Load trained model and scaler
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

# Exact feature order used during model training
feature_names = [
    "Gender",
    "Married",
    "Dependents",
    "Education",
    "Self_Employed",
    "ApplicantIncome",
    "CoapplicantIncome",
    "LoanAmount",
    "Loan_Amount_Term",
    "Credit_History",
    "Property_Area"
]


# Home page
@app.route("/")
def home():
    return render_template("home.html")


# Prediction form page
@app.route("/predict")
def predict():
    return render_template("predict.html")


# Handle form submission
@app.route("/submit", methods=["POST"])
def submit():

    # Read values from HTML form
    input_values = [
        float(request.form["Gender"]),
        float(request.form["Married"]),
        float(request.form["Dependents"]),
        float(request.form["Education"]),
        float(request.form["Self_Employed"]),
        float(request.form["ApplicantIncome"]),
        float(request.form["CoapplicantIncome"]),
        float(request.form["LoanAmount"]),
        float(request.form["Loan_Amount_Term"]),
        float(request.form["Credit_History"]),
        float(request.form["Property_Area"])
    ]

    # Convert input into DataFrame
    input_data = pd.DataFrame(
        [input_values],
        columns=feature_names
    )

    # Apply the same scaling used during training
    input_scaled = scaler.transform(input_data)

    # Make prediction
    prediction = model.predict(input_scaled)[0]

    # Convert prediction to message
    if prediction == 1:
        result = "Congratulations! Your Loan is Approved."
    else:
        result = "Sorry! Your Loan is Not Approved."

    return render_template(
        "result.html",
        result=result
    )


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)