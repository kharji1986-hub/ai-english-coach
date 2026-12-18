from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.mark.parametrize("message", ["", " ", "\t\n"])
def test_empty_chat_message(message):
    with patch("main.OpenAI") as mock_openai:
        response = TestClient(app).post(
            "/chat",
            json={
                "level": "A1",
                "message": message,
                "history": []
            }
        )

        assert response.status_code == 400
        assert response.json() == {
            "detail": "Please enter a valid message."
        }

        mock_openai.assert_not_called()
