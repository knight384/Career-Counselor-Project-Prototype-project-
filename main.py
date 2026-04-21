"""
AI Career Counselor - Main Entry Point
Run: python main.py
"""

import os
import sys

# Force UTF-8 output so the terminal never throws UnicodeEncodeError
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from dotenv import load_dotenv
from crew import CareerCounselorCrew
from memory import ConversationMemory

load_dotenv()


def get_user_input() -> dict:
    """Collect user profile information interactively."""
    print("\n" + "=" * 60)
    print("       AI CAREER COUNSELOR - Powered by CrewAI")
    print("=" * 60)
    print("\nPlease provide your details to get a personalized career plan.\n")

    name = input("Your Name: ").strip() or "Student"
    current_skills = input("Your Current Skills (comma-separated, e.g. Python, Excel, HTML): ").strip()
    interests = input("Your Interests (e.g. data analysis, web development, AI): ").strip()
    education = input("Your Education / Background (e.g. B.Tech CSE, BCA, MBA): ").strip()
    experience = input("Years of Work Experience (e.g. 0, 1, 2): ").strip() or "0"
    target_role = input("Target Career Role (e.g. Data Scientist, Full Stack Developer): ").strip()

    return {
        "name": name,
        "current_skills": current_skills,
        "interests": interests,
        "education": education,
        "experience": experience,
        "target_role": target_role,
    }


def display_results(result: str):
    """Display the final career counseling report."""
    print("\n" + "=" * 60)
    print("           YOUR PERSONALIZED CAREER REPORT")
    print("=" * 60)
    print(result)
    print("\n" + "=" * 60)
    print("  [OK] Report generated successfully! Save this for your reference.")
    print("=" * 60 + "\n")


def main():
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\n[ERROR] OPENAI_API_KEY not found in environment.")
        print("   -> Copy .env.example to .env and add your API key.\n")
        return

    # Initialize memory
    memory = ConversationMemory()

    # Collect user input
    user_data = get_user_input()

    print("\n[...] Analyzing your profile... This may take 30-60 seconds.\n")

    # Check memory for returning user
    past_context = memory.get_context(user_data["name"])
    if past_context:
        print(f"[*] Welcome back, {user_data['name']}! Loading your previous session context...\n")

    # Run the crew
    crew = CareerCounselorCrew(user_data=user_data, past_context=past_context)
    result = crew.run()

    # Save to memory
    memory.save_session(user_data["name"], user_data, str(result))

    # Display results
    display_results(str(result))

    # Optionally save report to file
    save = input("[?] Save report to file? (y/n): ").strip().lower()
    if save == "y":
        filename = f"career_report_{user_data['name'].replace(' ', '_')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Career Report for: {user_data['name']}\n")
            f.write("=" * 60 + "\n")
            f.write(str(result))
        print(f"[+] Report saved to {filename}\n")


if __name__ == "__main__":
    main()
