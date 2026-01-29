# Multi-Agent News Pipeline

A production-style, sequential multi-agent system demonstrating task decomposition, agent isolation, and validation gates using Azure OpenAI. The project consists of a Python-based backend orchestrator and a React-based frontend web interface.

## Architecture

- **Researcher** → Extracts raw facts from the topic.
- **Summarizer** → Condenses facts into an editorial brief.
- **Reporter** → Writes the final article based on the brief.

Each agent is stateless and role-locked. The orchestrator enforces strict sequencing and validation to prevent error propagation.

## Prerequisites

- Python 3.8+
- Node.js 18+
- Azure OpenAI Service credentials

## Setup

### 1. Environment Variables

Create a `.env` file in the root directory. You can copy `.env.example` if it exists, or create a new file with the following keys:

```ini
AZURE_OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your_model_deployment_name
```

### 2. Backend (Python)

Initialize the Python environment and install dependencies.

```bash
# Create a virtual environment (optional but recommended)
python -m venv .venv

# Activate the virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

To run the backend pipeline directly via CLI:

```bash
python main.py
```

### 3. Frontend (React + Vite)

Navigate to the `web` directory to set up the frontend interface.

```bash
cd web

# Install dependencies
npm install

# Start the development server
npm run dev
```

The application will typically run at `http://localhost:5173`.

## API Server

To run the backend as an API server for the frontend to connect to (if applicable):

```bash
uvicorn api.server:app --reload
```

## Project Structure

- `agents/`: Individual agent logic (Researcher, Summarizer, Reporter).
- `orchestrator/`: Manages the flow and state of the pipeline.
- `validators/`: Output validation logic for each agent.
- `web/`: React frontend application.
- `config/`: Configuration settings.
- `api/`: FastAPI server implementation.
