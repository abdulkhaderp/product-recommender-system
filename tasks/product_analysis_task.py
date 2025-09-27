from crewai import Task
from crewai import Agent


def get_product_analysis_task(agent: Agent, criteria: str | None = None) -> Task:
    """Return a Product Analysis task to compare and filter products.

    This task assumes that an upstream task has collected initial product candidates
    (names, key specs, price ranges, links, and notable pros/cons). The analysis
    should compare products across platforms, evaluate pricing, reviews/ratings,
    specifications, and identify best value propositions. It should also filter
    products based on explicit user criteria.

    If ``criteria`` is provided, it will be included to guide filtering (e.g.,
    "under ₹2000, waterproof, long battery life").
    """
    criteria_text = f"User criteria to prioritize: {criteria}\n" if criteria else ""
    return Task(
        description=(
            "Analyze the previously gathered product candidates.\n"
            "- Compare across platforms (Amazon, Flipkart).\n"
            "- Analyze pricing, reviews, ratings, and key specifications.\n"
            "- Identify best value propositions with clear trade-offs.\n"
            "- Filter products based on the user's criteria.\n"
            f"{criteria_text}"
            "Return a short list of top picks with: name, key specs, price range, link, and rationale.\n"
        ),
        agent=agent,
        expected_output=(
            "A concise comparison and a ranked shortlist (3–5 items) with rationale, including links and price ranges."
        ),
    )
