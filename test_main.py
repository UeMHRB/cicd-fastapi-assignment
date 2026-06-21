from fastapi.testclient import TestClient
from main import app, tasks

client = TestClient(app)


def setup_function():
    """Clear the in-memory tasks list before each test to ensure isolation."""
    tasks.clear()


def test_health():
    # 1. GET /health returns a 200 status code
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task():
    # 2. POST /tasks with valid payload returns 201 and the created task
    payload = {"title": "Finish CI/CD Assignment", "done": False}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    assert response.json() == payload


def test_get_tasks_grows():
    # 3. GET /tasks returns a list, and grows after a task is created
    initial_response = client.get("/tasks")
    assert initial_response.status_code == 200
    initial_count = len(initial_response.json())

    # Create a new task
    client.post("/tasks", json={"title": "New Task"})

    new_response = client.get("/tasks")
    assert new_response.status_code == 200
    assert len(new_response.json()) == initial_count + 1


def test_create_task_empty_title_fails():
    # 4. Failure case: missing/empty required field returns a 400 error
    payload = {"title": "   ", "done": False}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "Title cannot be empty"
