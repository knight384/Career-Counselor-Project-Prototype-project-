# 🎓 AI Career Counselor — Powered by CrewAI

A multi-agent AI system that delivers a **personalized career roadmap** by analyzing your skills, identifying gaps, recommending courses, and charting a 12-month action plan.

Built with **CrewAI**, **OpenAI GPT**, and **Python** — ideal for college assignments demonstrating multi-agent collaboration.

---

## 📐 Project Architecture

```
User Input
    │
    ▼
┌─────────────────────┐
│  Agent 1            │
│  Profile Analyzer   │  → Extracts skills, interests, goals
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Agent 2            │
│  Skill Gap Analyzer │  → Compares current skills vs role requirements
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Agent 3            │
│  Course Recommender │  → Suggests courses, projects, books
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Agent 4            │
│  Career Advisor     │  → Generates 12-month roadmap + motivation
└────────┬────────────┘
         │
         ▼
  Structured Report
  (displayed + saved)
```

**Process**: Sequential — each agent receives the output of all prior agents as context.

---

## 📁 File Structure

```
career-counselor/
├── main.py            # Entry point — collects input, runs crew, displays output
├── crew.py            # Agents, Tasks, and Crew definition
├── agents.yaml        # Agent roles, goals, backstories
├── tasks.yaml         # Task descriptions and expected outputs
├── memory.py          # JSON-based conversation memory across sessions
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
└── README.md          # This file
```

---

## 🤖 Agent Descriptions

| Agent | Role | Responsibility |
|-------|------|----------------|
| **Profile Analyzer** | Student Profile Analyst | Parses raw user input into a structured profile |
| **Skill Gap Analyzer** | Gap Assessment Specialist | Identifies what the user needs to learn for their target role |
| **Course Recommender** | Learning Resource Curator | Maps each skill gap to specific courses and projects |
| **Career Advisor** | Career Roadmap Strategist | Synthesizes everything into a 12-month career plan |

---

## ⚙️ Setup Instructions

### 1. Clone / Download the Project

```bash
# If using git
git clone <your-repo-url>
cd career-counselor

# Or just navigate to the folder
cd career-counselor
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add Your OpenAI API Key

```bash
# Copy the example file
cp .env.example .env
```

Then open `.env` in any text editor and replace the placeholder:

```
OPENAI_API_KEY=sk-your-actual-key-here
OPENAI_MODEL=gpt-4o-mini
```

> 💡 Get a free API key at [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

---

## ▶️ How to Run

```bash
python main.py
```

You will be prompted to enter:
- Your name
- Current skills
- Interests
- Education
- Years of experience
- Target career role

---

## 📋 Sample Input / Output

### Sample Input

```
Your Name: Priya Sharma
Current Skills: Python, HTML, CSS, Excel, SQL basics
Interests: data analysis, machine learning, visualization
Education: B.Tech Computer Science (3rd year)
Years of Experience: 0
Target Role: Data Scientist
```

### Sample Output Structure

```
==============================================================
           📋 YOUR PERSONALIZED CAREER REPORT
==============================================================

## USER PROFILE SUMMARY
- Name: Priya Sharma
- Background: B.Tech CSE, 3rd Year
- Current Skills: Python, HTML, CSS, Excel, SQL basics
- Interests: Data Analysis, Machine Learning, Visualization
- Target Role: Data Scientist

## SKILL GAP ANALYSIS
✅ Already Has: Python, SQL basics, Excel
❌ Priority 1 (Critical): Pandas, NumPy, Scikit-learn, Statistics
❌ Priority 2 (Important): TensorFlow/PyTorch, Feature Engineering, EDA
❌ Priority 3 (Good to have): Deep Learning, MLOps, Cloud (AWS/GCP)

## RECOMMENDED COURSES
| Skill          | Course                    | Platform | Free/Paid | Duration |
|----------------|---------------------------|----------|-----------|----------|
| Pandas/NumPy   | Python for Data Science   | Coursera | Free      | 4 weeks  |
| ML Basics      | Machine Learning by Andrew Ng | Coursera | Free  | 11 weeks |
| ...

## 12-MONTH CAREER ROADMAP
Phase 1 (Month 1–2): Learn Pandas, NumPy, Matplotlib — complete 2 Kaggle notebooks
Phase 2 (Month 3–4): Statistics + Scikit-learn — build 1 ML project
...
Phase 6 (Month 11–12): Apply to 20 companies, ace 3 mock interviews

💪 You've got this, Priya!
```

---

## 🧠 Conversation Memory

The project includes a `memory.py` module that:
- **Saves** each session to `career_memory.json`
- **Loads** prior session context for returning users
- Keeps the last **3 sessions** per user

This simulates multi-turn memory across separate runs.

---

## 🔧 Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | required | Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model to use (cost vs quality) |

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `crewai` | Multi-agent orchestration framework |
| `langchain-openai` | OpenAI LLM integration |
| `openai` | OpenAI API client |
| `python-dotenv` | Load environment variables from `.env` |
| `pyyaml` | Parse YAML config files |

---

## 🛑 Troubleshooting

| Problem | Solution |
|---------|----------|
| `OPENAI_API_KEY not found` | Make sure `.env` exists and has the correct key |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `RateLimitError` | Your OpenAI account has hit its rate limit; wait or upgrade |
| `Slow output` | Normal — 4 agents each make an LLM call; takes ~30–60 seconds |

---

## 📌 Notes for College Submission

- Framework used: **CrewAI** ✅
- Number of agents: **4** ✅
- Sequential collaboration: **Yes** ✅
- Structured output: **Yes** ✅
- Conversation memory: **Yes** ✅
- No Flask/Django: **Correct** ✅
- Python 3.10+ compatible: **Yes** ✅

---

## 👩‍💻 Author

Built as a college assignment demonstrating multi-agent AI systems using CrewAI.
