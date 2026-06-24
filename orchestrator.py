from agents.research_agent import ResearchAgent
from agents.analyst_agent import AnalystAgent
from agents.writer_agent import WriterAgent

class MultiAgentOrchestrator:
    def __init__(self, model="llama-3.1-8b-instant", max_sources=5):
        self.model = model
        self.max_sources = max_sources
        self.research_agent = ResearchAgent(model=model)
        self.analyst_agent = AnalystAgent(model=model)
        self.writer_agent = WriterAgent(model=model)

    def research(self, topic):
        return self.research_agent.execute(topic, max_sources=self.max_sources)

    def analyze(self, topic, research_data):
        return self.analyst_agent.execute(topic, research_data)

    def write_report(self, topic, research_data, analysis):
        return self.writer_agent.execute(topic, research_data, analysis)
