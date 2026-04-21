"""
memory.py — Simple JSON-based conversation memory for the Career Counselor.

Stores past sessions per user so the Career Advisor can reference prior
analysis in future sessions (simulating multi-turn memory).
"""

import json
import os
from datetime import datetime


MEMORY_FILE = "career_memory.json"


class ConversationMemory:
    """
    Lightweight file-based memory that persists user sessions.

    Structure of memory.json:
    {
        "Alice": {
            "sessions": [
                {
                    "timestamp": "2024-01-15 10:30:00",
                    "user_data": { ... },
                    "summary": "Career report summary ..."
                }
            ]
        }
    }
    """

    def __init__(self, memory_file: str = MEMORY_FILE):
        self.memory_file = memory_file
        self._data = self._load()

    def _load(self) -> dict:
        """Load memory from disk."""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}

    def _save(self):
        """Persist memory to disk."""
        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def save_session(self, name: str, user_data: dict, result_summary: str):
        """Save a completed counseling session for a user."""
        if name not in self._data:
            self._data[name] = {"sessions": []}

        # Keep only last 3 sessions to manage file size
        sessions = self._data[name]["sessions"]
        if len(sessions) >= 3:
            sessions.pop(0)

        session = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_data": user_data,
            "summary": result_summary[:1500],  # Truncate to save space
        }
        sessions.append(session)
        self._save()
        print(f"[Saved] Session saved for {name}.")

    def get_context(self, name: str) -> str:
        """
        Retrieve a brief context string from the user's last session.
        Returns empty string if no prior sessions exist.
        """
        if name not in self._data:
            return ""

        sessions = self._data[name].get("sessions", [])
        if not sessions:
            return ""

        last = sessions[-1]
        context = (
            f"[Previous session on {last['timestamp']}]\n"
            f"Target Role then: {last['user_data'].get('target_role', 'N/A')}\n"
            f"Summary excerpt: {last['summary'][:400]}..."
        )
        return context

    def list_users(self) -> list:
        """Return list of users who have prior sessions."""
        return list(self._data.keys())

    def clear_user(self, name: str):
        """Delete all sessions for a given user."""
        if name in self._data:
            del self._data[name]
            self._save()
            print(f"[Cleared] Memory cleared for {name}.")

    def clear_all(self):
        """Wipe all memory."""
        self._data = {}
        self._save()
        print("[Cleared] All memory cleared.")
