from fastapi import FastAPI, Request
from generate import generate_text

app = FastAPI()

@app.get("/")
def root():
    return {"message": "LLaMA3.1 API is running."}

@app.post("/generate")
async def generate(request: Request):
    data = await request.json()
    prompt = data.get("prompt", "")
    output = generate_text(prompt)
    return {"response": output}
