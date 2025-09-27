from crewai import Crew
from agents.research_agent import get_research_agent
from tasks.qa_task import get_qa_task
from llm.provider import get_llm


def run_qa(question: str):
    """Build and run a QA crew for the given question."""
    llm = get_llm()
    agent = get_research_agent(llm)
    task = get_qa_task(agent, question)

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=2,
    )
    return crew.kickoff()
