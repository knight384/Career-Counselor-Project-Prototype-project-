import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 1. Check env file loads
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
api_key = os.getenv("OPENAI_API_KEY")
model   = os.getenv("OPENAI_MODEL")
print(f"[1] .env loaded: API_KEY={'SET' if api_key else 'MISSING'}, MODEL={model}")

# 2. Check all imports
from crewai import Agent, Task, Crew, Process
from memory import ConversationMemory
from crew import CareerCounselorCrew
print("[2] All imports: OK")

# 3. Try constructing the crew (no API call)
dummy = CareerCounselorCrew(
    user_data={
        "name": "Test",
        "current_skills": "Python",
        "interests": "AI",
        "education": "BTech",
        "experience": "0",
        "target_role": "Data Scientist",
    },
    past_context="",
)
print(f"[3] CareerCounselorCrew init: OK  (llm={dummy.llm})")

# 4. Try constructing memory
mem = ConversationMemory()
print(f"[4] ConversationMemory init: OK  (file={mem.memory_file})")

print()
print("==> Project is READY.")
print("    Run with: venv313\\Scripts\\python.exe main.py")
print("    Or double-click run.bat")
