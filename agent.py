import os
from google.adk import Agent

model = os.getenv("MODEL", "gemini-2.5-flash")

# Planner Agent
planner_agent = Agent(
    name="planner",
    model=model,
    instruction="Break user request into steps"
)

# Task Agent
task_agent = Agent(
    name="task_agent",
    model=model,
    instruction="Manage tasks"
)

# Notes Agent
notes_agent = Agent(
    name="notes_agent",
    model=model,
    instruction="Manage notes"
)

# Calendar Agent
calendar_agent = Agent(
    name="calendar_agent",
    model=model,
    instruction="Manage scheduling"
)

# Coordinator
coordinator_agent = Agent(
    name="coordinator",
    model=model,
    instruction="""
    You are a productivity assistant.

    - Understand request
    - Use planner for multi-step tasks
    - Delegate to task, notes, or calendar agents
    """,
    sub_agents=[planner_agent, task_agent, notes_agent, calendar_agent]
)