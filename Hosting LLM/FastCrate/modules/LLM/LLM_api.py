from fastapi import FastAPI
import subprocess
import json
from fastapi import APIRouter
from pydantic import BaseModel
import re
APIRouter=APIRouter(prefix = "/api/v1/LLM",tags=["private LLM"])
class PromptRequest(BaseModel):
    prompt: str

@APIRouter.post("/generate")
def generate(query:PromptRequest):
    ollama_path = r"C:\Users\LENOVO\AppData\Local\Programs\Ollama\ollama.exe"
    result = subprocess.run(
        [ollama_path, "run", "gpt-oss:20b", query.prompt],
        capture_output=True, text=True
    )
    response = result.stdout.strip()

    return {"response":response}
