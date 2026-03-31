from concurrent import futures
import joblib
import numpy as np
import os
import grpc
import sys

# Add the parent directory and grpc directories to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'grpc_schema')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../grpc-schema')))

from grpc_schema import survey_pb2
from grpc_schema import survey_pb2_grpc

# Check if model exists
model_path = "model.pkl"
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    model = None

class SurveyServiceServicer(survey_pb2_grpc.SurveyServiceServicer):
    def Predict(self, request, context):
        if model is None:
            return survey_pb2.PredictResponse(
                energy_state="",
                error="Model not loaded"
            )
        
        try:
            features = np.array([
                request.q1,
                request.q2,
                request.q3,
                request.q4,
                6 - request.q5  # reverse scoring
            ]).reshape(1, -1)

            prediction = model.predict(features)[0]
            return survey_pb2.PredictResponse(
                energy_state=prediction,
                error=""
            )
        except Exception as e:
            return survey_pb2.PredictResponse(
                energy_state="",
                error=str(e)
            )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    survey_pb2_grpc.add_SurveyServiceServicer_to_server(
        SurveyServiceServicer(), server
    )
    # Start gRPC server on port 50051 (standard gRPC port) instead of 6000
    server.add_insecure_port('[::]:50051')
    print("AI gRPC Service starting on port 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
