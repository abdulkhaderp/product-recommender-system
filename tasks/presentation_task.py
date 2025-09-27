from crewai import Task
from crewai import Agent


def get_presentation_task(agent: Agent) -> Task:
    """Return a Presentation task to format final results.

    This task takes the final ranked recommendations and converts them into a
    user-friendly output with clear summaries and a comparison table (Markdown).
    """
    return Task(
        description=(
            "Format the final recommendations for the end user.\n"
            "- Create a concise summary of the chosen products and why they fit the user's needs.\n"
            "- Generate a comparison table (Markdown) including: Product, Key Specs, Price Range, Link.\n"
            "- Keep the output clean, scannable, and actionable.\n"
        ),
        agent=agent,
        expected_output=(
            "A well-structured response including a short narrative summary and a Markdown table "
            "comparing the recommended products."
        ),
    )
