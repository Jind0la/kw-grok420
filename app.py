from fastapi import FastAPI, Body
from pydantic import BaseModel
from uuid import uuid4
import uvicorn

app = FastAPI(title="Knowwhere Memory MCP Server")

# ====================== TOOLS DEFINITION ======================
class RememberRequest(BaseModel):
    content: str
    source: str = "conversation"
    user_id: str = "test-user"

class RecallRequest(BaseModel):
    query: str
    limit: int = 10
    user_id: str = "test-user"

# ====================== ENDPOINTS ======================
@app.get("/tools")
async def list_tools():
    return [
        {
            "name": "remember",
            "description": "Store a new enriched memory unit",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "content": {"type": "string"},
                    "source": {"type": "string"},
                    "user_id": {"type": "string"}
                },
                "required": ["content"]
            }
        },
        {
            "name": "recall",
            "description": "Semantic recall with fraktal layers",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "limit": {"type": "integer"},
                    "user_id": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    ]

@app.post("/call")
async def call_tool(request: dict = Body(...)):
    tool_name = request.get("name")
    arguments = request.get("arguments", {})

    if tool_name == "remember":
        print(f"✅ Remember: {arguments.get('content')[:80]}...")
        return {
            "memory_id": str(uuid4()),
            "status": "created",
            "significance_score": 0.65
        }
    elif tool_name == "recall":
        print(f"🔍 Recall: {arguments.get('query')}")
        return {
            "results": [
                {"memory_id": "mem-sarah-berlin", "content": "Sarah und ich hatten unser erstes Date in Berlin...", "similarity": 0.91},
                {"memory_id": "mem-async", "content": "Ich bevorzuge async/await in Python...", "similarity": 0.87}
            ]
        }
    return {"error": "Unknown tool"}

# ====================== START ======================
if __name__ == "__main__":
    print("🚀 Knowwhere MCP Server läuft auf http://localhost:8000")
    print("   Tools: http://localhost:8000/tools")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)