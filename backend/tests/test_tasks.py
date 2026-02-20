import sys
import os
import pytest

# Add backend folder to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app
from models import db


@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    client = app.test_client()

    with app.app_context():
        db.create_all()

    yield client

    with app.app_context():
        db.drop_all()


def test_create_task(client):
    response = client.post('/tasks', json={
        "title": "Test Task"
    })
    assert response.status_code == 201


def test_empty_title(client):
    response = client.post('/tasks', json={
        "title": ""
    })
    assert response.status_code == 400


def test_get_tasks(client):
    client.post('/tasks', json={"title": "Task 1"})
    response = client.get('/tasks')
    assert response.status_code == 200
    assert len(response.get_json()) == 1