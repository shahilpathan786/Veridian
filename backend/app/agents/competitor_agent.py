from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List


class Competitor(BaseModel):
    name: str
    description: str
    strengths: List[str]
    weaknesses: List[str]
    pricing: str

class CompetitorOutput(BaseModel):
    business_idea: str
    competitors: List[Competitor]
    market_gaps: List[str]



class CompetitorAgent:

    def __init__(self, llm, web_search):
        self.llm = llm
        self.web_search = web_search

    def run(self, business_idea: str):

        search_results = self.web_search.invoke(
            f"top competitors for {business_idea}"
        )

        prompt = ChatPromptTemplate.from_template("""
        Business Idea:
        {idea}

        Search Results:
        {results}

        Identify:
        1. Top competitors
        2. Their strengths
        3. Their weaknesses
        4. Market gaps

        Return JSON.
        """)

        structured_llm = self.llm.with_structured_output(CompetitorOutput)

        chain = prompt | structured_llm

        return chain.invoke({
            "idea": business_idea,
            "results": search_results
        })