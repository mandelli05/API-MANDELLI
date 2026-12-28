"""
End-to-end tests for the Task API, using an in-memory database.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app

TASKS = "/api/v1/tasks/"


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(bind=engine)
    TestSession = sessionmaker(bind=engine, autoflush=False)

    def override_get_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_create_and_read_task(client):
    created = client.post(TASKS, json={"title": "Learn FastAPI"})
    assert created.status_code == 201
    body = created.json()
    assert body["title"] == "Learn FastAPI"
    assert body["completed"] is False

    read = client.get(f"{TASKS}{body['id']}")
    assert read.status_code == 200
    assert read.json() == body


def test_list_tasks_with_pagination(client):
    for number in range(3):
        client.post(TASKS, json={"title": f"Task {number}"})

    page = client.get(TASKS, params={"skip": 1, "limit": 1})
    assert page.status_code == 200
    assert [task["title"] for task in page.json()] == ["Task 1"]


def test_update_changes_only_the_fields_sent(client):
    task = client.post(TASKS, json={"title": "Write tests", "owner": "matheus"}).json()

    updated = client.put(f"{TASKS}{task['id']}", json={"completed": True})
    assert updated.status_code == 200
    assert updated.json() == {**task, "completed": True}


def test_delete_task(client):
    task = client.post(TASKS, json={"title": "Temporary"}).json()

    deleted = client.delete(f"{TASKS}{task['id']}")
    assert deleted.status_code == 200
    assert deleted.json() == task
    assert client.get(f"{TASKS}{task['id']}").status_code == 404


@pytest.mark.parametrize("method", ["get", "put", "delete"])
def test_unknown_task_returns_404(client, method):
    extra = {"json": {"title": "x"}} if method == "put" else {}
    assert getattr(client, method)(f"{TASKS}999", **extra).status_code == 404


@pytest.mark.parametrize("title", ["", "x" * 201])
def test_invalid_title_is_rejected(client, title):
    assert client.post(TASKS, json={"title": title}).status_code == 422


def test_docs_and_health(client):
    assert client.get("/health").json() == {"status": "healthy"}
    assert client.get("/api/v1/docs").status_code == 200
