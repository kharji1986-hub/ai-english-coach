import json
from unittest.mock import patch

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_grammar_check():
    mock_feedback = {
        "original_text": "He go to school.",
        "corrected": "He goes to school.",
        "explanation": "Use 'goes' with 'he'.",
        "natural": "He goes to school."
    }

    with patch("main.OpenAI") as mock_openai:
        mock_openai.return_value.responses.create.return_value.output_text = (
            json.dumps({
                "corrected": mock_feedback["corrected"],
                "explanation": mock_feedback["explanation"],
                "natural": mock_feedback["natural"]
            })
        )

        response = client.post(
            "/grammar/check",
            json={"text": "He go to school."}
        )

    assert response.status_code == 200
    assert response.json() == mock_feedback


def test_chat():
    with patch("main.OpenAI") as mock_openai:
        mock_openai.return_value.responses.create.return_value.output_text = (
            "Hello! How are you today?"
        )

        response = client.post(
            "/chat",
            json={
                "level": "A2",
                "message": "Hello",
                "history": []
            }
        )

    assert response.status_code == 200
    assert response.json() == {
        "reply": "Hello! How are you today?"
    }


def test_evaluation_success():
    history = [
        {"role": "user", "content": "I go to work yesterday."},
        {"role": "assistant", "content": "Use went instead of go."},
        {"role": "user", "content": "I have two childrens."},
        {"role": "user", "content": "I like learning English."}
    ]

    with patch("main.OpenAI") as mock_openai:
        mock_openai.return_value.responses.create.return_value.output_text = (
            "Practice past tense and irregular plural nouns."
        )

        response = client.post(
            "/evaluate",
            json={"level": "A2", "history": history}
        )

        api_input = (
            mock_openai.return_value.responses.create.call_args.kwargs["input"]
        )

        assert api_input == (
            "I go to work yesterday.\n"
            "I have two childrens.\n"
            "I like learning English."
        )

    assert response.status_code == 200
    assert response.json() == {
        "feedback": "Practice past tense and irregular plural nouns."
    }


def test_evaluation_insufficient_messages():
    with patch("main.OpenAI") as mock_openai:
        response = client.post(
            "/evaluate",
            json={
                "level": "A2",
                "history": [
                    {"role": "user", "content": "Hello"}
                ]
            }
        )

        mock_openai.assert_not_called()

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Please send at least 3 messages before evaluation."
    }


def test_evaluation_api_failure():
    history = [
        {"role": "user", "content": "Hello"},
        {"role": "user", "content": "I like English."},
        {"role": "user", "content": "I want to improve."}
    ]

    with patch("main.OpenAI") as mock_openai:
        mock_openai.return_value.responses.create.side_effect = (
            Exception("Simulated API failure")
        )

        response = client.post(
            "/evaluate",
            json={"level": "A2", "history": history}
        )

    assert response.status_code == 500
    assert response.json() == {
        "detail": "Unable to evaluate your English."
    }
