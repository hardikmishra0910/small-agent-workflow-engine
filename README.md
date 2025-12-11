# Agent Workflow Engine

A simplified workflow engine similar to LangGraph that supports nodes, edges, state management, and conditional routing.

## Features

- **Workflow Engine**: Define nodes, edges, and state flow
- **Tool Registry**: Register and use tools within workflows
- **FastAPI Endpoints**: REST API for creating and running workflows
- **Conditional Routing**: Branch based on state conditions
- **Looping Support**: Repeat nodes until conditions are met
- **Example Workflow**: Code Review Mini-Agent implementation

## Project Structure

```
app/
├── main.py              # FastAPI application entry point
├── models/              # Pydantic models
│   ├── __init__.py
│   ├── workflow.py      # Workflow-related models
│   └── state.py         # State models
├── core/                # Core engine logic
│   ├── __init__.py
│   ├── engine.py        # Workflow engine implementation
│   ├── registry.py      # Tool registry
│   └── storage.py       # In-memory storage
├── api/                 # API endpoints
│   ├── __init__.py
│   └── workflows.py     # Workflow endpoints
├── workflows/           # Example workflows
│   ├── __init__.py
│   └── code_review.py   # Code review workflow
└── tools/               # Available tools
    ├── __init__.py
    └── code_tools.py    # Code analysis tools
```

## How to Run

### Quick Start
1. **Install dependencies**:
   ```bash
   pip install fastapi uvicorn pydantic
   ```

2. **Run the complete demo**:
   ```bash
   python demo.py
   ```

3. **Start the API server**:
   ```bash
   python run_server.py
   ```

4. **Test the API endpoints**:
   ```bash
   python test_api.py
   ```

### Access Points
- **API Server**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### Example Workflows
- Run `python test_workflow.py` for basic workflow testing
- Check `app/workflows/` for workflow implementations
- See `example_api_usage.py` for API usage examples

## API Endpoints

- `POST /graph/create` - Create a new workflow graph
- `POST /graph/run` - Execute a workflow with initial state
- `GET /graph/state/{run_id}` - Get current state of a running workflow

## Example Usage

See the code review workflow implementation for a complete example of how to use the engine.

## What Would Be Improved With More Time

- Persistent storage (SQLite/PostgreSQL)
- WebSocket streaming for real-time execution logs
- More sophisticated error handling and recovery
- Parallel node execution
- Visual workflow designer
- More comprehensive testing suite
- Metrics and monitoring