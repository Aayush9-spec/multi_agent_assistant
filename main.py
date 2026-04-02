from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Request(BaseModel):
    input: str

@app.get("/")
def home():
    return {"status": "Multi-Agent Assistant Running"}


@app.post("/agent")
def run_agent(req: Request):
    input_text = req.input.lower()

    if "task" in input_text:
        action = "Task Agent executed task creation"
        output = "Task added successfully"
    elif "schedule" in input_text:
        action = "Calendar Agent scheduled event"
        output = "Event scheduled"
    else:
        action = "General Agent processed request"
        output = "Request handled"

    return {
        "input": req.input,
        "planner": "Identified intent from user input",
        "execution": action,
        "result": output
    }