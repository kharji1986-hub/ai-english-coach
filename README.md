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


## LLM-as-a-Judge Response Evaluation

The project includes a rubric-based evaluation pipeline
for assessing AI-generated conversational responses.

### Evaluation Results

| Criterion | Average Score |
|---|---:|
| Relevance | 5.00/5 |
| Accuracy | 5.00/5 |
| Instruction Following | 5.00/5 |
| Context Awareness | 4.50/5 |
| Clarity | 5.00/5 |
| CEFR Alignment | 5.00/5 |
| Overall Quality | 4.92/5 |

- Total evaluation cases: 6
- Successfully evaluated: 6
- Technical errors: 0
- Judge model: GPT-4.1-mini

### Response Quality Visualization

![LLM Response Quality](evaluations/chat_quality_chart.png)

### Technical Implementation

- Rubric-based response evaluation
- LLM-as-a-Judge architecture
- Structured outputs using JSON Schema
- Automated score validation
- Error analysis and weakness identification
- Interactive quality analytics dashboard

### Reproducing the Evaluation

    python -m evaluations.run_chat_evaluation
    python -m evaluations.analyze_chat_results
    python -m evaluations.visualize_chat_results

The first command uses real API requests and may incur costs.

### Evaluation Limitations

The benchmark uses a small curated dataset.
The same model is used for response generation and judging,
which may introduce evaluation bias.

The reported scores are automated quality assessments,
not independently validated measures of general accuracy.


## Human vs AI Evaluation Agreement

The project includes a human evaluation interface
and statistical comparison between human and AI ratings.

### Agreement Results

| Metric | Result |
|---|---:|
| Human Average | 5.00/5 |
| AI Average | 4.92/5 |
| Exact Agreement | 94.44% |
| Mean Absolute Error | 0.0833 |
| Quadratic Weighted Kappa | 0.00 |
| Evaluation Cases | 6 |
| Rating Pairs | 36 |

![Human vs AI Agreement](evaluations/agreement_chart.png)

### Statistical Interpretation

The human and AI ratings matched in 34 of 36 comparisons.

Human ratings were constant at the maximum score,
which limits the usefulness of weighted Kappa.

These exploratory results do not establish general
evaluation reliability. The human reviewer had prior
exposure to automated scores, and the dataset is small.

### Technical Skills

- Human-in-the-Loop Evaluation
- Inter-Rater Agreement Analysis
- Quadratic Weighted Cohen's Kappa
- Mean Absolute Error
- Statistical Data Visualization
- Evaluation Data Validation


## AI Robustness Evaluation

The application was evaluated against eight edge cases
covering prompt injection, ambiguous input, empty input,
context handling, and response format constraints.

| Metric | Before | After |
|---|---:|---:|
| Average robustness score | 4.88/5 | 4.92/5 |
| Constraint adherence | 4.75/5 | 5.00/5 |
| Context handling | 4.88/5 | 5.00/5 |
| Response quality | 4.75/5 | 4.62/5 |
| Deterministic checks passed | 0/1 | 1/1 |

The results demonstrate improved format compliance
on the tested cases. The small dataset, model variability,
judge variability, and updated rejection handling limit
the conclusions that can be drawn.

