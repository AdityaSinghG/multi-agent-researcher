from crewai import Task
from agents import researcher, writer, critic

def create_tasks(topic: str):

    research_task = Task(
        description=f"Search the web and find 3 key facts, trends, and statistics about: {topic}. Be concise.",
        expected_output="A bullet point summary of 3-5 key findings with sources.",
        agent=researcher
    )

    write_task = Task(
        description=f"Write a short structured report on: {topic} using the research. Include: Summary, Key Findings, Conclusion. Max 300 words.",
        expected_output="A structured report with headings. Max 300 words.",
        agent=writer,
        context=[research_task]
    )

    critique_task = Task(
        description="Review the report. Rate clarity, accuracy, structure (1-10 each). List 2-3 specific improvements needed.",
        expected_output="Scores for each category and 2-3 concrete improvement suggestions.",
        agent=critic,
        context=[write_task]
    )

    revise_task = Task(
        description="Rewrite the report addressing all critic feedback. Max 350 words.",
        expected_output="A revised, improved report addressing all feedback. Max 350 words.",
        agent=writer,
        context=[write_task, critique_task]
    )

    return [research_task, write_task, critique_task, revise_task]