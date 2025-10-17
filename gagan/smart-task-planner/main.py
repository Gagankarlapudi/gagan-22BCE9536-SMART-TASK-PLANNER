from fastapi import FastAPI
from pydantic import BaseModel
import openai
import os
from dotenv import load_dotenv
from datetime import date

# Load .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="Smart Task Planner", description="Break goals into actionable tasks using AI")

# Input data model
class GoalInput(BaseModel):
    goal_text: str
    start_date: str = str(date.today())
    target_date: str = None

# Root endpoint
@app.get("/")
def home():
    return {"message": "Smart Task Planner API is running!"}

# Generate plan endpoint
@app.post("/api/plan")
def generate_plan(data: GoalInput):
    prompt = f"""
    Break down this goal into actionable tasks with deadlines.
    Goal: {data.goal_text}
    Start date: {data.start_date}
    Target date: {data.target_date}
    Return the answer in JSON format like:
    [
        {{ "task": "Task name", "duration_days": 2, "depends_on": [] }}
    ]
    """

    try:
        # Use new OpenAI Chat API
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a project planning assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        result = response.choices[0].message.content
        return {"goal": data.goal_text, "plan": result}

    except Exception as e:
        return {"error": str(e)}
