from pydantic import BaseModel
from typing import List

class StrategyOutput(BaseModel):
    strategic_recommendations: List[str]
    go_to_market_strategy: List[str]
    revenue_model: List[str]
    growth_opportunities: List[str]
    risk_mitigation: List[str]

from langchain_core.prompts import ChatPromptTemplate

class StrategyAgent:

    def __init__(self, llm):
        self.llm = llm

    def run(
        self,
        business_idea: str,
        competitor_analysis,
        market_research,
        swot_analysis
    ):

        prompt = ChatPromptTemplate.from_template("""
        You are a senior business strategist.

        Business Idea:
        {idea}

        Competitor Analysis:
        {competitors}

        Market Research:
        {market}

        SWOT Analysis:
        {swot}

        Based on the information above provide:

        1. Strategic Recommendations
        2. Go-To-Market Strategy
        3. Revenue Model Suggestions
        4. Growth Opportunities
        5. Risk Mitigation Plan

        Return information according to the schema.
        """)

        structured_llm = self.llm.with_structured_output(
            StrategyOutput
        )

        chain = prompt | structured_llm

        return chain.invoke({
            "idea": business_idea,
            "competitors": competitor_analysis,
            "market": market_research,
            "swot": swot_analysis
        })
    




     