from crewai import Task
from crewai import Agent


def get_product_recommendation_task(agent: Agent, preferences: str | None = None) -> Task:
    """Return a Product Recommendation task to rank and personalize results.

    This task assumes upstream analysis produced a shortlist with product names,
    key specs, price ranges, links, and brief rationales. It will generate a
    personalized, ranked list tailored to the user's preferences.

    If ``preferences`` is provided, it will guide ranking (e.g.,
    "under ₹2000, prefers Philips, long battery life, waterproof").
    """
    prefs_text = f"User preferences to prioritize: {preferences}\n" if preferences else ""
    return Task(
        description=(
            "Using the analyzed shortlist, produce personalized recommendations.\n"
            "- Rank products according to the user's stated or implied preferences.\n"
            "- Clearly explain the rationale for each ranking and trade-offs.\n"
            "- Keep the final list concise and actionable.\n"
            f"{prefs_text}"
            "Return 3–5 recommendations with: rank, product name, key specs, price range, link, and a brief personalized rationale.\n"
        ),
        agent=agent,
        expected_output=(
            "A personalized, ranked list (3–5 items) with clear rationales tailored to the user's preferences."
        ),
    )
