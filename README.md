# Insurance Premium Prediction API

## Project Overview

This repository is a portfolio demonstration of FastAPI-based model deployment and inference serving. The main focus is backend API development and deployment workflow for a sample insurance premium classification use case.

The service receives validated user inputs, computes derived risk features, and returns a premium category prediction from a serialized scikit-learn model.

## Features

- REST API for insurance premium category prediction
- Health check endpoint for service status
- Strong request validation with Pydantic
- Derived feature computation inside validation logic
- Serialized model loading from `model/model.pkl`
- Prediction response with confidence and class probability distribution
- Docker support for containerized deployment
- Streamlit frontend included as a local demonstration layer

## Technology Stack

- Python 3.11
- FastAPI
- Uvicorn
- Pydantic
- pandas
- scikit-learn
- Streamlit
- Docker

## Project Structure

- `app.py` – FastAPI entry point defining the API endpoints
- `config/city_tier.py` – tier-1 and tier-2 city definitions used for city-tier derivation
- `config/premium_label_map.py` – label mapping for numeric model outputs
- `model/predict.py` – loads the serialized model, performs inference, and formats prediction output
- `model/model.pkl` – serialized scikit-learn model artifact used for runtime inference
- `schema/user_input.py` – input schema, validation rules, and derived feature computation
- `schema/pydantic_response.py` – response schema for prediction payloads
- `frontend/frontend.py` – Streamlit UI that sends requests to the FastAPI prediction endpoint
- `Dockerfile` – container build definition for the API service
- `requirements.txt` – Python dependencies required for the project

## Application Workflow

1. A client sends a POST request to `/predict` with raw inputs.
2. FastAPI receives the request and validates it through `UserInput`.
3. `UserInput` computes derived features:
   - `bmi`
   - `lifestyle_risk`
   - `age_group`
   - `city_tier`
4. The backend constructs a prediction payload from those derived values.
5. `model/predict.py` loads the serialized classifier and executes inference.
6. The service returns a JSON response with the category prediction, confidence score, and probability distribution.

## API Documentation

### Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Returns a simple service message. |
| `/health` | GET | Returns service status, model version, and model load state. |
| `/predict` | POST | Accepts validated user input and returns a premium category prediction. |

### POST /predict Request Example

```json
{
  "age": 42,
  "weight": 78.0,
  "height": 1.75,
  "income_lpa": 11.0,
  "smoker": true,
  "city": "Delhi",
  "occupation": 3
}
```

### POST /predict Response Example

```json
{
  "response": {
    "predicted_category": "High",
    "confidence": 0.84,
    "class_probabilities": {
      "Low": 0.05,
      "Medium": 0.11,
      "High": 0.84
    }
  }
}
```

## Dockerization

The `Dockerfile` installs dependencies and starts the FastAPI application with Uvicorn.

Build the Docker image:

```bash
docker build -t insurance-premium-api .
```

Run the container:

```bash
docker run -p 8000:8000 insurance-premium-api
```

The service listens on port `8000` inside the container and is exposed on the same port locally.

## Installation & Usage

Install dependencies from the repository root:

```bash
pip install -r requirements.txt
```

Start the API locally:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

The backend service is now available at `http://localhost:8000`.

Optional local demonstration UI:

```bash
streamlit run frontend/frontend.py
```

## Example API Requests

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 30,
    "weight": 65.0,
    "height": 1.7,
    "income_lpa": 10.0,
    "smoker": false,
    "city": "Mumbai",
    "occupation": 4
  }'
```

## Skills Demonstrated

- FastAPI API development and endpoint design
- Pydantic request validation and computed feature use
- Inference workflow with a serialized scikit-learn model
- Prediction output formatting including confidence and probability distribution
- Docker containerization for service deployment
- Clear separation between backend API and optional frontend demonstration

## Conclusion

This repository provides a concise example of backend-focused model deployment for insurance premium category prediction. It is designed as a portfolio project that highlights API serving, request validation, feature engineering, and containerized execution.
