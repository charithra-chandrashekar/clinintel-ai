# ClinIntel AI

An AI-powered clinical trial discovery and research assistant.

## Overview

ClinIntel AI is an AI-powered application designed to help users discover relevant clinical trials using natural language queries.

Instead of manually navigating clinical trial databases and applying multiple filters, users can describe what they are looking for in plain English. The application interprets the request, extracts relevant search criteria, and retrieves matching clinical trials.

For example:

> Find recruiting clinical trials for non-small cell lung cancer involving immunotherapy.

ClinIntel AI interprets the request, identifies the disease and intervention, and searches for relevant clinical trials.

## Key Features

- **Natural Language Search:** Search for clinical trials using everyday language.
- **AI-Powered Query Interpretation:** Uses a Large Language Model (LLM) to understand user queries and extract relevant search parameters.
- **Structured Query Processing:** Converts natural language requests into structured search criteria.
- **Clinical Trial Discovery:** Retrieves matching clinical trials based on the interpreted criteria.
- **Clarification Handling:** Requests additional information when a query does not contain sufficient details.
- **Local LLM Support:** Uses locally hosted language models through Ollama.

## Technology Stack

| Component        | Technology        |
| ---------------- | ----------------- |
| Frontend         | React, TypeScript |
| Backend          | Python, FastAPI   |
| AI Orchestration | LangGraph         |
| Language Models  | Ollama (Qwen3)    |
| Data Validation  | Pydantic          |
| Testing          | Pytest            |

## How It Works

The application follows a simple workflow:

1. **User Input:** The user submits a natural language clinical trial search request.
2. **Query Interpretation:** The LLM analyses the request and identifies relevant information such as the disease or condition and intervention.
3. **Structured Output:** The interpreted request is converted into a structured query and validated.
4. **Workflow Routing:** LangGraph manages the workflow and determines whether the query can proceed or requires clarification.
5. **Trial Search:** The backend searches for matching clinical trials.
6. **Results:** Matching clinical trials and relevant information are returned to the frontend.

## Project Structure

```text
clinintelAI/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── agent.py
│   │   ├── schemas.py
│   │   ├── trial_search.py
│   │   └── config.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── pytest.ini
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

_Note: The structure above represents the main project components. Individual files may vary as development progresses._

## Prerequisites

Before running the application, ensure you have:

- Python 3.11 or later (use a version supported by the project's dependencies).
- Node.js and npm.
- Ollama installed and running.
- A supported Ollama language model downloaded locally.

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd clinintelAI
```

### 2. Set up the backend

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a Python virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Set up Ollama

Install Ollama and download the required model.

For example:

```bash
ollama pull qwen3:8b
```

Ensure Ollama is running before starting the backend.

### 4. Configure environment variables

Create a `.env` file in the backend directory and configure the required application settings.

For example:

```env
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=qwen3:8b
```

Refer to the application's configuration file for the exact environment variables required.

### 5. Start the backend

From the backend directory:

```bash
uvicorn app.main:app --reload --port 8000
```

The backend will be available at:

```text
http://localhost:8000
```

FastAPI interactive API documentation:

```text
http://localhost:8000/docs
```

### 6. Set up the frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will typically be available at:

```text
http://localhost:5173
```

## Running Tests

Navigate to the backend directory and execute:

```bash
python -m pytest -q
```

This runs the backend test suite.

## Usage

1. Open the ClinIntel AI frontend in your browser.
2. Enter a clinical trial search request in natural language.
3. Submit the request.
4. The AI interprets the query and identifies the relevant search criteria.
5. Review the matching clinical trials returned by the application.

### Example Queries

```text
Find recruiting clinical trials for non-small cell lung cancer
involving immunotherapy.
```

```text
Find clinical trials related to breast cancer involving targeted therapy.
```

```text
Search for clinical trials for diabetes.
```

## Project Objective

The goal of ClinIntel AI is to explore how Large Language Models and agentic AI workflows can simplify clinical trial discovery.

The project focuses on combining natural language understanding, structured information extraction, workflow orchestration, and external data retrieval into a practical application.

**Disclaimer:** ClinIntel AI is an experimental research and discovery tool. It is not intended to provide medical advice, determine patient eligibility, or replace professional medical judgement.

## Current Status

ClinIntel AI is under active development. Features, architecture, and supported search capabilities may evolve as the project progresses.
