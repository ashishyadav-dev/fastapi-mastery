# ⚡ FastAPI Mastery & Machine Learning Deployment

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Swagger%20UI-85EA2D?style=for-the-badge&logo=swagger&logoColor=black" />
</p>

Welcome to **FastAPI Mastery** — a complete, hands-on repository demonstrating real-world API development using **FastAPI**, **Pydantic v2**, and **Machine Learning model deployment**.

---

## 🌟 Highlights & Features

### 🎓 1. Campus Placement Predictor API (`app.py`)
A production-ready Machine Learning inference service that predicts student campus placement probability:
- **Intelligent College Tier Detection Engine (`colleges.py`)**: Automatically resolves college names into **Tier 1** (IITs, NITs, BITS, DTU), **Tier 2** (VIT, Manipal, Thapar), or **Tier 3** (Default) using keyword matching.
- **Trained Machine Learning Model (`model.pkl`)**: Random Forest Classifier trained on key placement metrics with **91.4% accuracy**.
- **Dynamic Feature Computation**: Uses Pydantic's `@computed_field` to compute tiers on the fly directly inside the request schema.
- **REST Endpoints**:
  - `GET /`: Welcome route
  - `GET /health`: Model status & version health check
  - `POST /predict`: Generates placement status & probability

---

### 🏥 2. Patient Management REST API (`main.py`)
A comprehensive healthcare CRUD API with file-based persistence:
- **Pydantic v2 Schema Validation**: Validates patient vitals, personal info, and constraints (`gt`, `lt`, `Field`, `Annotated`).
- **Computed Health Metrics**: Real-time calculation of **BMI** and **Health Verdict** using `@computed_field`.
- **CRUD Operations**:
  - `GET /view_data`: Retrieve all patient records
  - `GET /patients/{patient_id}`: Fetch specific patient by ID
  - `GET /sort_patients`: Sort records by custom field and direction (`asc`/`desc`)
  - `POST /create`: Register new patient with duplicate ID prevention
  - `PUT /update/{patient_id}`: Partial update using `model_dump(exclude_unset=True)` with automatic metric recalculation

---

### 🔬 3. Pydantic Deep-Dive Labs (`pydantic/`)
Interactive code snippets mastering modern Pydantic v2:
- `intro.py`: Core models, types, and serialization
- `fieldeval.py`: Validation rules, defaults, and custom metadata
- `cumputedField.py`: Dynamic runtime properties using `@computed_field`
- `modelVal.py`: Root validators, field validators, and complex data schemas

---

## 📂 Project Structure

```text
FastApi/
├── app.py                      # Production ML API with lifespan, middleware & external service
├── main.py                     # Healthcare Patient CRUD API with response_models
├── colleges.py                 # College Tier resolution engine
├── train_model.py              # ML data generator & model training pipeline
├── model.pkl                   # Pre-trained Random Forest model
├── patients.json               # Patient record database
├── requirements.txt            # Project dependencies (FastAPI, httpx, pytest, etc.)
│
├── core/                       # Core infrastructure & configuration
│   ├── config.py               # Application settings & environment config
│   ├── middleware.py           # CORS & X-Process-Time execution middleware
│   └── exceptions.py           # Domain exceptions & global exception handlers
│
├── dependencies/               # FastAPI Dependency Injection (Depends)
│   └── deps.py                 # Injectable providers (settings, HTTP client, model, token)
│
├── schemas/                    # Pydantic v2 data models
│   ├── common.py               # Health, status, and error response models
│   └── placement.py            # Prediction request/response & portfolio schemas
│
├── services/                   # External services & integrations
│   └── external_service.py     # Non-blocking async client (httpx.AsyncClient)
│
├── tests/                      # Automated test suite
│   ├── conftest.py             # Pytest fixtures & mock external service
│   ├── test_app.py             # Prediction, external service & error handling tests
│   └── test_patients.py        # Patient CRUD endpoint tests
│
└── pydantic/                   # Dedicated Pydantic v2 practice labs
    ├── intro.py
    ├── fieldeval.py
    ├── cumputedField.py
    └── modelVal.py
```

---

## 🚀 Quickstart Guide

### 1. Clone & Set Up Environment

```bash
# Clone the repository
git clone https://github.com/ashishyadav-code/fastapi-mastery.git
cd fastapi-mastery

# Create & activate a virtual environment
python -m venv .venv

# Windows:
.venv\Scripts\activate

# Linux / macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

### 2. Run the Placement Predictor API

```bash
uvicorn app:app --reload --port 8000
```
- Open Swagger Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Health Check: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

#### Sample Prediction Request (`POST /predict`):
```json
{
  "college_name": "IIT Delhi",
  "cgpa": 8.7,
  "internships": 2,
  "projects": 3,
  "coding_score": 88.0,
  "communication_score": 82.0,
  "backlogs": 0
}
```

#### Sample Response:
```json
{
  "college_detected_tier": "Tier 1",
  "placement_status": "Placed",
  "placement_probability": "96.4%"
}
```

---

### 3. Run the Patient Records API

```bash
uvicorn main:app --reload --port 8001
```
- Open Swagger Docs: [http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs)

---

## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Data Validation**: [Pydantic v2](https://docs.pydantic.dev/)
- **Machine Learning**: [Scikit-learn](https://scikit-learn.org/), [NumPy](https://numpy.org/), [Pandas](https://pandas.pydata.org/)
- **Server**: [Uvicorn](https://www.uvicorn.org/)

---

## 👨‍💻 Author

Crafted with dedication by **Ashish Yadav**  
GitHub: [@ashishyadav-code](https://github.com/ashishyadav-code)
