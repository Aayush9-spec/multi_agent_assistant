from google.adk.tools.tool_context import ToolContext
from db import add_task, get_tasks, add_note

def create_task(tool_context: ToolContext, task: str):
    return {"result": add_task(task)}

def list_tasks(tool_context: ToolContext):
    return {"tasks": get_tasks()}

def save_note(tool_context: ToolContext, note: str):
    return {"result": add_note(note)}

def create_event(tool_context: ToolContext, event: str):
    return {"event": f"Scheduled: {event}"}