from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

def connect():
    return sqlite3.connect("asset_dss.db")

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":

        # LOGIN
        if "login" in request.form:
            username = request.form["username"]
            password = request.form["password"]

            conn = connect()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM staff WHERE username=? AND password=?", (username, password))
            result = cursor.fetchone()
            conn.close()

            message = "Login Successful" if result else "Invalid Login"

        # ADD ASSET
        elif "add_asset" in request.form:
            name = request.form["asset_name"]
            value = request.form["purchase_value"]

            conn = connect()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO asset (assetName, purchaseValue, currentStatus)
                VALUES (?, ?, 'Active')
            """, (name, value))
            conn.commit()
            conn.close()

            message = "Asset Added"

        # RECORD ASSESSMENT
        elif "assessment" in request.form:
            asset_id = request.form["asset_id"]
            current_value = float(request.form["current_value"])

            conn = connect()
            cursor = conn.cursor()

            # Save assessment
            cursor.execute("""
                INSERT INTO asset_assessment (assetId, assessmentDate, currentValue)
                VALUES (?, ?, ?)
            """, (asset_id, datetime.now(), current_value))

            # ML Prediction (SIMULATED)
            predicted_value = current_value * 0.9
            risk = 0.7 if current_value < 500 else 0.2

            cursor.execute("""
                INSERT INTO ml_prediction (assetId, predictedValue, maintenanceRisk, predictionDate)
                VALUES (?, ?, ?, ?)
            """, (asset_id, predicted_value, risk, datetime.now()))

            prediction_id = cursor.lastrowid

            # DSS Recommendation
            if predicted_value < 500:
                decision = "Sell"
                reason = "Low predicted value"
            else:
                decision = "Keep"
                reason = "Asset still valuable"

            cursor.execute("""
                INSERT INTO sale_recommendation (assetId, predictionId, recommendationType, reason, generatedDate)
                VALUES (?, ?, ?, ?, ?)
            """, (asset_id, prediction_id, decision, reason, datetime.now()))

            conn.commit()
            conn.close()

            message = f"Assessment saved. Recommendation: {decision}"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)