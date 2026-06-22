from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
import joblib


app = Flask(__name__)
CORS(app)


model = joblib.load("model.pkl")
encoders = joblib.load("encoders.pkl")



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.json

        df = pd.DataFrame([data])


        features = [
            "Age",
            "Experience",
            "Education",
            "Department",
            "JobRole",
            "Location"
        ]


        df = df[features]


        df["Age"] = df["Age"].astype(int)
        df["Experience"] = df["Experience"].astype(int)


        for col, encoder in encoders.items():

            if col in df.columns:
                df[col] = encoder.transform(df[col])


        prediction = model.predict(df)


        return jsonify({
            "salary": round(float(prediction[0]))
        })


    except Exception as e:

        return jsonify({
            "error": str(e)
        })



if __name__ == "__main__":
    app.run(debug=True)