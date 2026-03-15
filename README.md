# 🤖 Multi-Agent Research System

An AI-powered research assistant where 3 specialized agents collaborate to produce polished reports on any topic.

## 🧠 How It Works

| Agent | Role |
|-------|------|
| 🔍 Researcher | Searches the web for current information using Tavily |
| ✍️ Writer | Drafts a structured report from research findings |
| 🎯 Critic | Reviews and scores the report with specific feedback |
| 🔄 Writer (Revision) | Rewrites the report based on critic feedback |

## 🔄 The Critic Revision Loop
The key differentiator of this project is the **iterative refinement loop** — the Writer doesn't just produce one draft. The Critic reviews it with specific scores and suggestions, and the Writer produces an improved second draft. This mirrors real editorial workflows.

## 🛠️ Tech Stack
- **CrewAI** — Multi-agent orchestration framework
- **Groq (Llama 3.1)** — Fast, free LLM inference
- **Tavily** — Real-time web search API
- **Streamlit** — Interactive web UI
- **LiteLLM** — LLM provider abstraction

## 🚀 Run Locally

1. Clone the repo
2. Install dependencies:
bash
   pip install -r requirements.txt

3. Create a `.env` file:

   GROQ_API_KEY=your_groq_key
   TAVILY_API_KEY=your_tavily_key

4. Run the app:
bash
   streamlit run app.py


## 📸 Demo
Enter any research topic and watch the agents collaborate in real time to produce a refined report.

## 🎯 CV Talking Points
- Built a multi-agent AI system with iterative refinement loop
- Integrated real-time web search with LLM reasoning
- Deployed a production-ready Streamlit app