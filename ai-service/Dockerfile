FROM python:3.9
WORKDIR /app
COPY ai-service/requirements.txt .
RUN pip install -r requirements.txt
COPY ai-service/app.py .
COPY ai-service/model.pkl .
COPY grpc-schema/ /app/grpc_schema/
EXPOSE 50051
CMD ["python", "app.py"]
