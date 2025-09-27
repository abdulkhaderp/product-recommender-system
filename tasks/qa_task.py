from crewai import Task
from crewai import Agent


def get_qa_task(agent: Agent, question: str) -> Task:
    """Return a QA task for the provided agent and question."""
    return Task(
        description=f"Answer the following question: {question}",
        agent=agent,
        expected_output="A clear and concise answer to the question."
    )
