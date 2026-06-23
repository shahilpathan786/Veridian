from pydantic import BaseModel
from typing import List
from langchain_core.prompts import ChatPromptTemplate

class MarketResearchOutput(BaseModel):
    industry: str
    market_trends: List[str]
    opportunities: List[str]
    risks: List[str]
    target_audience: List[str]


class MarketAgent:

    def __init__(self, llm, web_search):
        self.llm = llm
        self.web_search = web_search

    def run(self, business_idea: str):

        search_results = self.web_search.invoke(
            f"market trends and opportunities for {business_idea}"
        )

        prompt = ChatPromptTemplate.from_template("""
        Business Idea:
        {idea}

        Market Research:
        {results}

        Analyze:

        1. Industry
        2. Market trends
        3. Opportunities
        4. Risks
        5. Target audience

        Return information according to the schema.
        """)

        structured_llm = self.llm.with_structured_output(
            MarketResearchOutput
        )

        chain = prompt | structured_llm

        return chain.invoke({
            "idea": business_idea,
            "results": search_results
        })