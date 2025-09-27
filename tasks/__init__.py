# Package initializer for tasks
from .qa_task import get_qa_task
from .product_research_task import get_product_research_task
from .product_analysis_task import get_product_analysis_task
from .product_recommendation_task import get_product_recommendation_task

__all__ = [
    "get_qa_task",
    "get_product_research_task",
    "get_product_analysis_task",
    "get_product_recommendation_task",
]
