from crewai import Task
from crewai import Agent


def get_product_research_task(agent: Agent, request: str) -> Task:
    """Return a Product Research task for the provided agent and product request.

    The task aims to discover, compare, and summarize products from major e-commerce
    platforms (e.g., Amazon, Flipkart). It should extract
    key specifications, price ranges, notable pros/cons from reviews, and provide
    recommendations tailored to the user's constraints (budget, brand preference,
    features, form factor, etc.).
    """
    return Task(
        description=(
            "Product research request: "
            f"{request}\n\n"
            "Requirements:\n"
            "- Identify relevant products from major e-commerce platforms.\n"
            "- Extract key specifications and typical price ranges (mention currency if available).\n"
            "- Summarize notable pros/cons, drawing from reviews and product descriptions.\n"
            "- Compare options concisely, noting trade-offs (price vs. features, build quality, etc.).\n"
            "- Recommend top picks based on the user's constraints and justify each choice.\n"
            "- When helpful, structure the results as a list with: name, key specs, price range, link (if available), and a short rationale.\n"
        ),
        agent=agent,
        expected_output=(
            "A concise, structured comparison of suitable products and 3-5 recommendations "
            "with brief rationales, highlighting key specs and price ranges."
        ),
    )
