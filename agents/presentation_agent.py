from crewai import Agent


def get_presentation_agent(llm, tools: list | None = None) -> Agent:
    """Create and return the Response Formatter agent.

    Responsibilities:
    - Structure final recommendations into clear, user-friendly summaries.
    - Generate comparison tables (e.g., Markdown) with key specs and price ranges.
    - Ensure the final output is concise, scannable, and well-organized.
    """
    return Agent(
        role="Response Formatter",
        goal=(
            "Present the final recommendations in a clean, structured manner with summaries "
            "and comparison tables that are easy to read and act on."
        ),
        backstory=(
            "You specialize in information design. You take the raw and analyzed content and craft "
            "a clear narrative with compact summaries and helpful comparison tables."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm,
        tools=tools or [],
    )
