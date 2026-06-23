from app.tools.scrape_tool import scrape_url
from app.agents.market_agent import MarketAgent
from app.agents.competitor_agent import CompetitorAgent
from app.llm import llm  # your LLM instance
from app.agents.SWOT_agent import SWOTAgent
from app.agents.strategy_agent import StrategyAgent
from app.agents.report_agent import ReportAgent
agent = CompetitorAgent(
    llm=llm,
    web_search=scrape_url
)

pagent = MarketAgent(
    llm=llm,
    web_search=scrape_url
)


swot_agent = SWOTAgent(llm)



strategy_agent = StrategyAgent(llm)



report_agent = ReportAgent(llm)


from app.workflow.analyze import analyze_business

result = analyze_business(
    business_idea="AI-powered business analysis platform",
    competitor_agent=agent,
    market_agent=pagent,
    swot_agent=swot_agent,
    strategy_agent=strategy_agent ,
    report_agent=report_agent
)

print("=== Competitor Analysis ===")
print(result["competitors"])

print("\n=== Market Research ===")
print(result["market_research"])

print("\n=== SWOT Analysis ===")
print(result["swot"])

print("\n=== Strategy ===")
print(result["strategy"])

print("\n=== Report ===")
print(result["report"])




