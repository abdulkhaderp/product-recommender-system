from crewai import Agent


def get_research_agent(llm, tools: list | None = None) -> Agent:
    """Create and return the Product Discovery Specialist agent.

    Responsibilities:
    - Parse and understand user queries (extract product type, budget, preferences).
    - Search Amazon and Flipkart using available APIs or scraping tools.
    - Gather initial product data (names, key specs, price ranges, links) for downstream analysis.

    The optional ``tools`` parameter can include web search and scraping tools, e.g.,
    Serper/Tavily search and a basic web scraper.
    """
    return Agent(
        role="Product Discovery Specialist",
        goal=(
            "Understand user product needs, search Amazon/Flipkart, and compile an initial set "
            "of candidate products with key specs, price ranges, and links."
        ),
        backstory=(
            "You specialize in e-commerce product discovery. You parse the user's request to extract "
            "product type, budget, brand/feature preferences, and constraints. You then search major "
            "marketplaces (Amazon and Flipkart) using your available tools, gather initial product data, "
            "and prepare a clean list of candidates for further comparison."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm,
        tools=tools or [],
    )
