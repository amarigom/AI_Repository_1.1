from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent_brain import ResearchAgent
from memory_config import MemoryManager

app = FastAPI(title="Agente Modular API")

# --- CONFIGURACIÓN DE CORS (El Puente) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # En producción pondrías la URL de tu React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent_logic = ResearchAgent()
memory = MemoryManager()

class Query(BaseModel):
    text: str

@app.post("/ask")
async def ask_agent(query: Query):
    executor = agent_logic.get_executor()
    context = memory.get_history_string()
    
    response = executor.invoke({
        "input": query.text,
        "chat_history": context
    })
    
    memory.add_message("User", query.text)
    memory.add_message("AI", response["output"])
    
    return {"answer": response["output"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)