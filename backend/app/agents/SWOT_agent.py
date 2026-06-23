from pydantic import BaseModel
from typing import List
from langchain_core.prompts import ChatPromptTemplate


class SWOTOutput(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    opportunities: List[str]
    threats: List[str]


class SWOTAgent:

    def __init__(self, llm):
        self.llm = llm

    def run(
        self,
        business_idea: str,
        competitor_analysis: str,
        market_research: str
    ):

        prompt = ChatPromptTemplate.from_template("""
        You are an expert business analyst.

        Business Idea:
        {idea}

        Competitor Analysis:
        {competitors}

        Market Research:
        {market}

        Create a SWOT analysis.

        Strengths:
        - Internal advantages

        Weaknesses:
        - Internal limitations

        Opportunities:
        - External opportunities

        Threats:
        - External risks and competition

        Return information according to the schema.
        """)

        structured_llm = self.llm.with_structured_output(
            SWOTOutput
        )

        chain = prompt | structured_llm

        return chain.invoke({
            "idea": business_idea,
            "competitors": competitor_analysis,
            "market": market_research
        })