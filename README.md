# 🌟 Wellness Survey AI Microservices

An end-to-end, AI-powered wellness assessment system built with a modern **Microservices Architecture**. This project collects user survey responses, uses a Supervised Machine Learning model to predict the user's energy state (High, Neutral, or Low), and securely stores the results.

It is fully containerized with **Docker** and orchestration-ready for **Kubernetes**.

---

## 🚀 Key Features
* **Microservices Architecture**: Completely decoupled services (AI Service, API Gateway, Frontend).
* **Supervised Machine Learning**: A custom Random Forest classifier trained to predict wellness energy states.
* **Blazing Fast Communication**: Utilizes **gRPC** and Protocol Buffers for high-performance internal RPC between the API Gateway and the AI Service.
* **REST API**: Seamless communication from the modern frontend to the backend via standard HTTP.
* **Modern UI**: Polished Vanilla CSS frontend featuring sleek Glassmorphism aesthetics.
* **Containerized & Orchestrated**: Ready to run anywhere via Docker Compose and easily deployable onto a Kubernetes cluster.

---

## 🛠️ Technology Stack
* **Backend**: Python (Flask)
* **Frontend**: HTML5, CSS3 (Glassmorphism), Vanilla JavaScript
* **Database**: MySQL 8.0
* **Machine Learning**: Scikit-Learn
* **Inter-service Communication**: gRPC, Protocol Buffers
* **DevOps**: Docker, Docker Compose, Kubernetes

---

## 📂 Project Structure
* `ai-service/`: The gRPC server running the ML inference model.
* `api-service/`: The Flask REST API gateway that handles frontend requests and orchestrates database + AI operations.
* `database/`: MySQL database initialization scripts.
* `frontend/`: Modern User Interface.
* `grpc-schema/`: Protocol buffer definitions (`survey.proto`) for strict communication contracts.
* `k8s/`: Kubernetes deployment and service YAML configurations.
* `training/`: Machine learning training pipeline and dataset used to generate the `.pkl` model.

---

## ⚡ Getting Started

### Running Locally with Docker Compose

1. **Clone the repository**:
   ```bash
   git clone https://github.com/vsoham19/ai-energy-predictor.git
   cd ai-energy-predictor
   ```

2. **Start the services**:
   ```bash
   docker-compose up -d --build
   ```
   
3. **Access the application**:
   Open your browser and navigate to `http://localhost:8080`

### Deploying to Kubernetes (K8s)

Ensure your Kubernetes cluster is running, then apply the configurations:
```bash
kubectl apply -f k8s/
kubectl get pods
```

---

*Predict your wellness with the power of Machine Learning and robust Microservices!*
