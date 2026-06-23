from pydantic import BaseModel

class ReportOutput(BaseModel):
    executive_summary: str
    competitor_section: str
    market_section: str
    swot_section: str
    strategy_section: str
    conclusion: str

from langchain_core.prompts import ChatPromptTemplate

class ReportAgent:

    def __init__(self, llm):
        self.llm = llm

    def run(
        self,
        business_idea,
        competitor_analysis,
        market_research,
        swot_analysis,
        strategy_analysis
    ):

        prompt = ChatPromptTemplate.from_template("""
        You are an expert business consultant.

        BUSINESS IDEA
        {idea}

        COMPETITOR ANALYSIS
        {competitors}

        MARKET RESEARCH
        {market}

        SWOT ANALYSIS
        {swot}

        STRATEGY ANALYSIS
        {strategy}

        Create a professional business report.

        Include:

        1. Executive Summary
        2. Competitor Analysis
        3. Market Research
        4. SWOT Analysis
        5. Strategic Recommendations
        6. Conclusion

        Return according to the schema.
        """)

        structured_llm = self.llm.with_structured_output(
            ReportOutput
        )

        chain = prompt | structured_llm

        return chain.invoke({
            "idea": business_idea,
            "competitors": competitor_analysis,
            "market": market_research,
            "swot": swot_analysis,
            "strategy": strategy_analysis
        })