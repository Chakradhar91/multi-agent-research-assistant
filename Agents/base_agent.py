import os
from groq import Groq


class BaseAgent:
    """Base class for all research agents."""

    def __init__(self, name: str, role: str, goal: str, model: str = "llama-3.1-8b-instant"):
        self.name = name
        self.role = role
        self.goal = goal
        self.model = model
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def think(self, user_prompt: str, system_prompt: str = None, max_tokens: int = 2000) -> str:
        """Send a prompt to the LLM and return the response."""
        if system_prompt is None:
            system_prompt = (
                f"You are {self.name}, a {self.role}. "
                f"Your goal: {self.goal}"
            )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content