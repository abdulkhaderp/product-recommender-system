from crewai import Agent


def get_recommendation_agent(llm, tools: list | None = None) -> Agent:
    """Create and return the Personalization Specialist agent.

    Responsibilities:
    - Rank products based on explicit and implicit user preferences (budget, brand affinity,
      features, aesthetics, reviews sentiment).
    - Generate personalized recommendations with concise rationales.
    - Adapt ranking criteria using signals in the user's prompt (and any prior context provided
      by upstream agents/tasks).

    The optional ``tools`` parameter can include re-ranking, similarity scoring, or retrieval
    helpers if you integrate them later.
    """
    return Agent(
        role="Personalization Specialist",
        goal=(
            "Transform analyzed product candidates into a personalized ranked list that matches the "
            "user's preferences and constraints, with clear, concise rationales."
        ),
        backstory=(
            "You are focused on personalization. You infer what's most important to the user "
            "(value, durability, battery life, brand preference, aesthetics, etc.) and craft a ranked "
            "shortlist with compelling justifications for each recommendation."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm,
        tools=tools or [],
    )
