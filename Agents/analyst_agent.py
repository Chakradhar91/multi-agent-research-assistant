from .base_agent import BaseAgent


class AnalystAgent(BaseAgent):
    """Agent that analyzes raw research data and extracts key insights."""

    def __init__(self, model: str = "llama-3.1-8b-instant"):
        super().__init__(
            name="Data Analyst",
            role="Expert Research Analyst",
            goal="Extract key insights, trends, and important information from raw research data",
            model=model,
        )

    def execute(self, topic: str, research_data: dict) -> str:
        # Build a structured text block from the scraped sources
        sources_text = ""
        for i, source in enumerate(research_data["sources"], 1):
            sources_text += (
                f"\nSource {i}: {source['title']}\n"
                f"URL: {source['url']}\n"
                f"Content: {source['content']}\n"
                f"{'─' * 60}"
            )

        system_prompt = """You are an expert research analyst. Your job is to:
1. Extract the most important facts and insights from multiple sources
2. Identify key trends and patterns
3. Highlight critical statistics and data points
4. Organise information by relevance and importance
5. Flag any conflicting information across sources"""

        analysis_prompt = f"""Analyse this research data about: "{topic}"

RESEARCH SOURCES:
{sources_text}

Provide a structured analysis with these sections:

**KEY FINDINGS** – top 5-7 most important discoveries
**MAJOR TRENDS** – patterns you identified across sources
**IMPORTANT STATISTICS & DATA** – specific numbers, percentages, dates
**CONFLICTING INFORMATION** – where sources disagree (if any)
**KNOWLEDGE GAPS** – what's missing or unclear from the research

Be specific and evidence-based. Reference source titles where relevant."""

        return self.think(analysis_prompt, system_prompt=system_prompt, max_tokens=2500)