Smart Task Planner
Objective

Break user goals into actionable tasks with timelines using AI reasoning.
The planner helps organize goals, estimate deadlines, and manage dependencies.

Features

Input a goal (e.g., "Launch a product in 2 weeks")

AI breaks it down into tasks with suggested deadlines

Shows dependencies between tasks

Interactive API via FastAPI /docs

Tech Stack

Backend: Python, FastAPI

AI Model: OpenAI GPT (ChatCompletion API)

Environment: Virtualenv

Dependencies: fastapi, uvicorn, openai==1.27.0, python-dotenv

Setup Instructions
1. Clone the repository

git clone https://github.com/upendra-tata/smart-task-planner.git

cd smart-task-planner

2. Create and activate a virtual environment

Windows:
python -m venv venv
venv\Scripts\activate

Mac / Linux:
python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Add your OpenAI API key

Create a file named .env in the project root:
OPENAI_API_KEY=your_openai_api_key_here

⚠️ Do not commit .env to GitHub. Add it to .gitignore.

5. Run the backend API

uvicorn main:app --reload

6. Open the API docs

Open your browser: http://127.0.0.1:8000/docs

Test the POST /api/plan endpoint.

Example Input

{
"goal_text": "Launch a product in 2 weeks",
"start_date": "2025-10-14",
"target_date": "2025-10-28"
}

Example Output

[
{"task": "Market research", "duration_days": 3, "depends_on": []},
{"task": "Design prototype", "duration_days": 4, "depends_on": ["Market research"]},
{"task": "Testing", "duration_days": 3, "depends_on": ["Design prototype"]},
{"task": "Launch", "duration_days": 1, "depends_on": ["Testing"]}
]

.gitignore (recommended)

venv/
.env
pycache/
*.pyc

License

This project is for learning purposes and can be shared.
