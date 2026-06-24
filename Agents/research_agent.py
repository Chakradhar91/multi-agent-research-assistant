from .base_agent import BaseAgent
from tools.search import search_web
from tools.scraper import scrape_url


class ResearchAgent(BaseAgent):
    """Agent that searches the web and collects raw research data."""

    def __init__(self, model: str = "llama-3.1-8b-instant"):
        super().__init__(
            name="Research Specialist",
            role="Senior Web Research Expert",
            goal="Find comprehensive, accurate, and up-to-date information from multiple web sources",
            model=model,
        )

    def execute(self, topic: str, max_sources: int = 5) -> dict:
        # Step 1 – Use LLM to generate smart, diverse search queries
        queries_prompt = f"""Generate 3 different search queries to research: "{topic}"

Make each query specific and varied so together they cover the topic broadly.
Return ONLY the 3 queries, one per line. No numbering, no extra text."""

        queries_text = self.think(queries_prompt, max_tokens=150)
        queries = [q.strip() for q in queries_text.strip().splitlines() if q.strip()][:3]

        # Step 2 – Search and scrape results
        all_results = []
        seen_urls: set = set()

        for query in queries:
            results = search_web(query, max_results=3)
            for result in results:
                if result["url"] not in seen_urls and len(all_results) < max_sources:
                    seen_urls.add(result["url"])
                    content = scrape_url(result["url"])
                    all_results.append(
                        {
                            "title": result["title"],
                            "url": result["url"],
                            "snippet": result["snippet"],
                            "content": content[:1500] if content else result["snippet"],
                        }
                    )

        return {
            "topic": topic,
            "queries": queries,
            "sources": all_results,
            "total_sources": len(all_results),
        }