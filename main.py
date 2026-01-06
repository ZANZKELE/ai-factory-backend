from fastapi import FastAPI
from core.master_ai import build_industry_agents

app = FastAPI(title="AI Factory")

@app.get("/")
def root():
    return {"status": "AI Factory Backend Running"}

@app.post("/generate-industry-agents")
def generate_agents(industry: str):
    return build_industry_agents(industry)
