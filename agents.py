from crewai import Agent, LLM
from crewai.tools import BaseTool
from tavily import TavilyClient
from dotenv import load_dotenv
from pydantic import Field
import os
import time

load_dotenv()

# LLM setup with lower max_tokens to stay under rate limits
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,
    max_tokens=500
)

# Custom Tavily search tool
class TavilySearchTool(BaseTool):
    name: str = "Web Search"
    description: str = "Search the web for current information on any topic"
    client: TavilyClient = Field(default=None)

    def __init__(self):
        super().__init__()
        self.client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    def _run(self, query: str) -> str:
        time.sleep(5)  # pause before each search
        results = self.client.search(query, max_results=3)
        output = ""
        for r in results["results"]:
            output += f"Title: {r['title']}\nContent: {r['content'][:300]}\n\n"
        return output

search_tool = TavilySearchTool()

# Researcher Agent
researcher = Agent(
    role="Research Specialist",
    goal="Find accurate information on the given topic using web search",
    backstory="""You are a concise researcher. You search the web and summarize 
    key findings clearly and briefly.""",
    tools=[search_tool],
    llm=llm,
    verbose=True,
    max_iter=3
)

# Writer Agent
writer = Agent(
    role="Report Writer",
    goal="Write a clear structured report based on research findings",
    backstory="""You write concise, well-structured reports with clear headings 
    and key insights.""",
    llm=llm,
    verbose=True,
    max_iter=2
)

# Critic Agent
critic = Agent(
    role="Editorial Critic",
    goal="Review the report and provide specific actionable feedback",
    backstory="""You are a sharp critic who gives specific, concise feedback 
    on reports covering accuracy, clarity, and structure.""",
    llm=llm,
    verbose=True,
    max_iter=2
)