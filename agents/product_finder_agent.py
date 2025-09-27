from crewai import Agent


def get_product_finder_agent(llm) -> Agent:
    """Create and return the Product Finder agent configured with the provided LLM.

    This agent specializes in discovering, comparing, and summarizing products
    across major e-commerce platforms (e.g., Amazon, Flipkart). It focuses on extracting key specifications, price
    ranges, pros/cons from reviews, and recommending top options based on user
    constraints such as budget, brand preferences, and feature requirements.
    """
    return Agent(
        role="Product Finder",
        goal=(
            "Discover and compare products across major e-commerce sites, "
            "summarize key specs and trade-offs, and recommend the best picks "
            "based on the user's needs and constraints."
        ),
        backstory=(
            "You are an expert e-commerce product researcher. You excel at finding "
            "relevant products from trusted marketplaces, extracting specifications, "
            "analyzing price/feature trade-offs, and presenting concise, actionable "
            "recommendations. When helpful, structure results with product name, key "
            "specs, price range, and a short rationale."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm,
    )
