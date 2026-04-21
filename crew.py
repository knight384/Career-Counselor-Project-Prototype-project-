"""
crew.py — Defines Agents, Tasks, and the Crew for AI Career Counselor.
Uses CrewAI with sequential process so each agent's output feeds the next.
"""

import yaml
import os
from crewai import Agent, Task, Crew, Process


def load_yaml(path: str) -> dict:
    """Load a YAML config file."""
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


class CareerCounselorCrew:
    """
    Orchestrates the 4-agent career counseling pipeline:
      1. Profile Analyzer
      2. Skill Gap Analyzer
      3. Course Recommender
      4. Career Advisor
    """

    def __init__(self, user_data: dict, past_context: str = ""):
        self.user_data = user_data
        self.past_context = past_context

        # Load YAML configs
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.agents_config = load_yaml(os.path.join(base_dir, "agents.yaml"))
        self.tasks_config = load_yaml(os.path.join(base_dir, "tasks.yaml"))

        # LLM model name — CrewAI uses LiteLLM under the hood, so a plain
        # model name string is all that's needed (e.g. "gpt-4o-mini").
        self.llm = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # ──────────────────────────────────────────────
    # AGENT DEFINITIONS
    # ──────────────────────────────────────────────

    def _profile_analyzer_agent(self) -> Agent:
        cfg = self.agents_config["profile_analyzer"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
        )

    def _skill_gap_agent(self) -> Agent:
        cfg = self.agents_config["skill_gap_analyzer"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
        )

    def _course_recommender_agent(self) -> Agent:
        cfg = self.agents_config["course_recommender"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
        )

    def _career_advisor_agent(self) -> Agent:
        cfg = self.agents_config["career_advisor"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
        )

    # ──────────────────────────────────────────────
    # TASK DEFINITIONS
    # ──────────────────────────────────────────────

    def _build_user_context(self) -> str:
        u = self.user_data
        ctx = (
            f"Name: {u['name']}\n"
            f"Current Skills: {u['current_skills']}\n"
            f"Interests: {u['interests']}\n"
            f"Education: {u['education']}\n"
            f"Experience: {u['experience']} year(s)\n"
            f"Target Role: {u['target_role']}\n"
        )
        if self.past_context:
            ctx += f"\nPrevious Session Summary:\n{self.past_context}\n"
        return ctx

    def _task_analyze_profile(self, agent: Agent) -> Task:
        cfg = self.tasks_config["analyze_profile"]
        description = cfg["description"].format(user_context=self._build_user_context())
        return Task(
            description=description,
            expected_output=cfg["expected_output"],
            agent=agent,
        )

    def _task_identify_skill_gaps(self, agent: Agent, context_tasks: list) -> Task:
        cfg = self.tasks_config["identify_skill_gaps"]
        description = cfg["description"].format(
            target_role=self.user_data["target_role"]
        )
        return Task(
            description=description,
            expected_output=cfg["expected_output"],
            agent=agent,
            context=context_tasks,
        )

    def _task_recommend_courses(self, agent: Agent, context_tasks: list) -> Task:
        cfg = self.tasks_config["recommend_courses"]
        return Task(
            description=cfg["description"],
            expected_output=cfg["expected_output"],
            agent=agent,
            context=context_tasks,
        )

    def _task_career_roadmap(self, agent: Agent, context_tasks: list) -> Task:
        cfg = self.tasks_config["career_roadmap"]
        description = cfg["description"].format(
            name=self.user_data["name"],
            target_role=self.user_data["target_role"],
        )
        return Task(
            description=description,
            expected_output=cfg["expected_output"],
            agent=agent,
            context=context_tasks,
        )

    # ──────────────────────────────────────────────
    # CREW ASSEMBLY & RUN
    # ──────────────────────────────────────────────

    def run(self) -> str:
        # Build agents
        profile_agent = self._profile_analyzer_agent()
        gap_agent = self._skill_gap_agent()
        course_agent = self._course_recommender_agent()
        advisor_agent = self._career_advisor_agent()

        # Build tasks (sequential — each has context from prior tasks)
        task1 = self._task_analyze_profile(profile_agent)
        task2 = self._task_identify_skill_gaps(gap_agent, [task1])
        task3 = self._task_recommend_courses(course_agent, [task1, task2])
        task4 = self._task_career_roadmap(advisor_agent, [task1, task2, task3])

        # Assemble crew with sequential process
        crew = Crew(
            agents=[profile_agent, gap_agent, course_agent, advisor_agent],
            tasks=[task1, task2, task3, task4],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff()
        return result
