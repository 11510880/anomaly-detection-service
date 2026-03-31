# Distributed Anomaly Detection Service

## Overview

This project implements a lightweight backend service for anomaly detection on numerical data.
It provides both real-time and batch processing APIs, designed with a modular architecture and containerized for easy deployment.

## Features

* RESTful API for anomaly detection
* Batch processing for higher throughput
* Statistical anomaly detection (percentile-based)
* Logging for request tracing and performance monitoring
* Docker support for consistent deployment

## Tech Stack

* Python (Flask)
* NumPy
* Docker

## Project Structure

```
anomaly-service/
├── app.py              # API layer (Flask)
├── detector.py         # Anomaly detection logic
├── requirements.txt
└── Dockerfile
```

## Getting Started

### 1. Run Locally

Install dependencies:

```
pip install -r requirements.txt
```

Start the service:

```
python app.py
```

Test health endpoint:

```
curl http://127.0.0.1:5001/health
```

---

### 2. Run with Docker

Build the image:

```
docker build -t anomaly-service .
```

Run the container:

```
docker run -p 5001:5001 anomaly-service
```

Test:

```
curl http://127.0.0.1:5001/health
```

---

## API Endpoints

### 1. Health Check

```
GET /health
```

Response:

```
{"status": "ok"}
```

---

### 2. Single Detection

```
POST /detect
```

Request:

```
{
  "data": [1, 2, 3, 100]
}
```

Response:

```
{
  "result": ["normal", "normal", "normal", "anomaly"],
  "latency": 0.002
}
```

---

### 3. Batch Detection

```
POST /detect/batch
```

Request:

```
{
  "batches": [
    [1,2,3,100],
    [5,6,7,200]
  ]
}
```

Response:

```
{
  "results": [
    ["normal","normal","normal","anomaly"],
    ["normal","normal","normal","anomaly"]
  ]
}
```

---

## Design Highlights

* Modular design separating API layer and detection logic
* Supports both real-time and batch processing
* Lightweight and scalable architecture
* Containerized for portability and reproducibility

## Future Improvements

* Integrate streaming data processing (e.g., Spark)
* Add database support for persistence
* Improve anomaly detection with advanced models

---

## Author
CP.Luo
