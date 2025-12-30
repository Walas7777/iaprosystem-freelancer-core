from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="IAProSystem Freelancer API")

class CommandRequest(BaseModel):
    user_id: str
    session_id: str
    input_type: str
    content: str
    timestamp: str = None

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/command")
async def handle_command(request: CommandRequest):
    # Lógica simplificada para el despliegue inicial
    return {
        "status": "success",
        "agent": "orchestrator",
        "message": f"Recibido: {request.content}. El sistema está operativo.",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
