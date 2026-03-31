from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import mysql.connector

import grpc
import sys
import os

# Add the parent directory and grpc directories to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'grpc_schema')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../grpc-schema')))

from grpc_schema import survey_pb2
from grpc_schema import survey_pb2_grpc

# --- Configuration ---
class Config:
    # Use standard gRPC port
    AI_SERVICE_URL = "ai-service:50051"
    DB_CONFIG = {
        "host": os.getenv("DB_HOST", "database"),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", "1903"),
        "database": os.getenv("DB_NAME", "survey_db")
    }

app = Flask(__name__)
CORS(app)

# --- Helpers ---

def get_ai_prediction(data):
    """Call the AI Service for energy state prediction using gRPC."""
    # Establish a gRPC channel and stub
    with grpc.insecure_channel(Config.AI_SERVICE_URL) as channel:
        stub = survey_pb2_grpc.SurveyServiceStub(channel)
        
        # Build the protocol buffer request object
        request = survey_pb2.SurveyRequest(
            q1=data["q1"],
            q2=data["q2"],
            q3=data["q3"],
            q4=data["q4"],
            q5=data["q5"]
        )
        
        # Make the gRPC call with a 5-second timeout
        response = stub.Predict(request, timeout=5)
        
        if response.error:
            raise Exception(f"AI Service Error: {response.error}")
        
        return response.energy_state

def save_survey_to_db(data, result):
    """Save the survey response and prediction to the database."""
    db = mysql.connector.connect(**Config.DB_CONFIG)
    try:
        cursor = db.cursor()
        
        # Ensure the table exists
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS survey_logs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            q1 INT,
            q2 INT,
            q3 INT,
            q4 INT,
            q5 INT,
            result VARCHAR(30),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # Insert the response
        query = "INSERT INTO survey_logs (q1, q2, q3, q4, q5, result) VALUES (%s, %s, %s, %s, %s, %s)"
        params = (
            data["q1"],
            data["q2"],
            data["q3"],
            data["q4"],
            data["q5"],
            result
        )
        cursor.execute(query, params)
        db.commit()
    finally:
        cursor.close()
        db.close()

# --- Routes ---

@app.route("/survey", methods=["POST"])
def survey():
    try:
        data = request.json
        
        # 1. Get Prediction from AI Service
        result = get_ai_prediction(data)

        # 2. Log result in Database
        save_survey_to_db(data, result)

        return jsonify({"result": result})

    except Exception as e:
        print(f"ERROR: {e}")
        return jsonify({"error": str(e)}), 500

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "API running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

