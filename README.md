- 🧭 Planner Agent (Intent Detection)
- 📋 Task Agent (Task Management)
- 📅 Calendar Agent (Scheduling)
- 🧠 Memory Agent (Data Handling)

The system processes natural language input and returns structured responses.

---

## ⚙️ Features

- Multi-agent workflow simulation
- Dynamic routing based on user intent
- REST API using FastAPI
- Cloud deployment using Google Cloud Run
- Structured JSON responses for clarity

---

## 🏗️ Architecture


User Input
↓
Planner Agent
↓
Routing Logic
↓
[Task Agent | Calendar Agent | General Agent]
↓
Response Generation


---

## 📡 API Usage

### Endpoint:

POST /agent


### Example Request:
```json
{
  "input": "Schedule meeting at 5 PM"
}
Example Response:
{
  "input": "Schedule meeting at 5 PM",
  "planner": "Identified intent from user input",
  "execution": "Calendar Agent scheduled event",
  "result": "Event scheduled"
}

---

🛠️ Tech Stack
Python
FastAPI
Google Cloud Run
Docker
Google ADK (architecture inspiration)

---

🚀 Deployment
Build:
gcloud builds submit --tag gcr.io/<PROJECT_ID>/multi-agent
Deploy:
gcloud run deploy multi-agent \
  --image gcr.io/<PROJECT_ID>/multi-agent \
  --platform managed \
  --region asia-south1 \
  --allow-unauthenticated

---
  
📁 Project Structure
multi_agent_assistant/
│── main.py
│── agent.py
│── tools.py
│── db.py
│── Dockerfile
│── requirements.txt
│── .env

---

🎯 Key Highlights
Demonstrates multi-agent coordination
Shows intent-based routing
Designed for scalability and modularity
Easily extendable to real-world integrations

---

🎬 Demo
Explain in demo:
Input → Planner → Agent → Output
Show real API call using /agent

---

📌 Future Improvements
Real database integration (Firestore / AlloyDB)
Google Calendar API integration
Frontend dashboard
Persistent memory


👤 Author
Aayush Kumar Singh
