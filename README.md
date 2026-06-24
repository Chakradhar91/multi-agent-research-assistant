# 🤖 Multi-Agent AI Research Assistant

An advanced AI system where **3 specialized agents** collaborate to research any topic in real-time.

## 🤖 How It Works

| Agent | Role | What It Does |
|-------|------|-------------|
| 🔍 Research Agent | Web Searcher | Generates smart queries, searches DuckDuckGo, scrapes web pages |
| 📊 Analyst Agent | Data Analyst | Extracts insights, trends, key statistics from raw data |
| ✍️ Writer Agent | Report Writer | Produces a professional, structured Markdown report |

## 🏗️ Architecture

```
User Input (Topic)
       │
       ▼
MultiAgentOrchestrator
       │
       ├─▶ ResearchAgent ──▶ [DuckDuckGo + Scraper] ──▶ raw data dict
       │
       ├─▶ AnalystAgent  ──▶ [Groq LLM] ──▶ structured analysis
       │
       └─▶ WriterAgent   ──▶ [Groq LLM] ──▶ final Markdown report
                                                      │
                                                      ▼
                                              Streamlit UI display
```

## 🛠️ Tech Stack

- **Python 3.10+**
- **Groq API** (LLaMA 3.1) — Ultra-fast AI inference (free tier available)
- **Streamlit** — Web UI
- **DuckDuckGo Search** — Privacy-first web search (no API key needed)
- **BeautifulSoup4** — Web scraping

## 🚀 Setup & Run

### 1. Clone / download the project
```bash
git clone <your-repo-url>
cd multi_agent_research
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API key
```bash
cp .env.example .env
# Open .env and paste your Groq API key
# Get a FREE key at: https://console.groq.com
```

### 4. Run the app
```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 📂 Project Structure

```
multi_agent_research/
├── app.py                   # Streamlit UI + agent progress display
├── orchestrator.py          # Coordinates the 3 agents in sequence
├── agents/
│   ├── __init__.py
│   ├── base_agent.py        # Shared Groq LLM interface
│   ├── research_agent.py    # Web search + scraping logic
│   ├── analyst_agent.py     # Insight extraction
│   └── writer_agent.py      # Report generation
├── tools/
│   ├── __init__.py
│   ├── search.py            # DuckDuckGo wrapper
│   └── scraper.py           # BeautifulSoup web scraper
├── requirements.txt
├── .env.example
└── README.md
```

## 🌐 Deploy on Streamlit Cloud (Free)

1. Push to GitHub: `git push origin main`
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Go to **Settings → Secrets** and add:
   ```
   GROQ_API_KEY = "your_key_here"
   ```
5. Click **Deploy** — live in 2 minutes!

## ✨ Features

- ✅ Real-time multi-agent pipeline with live progress
- ✅ Smart query generation (LLM picks the best search terms)
- ✅ Multi-source web research (3–10 sources)
- ✅ Professional Markdown report with sections
- ✅ Download report as `.md` or `.txt`
- ✅ Supports multiple Groq models
- ✅ 100% free to run and deploy

## 💡 Resume Bullet Point

> Built a **Multi-Agent AI Research Assistant** using Python, Groq API (LLaMA 3.1), and Streamlit,
> where 3 specialized AI agents autonomously collaborate — searching the web, analysing findings,
> and generating structured reports; deployed on Streamlit Cloud.