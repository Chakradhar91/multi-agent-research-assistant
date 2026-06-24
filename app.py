import sys, os, requests
import streamlit as st
from groq import Groq
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from dotenv import load_dotenv
load_dotenv()

def search_web(query, max_results=5):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return [{"title": r.get("title",""), "url": r.get("href",""), "snippet": r.get("body","")} for r in results]
    except: return []

def scrape_url(url, max_chars=2000):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.content, "html.parser")
        for tag in soup(["script","style","nav","footer"]): tag.decompose()
        lines = [l.strip() for l in soup.get_text(separator="\n").splitlines() if l.strip()]
        return " ".join(lines)[:max_chars]
    except: return ""

class BaseAgent:
    def __init__(self, name, role, goal, model="llama-3.1-8b-instant"):
        self.name = name; self.role = role; self.goal = goal; self.model = model
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    def think(self, user_prompt, system_prompt=None, max_tokens=2000):
        if not system_prompt:
            system_prompt = f"You are {self.name}, a {self.role}. Goal: {self.goal}"
        r = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}],
            temperature=0.7, max_tokens=max_tokens)
        return r.choices[0].message.content

class ResearchAgent(BaseAgent):
    def __init__(self, model="llama-3.1-8b-instant"):
        super().__init__("Research Specialist","Web Research Expert","Find accurate information from web",model)
    def execute(self, topic, max_sources=5):
        q = self.think(f'Generate 3 search queries for: "{topic}". One per line, no numbering.', max_tokens=150)
        queries = [x.strip() for x in q.strip().splitlines() if x.strip()][:3]
        results, seen = [], set()
        for query in queries:
            for r in search_web(query, max_results=3):
                if r["url"] not in seen and len(results) < max_sources:
                    seen.add(r["url"])
                    content = scrape_url(r["url"])
                    results.append({"title":r["title"],"url":r["url"],"snippet":r["snippet"],"content":content[:1500] or r["snippet"]})
        return {"topic":topic,"queries":queries,"sources":results,"total_sources":len(results)}

class AnalystAgent(BaseAgent):
    def __init__(self, model="llama-3.1-8b-instant"):
        super().__init__("Data Analyst","Research Analyst","Extract key insights from research data",model)
    def execute(self, topic, data):
        sources = "\n".join([f"Source {i}: {s['title']}\n{s['content']}\n---" for i,s in enumerate(data["sources"],1)])
        return self.think(f'Analyse research about "{topic}":\n{sources}\n\nProvide: KEY FINDINGS, MAJOR TRENDS, STATISTICS, CONFLICTS, GAPS',
            system_prompt="You are an expert analyst. Extract insights from research data.", max_tokens=2500)

class WriterAgent(BaseAgent):
    def __init__(self, model="llama-3.1-8b-instant"):
        super().__init__("Technical Writer","Report Writer","Create professional research reports",model)
    def execute(self, topic, data, analysis):
        sources = "\n".join([f"- [{s['title']}]({s['url']})" for s in data["sources"]])
        return self.think(
            f'Write a professional research report on: "{topic}"\n\nANALYSIS:\n{analysis}\n\nSOURCES:\n{sources}\n\nInclude: Executive Summary, Key Findings, Detailed Analysis, Current Trends, Future Outlook, Conclusion, Sources',
            system_prompt="You are an expert technical writer. Write clear professional markdown reports.", max_tokens=3000)

class MultiAgentOrchestrator:
    def __init__(self, model="llama-3.1-8b-instant", max_sources=5):
        self.research_agent = ResearchAgent(model=model)
        self.analyst_agent = AnalystAgent(model=model)
        self.writer_agent = WriterAgent(model=model)
        self.max_sources = max_sources
    def research(self, topic): return self.research_agent.execute(topic, self.max_sources)
    def analyze(self, topic, data): return self.analyst_agent.execute(topic, data)
    def write_report(self, topic, data, analysis): return self.writer_agent.execute(topic, data, analysis)

st.set_page_config(page_title="Multi-Agent AI Research Assistant", page_icon="🤖", layout="wide")
st.title("🤖 Multi-Agent AI Research Assistant")
st.markdown("*3 AI agents collaborating to research any topic in real-time*")
st.divider()

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("🔑 Groq API Key", type="password", value=os.getenv("GROQ_API_KEY",""))
    model = st.selectbox("🧠 Model", ["llama-3.1-8b-instant","llama-3.1-70b-versatile"])
    max_sources = st.slider("📚 Max Sources", 3, 10, 5)
    st.divider()
    st.info("🔍 Research Agent\nSearches the web")
    st.info("📊 Analyst Agent\nExtracts insights")
    st.info("✍️ Writer Agent\nBuilds report")

col1, col2 = st.columns([4,1])
with col1: topic = st.text_input("🔎 Research Topic", placeholder="e.g., Future of Quantum Computing")
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    run_btn = st.button("🚀 Start Research", type="primary", use_container_width=True)

examples = ["AI in Healthcare 2026","Electric Vehicles","Quantum Computing","Climate Tech"]
cols = st.columns(4)
for i,ex in enumerate(examples):
    with cols[i]:
        if st.button(ex, key=f"ex_{i}", use_container_width=True): topic=ex; run_btn=True

if run_btn and topic:
    if not api_key: st.error("⚠️ Enter your Groq API Key!"); st.stop()
    os.environ["GROQ_API_KEY"] = api_key
    st.divider()
    st.markdown(f"### 🔬 Researching: *{topic}*")
    c1,c2,c3 = st.columns(3)
    with c1: r_box = st.empty()
    with c2: a_box = st.empty()
    with c3: w_box = st.empty()
    r_box.info("🔍 **Research Agent**\n\nWaiting..."); a_box.info("📊 **Analyst Agent**\n\nWaiting..."); w_box.info("✍️ **Writer Agent**\n\nWaiting...")
    progress = st.progress(0, text="Starting...")
    try:
        orch = MultiAgentOrchestrator(model=model, max_sources=max_sources)
        r_box.warning("🔍 **Research Agent**\n\n⚡ Searching...")
        progress.progress(10, text="Searching web...")
        data = orch.research(topic)
        r_box.success(f"🔍 **Research Agent**\n\n✅ {data['total_sources']} sources found")
        progress.progress(40)
        a_box.warning("📊 **Analyst Agent**\n\n⚡ Analyzing...")
        progress.progress(50, text="Analyzing...")
        analysis = orch.analyze(topic, data)
        a_box.success("📊 **Analyst Agent**\n\n✅ Done!")
        progress.progress(75)
        w_box.warning("✍️ **Writer Agent**\n\n⚡ Writing...")
        progress.progress(85, text="Writing report...")
        report = orch.write_report(topic, data, analysis)
        w_box.success("✍️ **Writer Agent**\n\n✅ Done!")
        progress.progress(100, text="✅ Complete!")
        st.divider()
        st.markdown("## 📋 Research Report")
        st.markdown(report)
        d1,d2,_ = st.columns([1,1,2])
        with d1: st.download_button("📥 Markdown", data=report, file_name=f"research_{topic.replace(' ','_')}.md", mime="text/markdown", use_container_width=True)
        with d2: st.download_button("📄 Text", data=report, file_name=f"research_{topic.replace(' ','_')}.txt", mime="text/plain", use_container_width=True)
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        st.info("💡 Check your API key and internet connection.")
