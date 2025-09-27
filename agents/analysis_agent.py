from crewai import Agent


def get_analysis_agent(llm, tools: list | None = None) -> Agent:
    """Create and return the Product Comparison Analyst agent.

    Responsibilities:
    - Compare products across platforms (Amazon, Flipkart, etc.).
    - Analyze pricing, reviews, ratings, and key specifications.
    - Identify best value propositions based on trade-offs.
    - Filter products based on explicit user criteria (budget, brand, features).

    The optional ``tools`` parameter can include data processing, scraping, or
    parsing utilities. You can also pass custom comparison/filtering tools.
    """
    return Agent(
        role="Product Comparison Analyst",
        goal=(
            "Analyze candidate products across platforms to compare pricing, reviews, ratings, "
            "and specifications; identify best-value picks and filter results based on user criteria."
        ),
        backstory=(
            "You are skilled at synthesizing product data from multiple sources. You quantify trade-offs, "
            "compare features and prices, and recommend the best value options that meet the user's needs."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm,
        tools=tools or [],
    )
