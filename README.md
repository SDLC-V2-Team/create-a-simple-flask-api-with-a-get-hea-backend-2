# Flask Health API

A minimal Flask application exposing a `GET /health` endpoint.

## Quick Start

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

The server will start at `http://127.0.0.1:5000`. Test the endpoint:

```bash
curl http://127.0.0.1:5000/health
# Response: {"status": "ok"}
```

## Running with Docker

```bash
docker build -t flask-health-api .
docker run -p 5000:5000 flask-health-api
```

## Project Structure

```
.
├── app.py              # Flask application entry point
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container build instructions
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Endpoints

- `GET /health` - Returns a JSON health status (`{"status": "ok"}`).
