FROM python:3.9
WORKDIR /app
COPY api-service/requirements.txt .
RUN pip install -r requirements.txt
COPY api-service/app.py .
COPY grpc-schema/ /app/grpc_schema/
EXPOSE 5000
CMD ["python", "app.py"]
