import pytest
import requests
import os
import sys

BASE_URL = "http://localhost:5000"

@pytest.fixture(scope="module", autouse=True)
def start_server():
    from multiprocessing import Process
    from uvicorn import run

    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from app.main import app

    server_process = Process(target=run, kwargs={"app": app, "host": "127.0.0.1", "port": 5000})
    server_process.start()
    yield
    server_process.terminate()
    server_process.join()

def test_health_endpoint():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_echo_endpoint():
    test_message = "Hello, MCP!"
    response = requests.post(f"{BASE_URL}/echo", json={"message": test_message})
    assert response.status_code == 200
    assert response.json() == {"echo": test_message}