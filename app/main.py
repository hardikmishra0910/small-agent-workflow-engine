"""
FastAPI application entry point for the Agent Workflow Engine.
"""

from fastapi import FastAPI
from app.api.workflows import router as workflow_router
from app.core.registry import tool_registry
from app.tools.code_tools import register_code_tools

app = FastAPI(
    title="Agent Workflow Engine",
    description="A simplified workflow engine for building agent workflows",
    version="1.0.0"
)

# Register tools on startup
@app.on_event("startup")
async def startup_event():
    register_code_tools(tool_registry)

# Include routers
app.include_router(workflow_router, prefix="/graph", tags=["workflows"])

@app.get("/")
async def root():
    return {"message": "Agent Workflow Engine is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}