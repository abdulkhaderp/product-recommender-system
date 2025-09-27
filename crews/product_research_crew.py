from crewai import Crew
# from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from agents.research_agent import get_research_agent
from agents.analysis_agent import get_analysis_agent
from agents.recommendation_agent import get_recommendation_agent
from agents.presentation_agent import get_presentation_agent
from tasks.product_research_task import get_product_research_task
from tasks.product_analysis_task import get_product_analysis_task
from tasks.product_recommendation_task import get_product_recommendation_task
from tasks.presentation_task import get_presentation_task
from llm.provider import get_llm
import os


def run_product_research(request: str):
    """Build and run a Product Research crew for the given request.

    Example request: "Find the best 14-inch ultrabook under $1200 for programming"
    """
    # Initialize tools (Serper search + basic web scraper). Requires SERPER_API_KEY in .env
    # serper = SerperDevTool()
    # scraper = ScrapeWebsiteTool()

    llm = get_llm()
    # 1) Discovery: parse the request and gather initial candidates from web
    #discovery_agent = get_research_agent(llm, tools=[serper, scraper])
    discovery_agent = get_research_agent(llm)
    discovery_task = get_product_research_task(discovery_agent, request)

    # 2) Analysis: compare/filter candidates and produce a ranked shortlist
    analysis_agent = get_analysis_agent(llm)
    analysis_task = get_product_analysis_task(analysis_agent, criteria=request)

    # 3) Recommendation: personalize and rank final recommendations
    recommendation_agent = get_recommendation_agent(llm)
    recommendation_task = get_product_recommendation_task(
        recommendation_agent,
        preferences=request,
    )

    # 4) Presentation: format final output with summaries and a comparison table
    presentation_agent = get_presentation_agent(llm)
    presentation_task = get_presentation_task(presentation_agent)

    crew = Crew(
        agents=[discovery_agent, analysis_agent, recommendation_agent, presentation_agent],
        tasks=[discovery_task, analysis_task, recommendation_task, presentation_task],
        verbose=2,
    )
    return crew.kickoff()
