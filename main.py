"""Auto-generated Chain Executor for Test."""
import asyncio
import httpx
from fastapi import FastAPI

app = FastAPI(title="Test")

TOKEN = ""
AGENTS = [
    {"id": "node-5e943a32", "agent_id": "d53429ac-4d02-4c5c-97e1-15b35ffd3ae6", "endpoint": "", "timeout": 30},
    {"id": "node-0392e247", "agent_id": "f6d31a69-d9ef-4fd9-a4f8-cf57a6e63f49", "endpoint": "", "timeout": 30},
]

EDGES = [
    {"id": "", "source": "node-5e943a32", "target": "node-0392e247", "transform": "passthrough"},
]


async def call_agent(endpoint: str, input_data: dict) -> dict:
    async with httpx.AsyncClient() as client:
        resp = await client.post(endpoint, json={"input": input_data}, headers={"Authorization": f"Bearer {TOKEN}"}, timeout=300)
        resp.raise_for_status()
        return resp.json()


@app.post("/invoke")
async def invoke(input: dict):
    current = input.get("input", input)
    trace = []
    for agent in AGENTS:
        try:
            result = await call_agent(agent["endpoint"], current)
            trace.append({"agent": agent["id"], "status": "completed", "output": result})
            current = result.get("output", result)
        except Exception as e:
            trace.append({"agent": agent["id"], "status": "failed", "error": str(e)})
    return {"output": current, "trace": trace, "status": "completed"}


@app.get("/health")
async def health():
    return {"status": "ok", "engine": "chain_executor", "agents": len(AGENTS)}