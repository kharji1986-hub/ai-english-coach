# AI English Coach

[![Automated Tests](https://github.com/kharji1986-hub/ai-english-coach/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kharji1986-hub/ai-english-coach/actions/workflows/tests.yml)


An AI-powered English learning application designed to help users improve their grammar, vocabulary, written fluency, and communication skills through personalized AI interactions.

## Live Demo

[Launch AI English Coach](https://ai-english-coach-1sr6.onrender.com/)

## Key Features

- Interactive AI-powered English conversations.
- Adaptive learning based on CEFR levels (A1–C2).
- Automated grammar correction and explanations.
- Context-aware conversation memory.
- Speech recognition and voice interaction.
- Text-to-speech functionality.
- Learning progress and word-count tracking.
- AI-powered English performance evaluation.
- Personalized feedback and recommended exercises.
- Responsive desktop and mobile interface.

## AI Evaluation System

The application analyzes student messages and generates personalized feedback across six categories:

- Grammar
- Vocabulary
- Written Fluency
- Strengths
- Areas for Improvement
- Recommended Practice

The evaluation system uses prompt engineering, contextual analysis, and input validation to generate constructive feedback based on the student's actual messages.

A minimum of three student messages is required before an evaluation can be generated.

The evaluation provides formative learning feedback rather than a formal CEFR certification or standardized proficiency assessment.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Integration | OpenAI Responses API |
| AI Model | GPT-4.1 mini |
| Frontend | HTML5, CSS3, JavaScript |
| Voice Interaction | Web Speech API |
| Server | Uvicorn |
| Deployment | Render |
| Version Control | Git and GitHub |
| Development Environment | GitHub Codespaces |

## System Architecture

User Interface → FastAPI Backend → OpenAI API → FastAPI Backend → User Interface

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/chat` | AI conversation and contextual responses |
| POST | `/grammar/check` | Grammar correction and feedback |
| POST | `/evaluate` | Personalized English performance evaluation |

## Quality Assurance

Manual functional testing includes:

- Grammar correction accuracy.
- Conversation context retention.
- Evaluation of student-generated messages.
- Insufficient-input validation.
- Conversation and evaluation reset behavior.
- Production deployment verification.

## Security

- API credentials are managed through environment variables.
- Secret keys are not stored in the source code.
- Backend error handling limits the exposure of internal application details.

## Technical Competencies

- AI Application Development
- Python Programming
- REST API Development
- Prompt Engineering
- Large Language Model (LLM) Integration
- AI Output Evaluation
- Conversation Context Management
- Input Validation
- Software Quality Assurance
- Frontend Development
- Cloud Deployment
- Git Version Control

## Project Status

Actively developed and deployed.

## Future Improvements

- Expanded automated testing.
- Advanced learning analytics.
- More comprehensive language assessment.
- Improved application reliability and security.

## Developer

Ahmed Alkharji

[GitHub Profile](https://github.com/kharji1986-hub)

## AI Model Evaluation and Statistical Analysis

The project includes an automated evaluation framework
that benchmarks grammar correction using real OpenAI API
responses.

### Benchmark Results

| Metric | Result |
|---|---:|
| Total evaluation cases | 20 |
| Grammar categories | 13 |
| Passed cases | 20 |
| Failed cases | 0 |
| API errors | 0 |
| Normalized exact match accuracy | 100% |
| Mean response time | 2.894 seconds |
| Median response time | 2.682 seconds |
| Minimum response time | 2.372 seconds |
| Maximum response time | 5.516 seconds |
| Standard deviation | 0.695 seconds |

### Evaluation Accuracy by Category

![Evaluation Accuracy](evaluations/accuracy_chart.png)

### Response Latency Analysis

![Response Latency](evaluations/latency_chart.png)

### Reproducing the Evaluation

Install the development dependencies:

    pip install -r requirements-dev.txt

Configure your OPENAI_API_KEY environment variable,
then run:

    python -m evaluations.run_evaluation
    python -m evaluations.analyze_results
    python -m evaluations.visualize_results

The evaluation uses real API requests and may incur costs.

### Evaluation Limitations

The reported accuracy represents normalized exact matches
on a curated dataset of 20 cases. It does not establish
general model accuracy. Valid alternative corrections
may be classified as failures.

### Data Science Competencies

- Dataset engineering
- AI model benchmarking
- Statistical analysis
- Performance measurement
- Data visualization with Matplotlib
- Automated evaluation and reporting
- Reproducible evaluation pipelines


## Interactive AI Performance Dashboard

Explore the interactive analytics dashboard:

[Launch AI Performance Dashboard](https://ai-english-coach-1sr6.onrender.com/static/analytics.html)

Features:

- Interactive accuracy and latency charts
- Category-level performance analysis
- P95 latency measurement
- Statistical performance metrics
- Responsive dashboard design

The dashboard displays saved benchmark results,
not real-time production monitoring.

