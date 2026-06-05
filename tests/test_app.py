import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_ok(client):
    """Happy path: GET /health returns status ok."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_health_method_not_allowed(client):
    """Error path: POST /health returns 405 Method Not Allowed."""
    response = client.post('/health')
    assert response.status_code == 405

def test_health_with_query_params(client):
    """Edge case: GET /health with query parameters still returns ok."""
    response = client.get('/health?foo=bar')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_nonexistent_endpoint(client):
    """Error path: GET /nonexistent returns 404 Not Found."""
    response = client.get('/nonexistent')
    assert response.status_code == 404