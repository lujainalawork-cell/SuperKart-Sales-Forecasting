
from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained model and feature columns
model = joblib.load("superkart_model.joblib")
feature_columns = joblib.load("superkart_features.joblib")


@app.route("/")
def home():
    return jsonify({
        "message": "SuperKart Sales Forecasting API is running"
    })


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        # Convert input into DataFrame
        input_df = pd.DataFrame([data])

        # Remove identifier columns
        input_df = input_df.drop(
            columns=["Product_Id", "Store_Id"],
            errors="ignore"
        )

        # One-hot encode categorical variables
        input_df = pd.get_dummies(input_df, drop_first=True)

        # Make sure input has exactly the same columns as training data
        input_df = input_df.reindex(
            columns=feature_columns,
            fill_value=0
        )

        # Generate prediction
        prediction = model.predict(input_df)[0]

        return jsonify({
            "predicted_sales": float(prediction)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
