from crewai import Crew, Process
from agents import researcher, writer, critic
from tasks import create_tasks
import time

def run_crew(topic: str):
    tasks = create_tasks(topic)

    crew = Crew(
        agents=[researcher, writer, critic],
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    max_retries = 5
    for attempt in range(max_retries):
        try:
            result = crew.kickoff()
            return result
        except Exception as e:
            if "rate_limit" in str(e).lower() or "429" in str(e):
                wait_time = 30 * (attempt + 1)
                print(f"\n⏳ Rate limit hit. Waiting {wait_time} seconds before retry {attempt + 1}/{max_retries}...\n")
                time.sleep(wait_time)
            else:
                raise e

    raise Exception("Max retries exceeded due to rate limits.")