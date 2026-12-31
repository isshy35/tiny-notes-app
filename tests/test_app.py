
from unittest.mock import MagicMock

import app as notes_app


def test_home():
    client = notes_app.app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to the Tiny Notes App!" in response.data


def test_health():
    client = notes_app.app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_get_notes(monkeypatch):
    client = notes_app.app.test_client()

    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    mock_cursor.fetchall.return_value = [
        {"id": 1, "content": "Testing PostgreSQL"},
        {"id": 2, "content": "Learning pytest"}
    ]

    monkeypatch.setattr(
        notes_app, "get_connection", lambda: mock_conn
    )

    response = client.get("/notes")

    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_create_note(monkeypatch):
    client = notes_app.app.test_client()

    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    mock_cursor.fetchone.return_value = {
        "id": 3,
        "content": "My automated test note"
    }

    monkeypatch.setattr(
        notes_app, "get_connection", lambda: mock_conn
    )

    response = client.post(
        "/notes",
        json={"content": "My automated test note"}
    )

    assert response.status_code == 201
    assert response.get_json()["content"] == "My automated test note"


def test_empty_note_returns_400():
    client = notes_app.app.test_client()

    response = client.post(
        "/notes",
        json={"content": ""}
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == (
        "Note content is required and cannot be empty"
    )

def test_intentional_ci_failure():
    assert 1 == 2