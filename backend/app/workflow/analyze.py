from app.state import BusinessState

def analyze_business(
    business_idea: str,
    competitor_agent,
    market_agent,
    swot_agent,
    strategy_agent,
    report_agent
) -> BusinessState:

    state: BusinessState = {
        "idea": {"business_idea": business_idea},
        "competitors": {},
        "market_research": {},
        "swot": {},
        "strategy": {},
        "report": {}
    }

    competitor_result = competitor_agent.run(business_idea)
    state["competitors"] = competitor_result.model_dump()

    market_result = market_agent.run(business_idea)
    state["market_research"] = market_result.model_dump()

    swot_result = swot_agent.run(
        business_idea=business_idea,
        competitor_analysis=competitor_result,
        market_research=market_result
    )
    state["swot"] = swot_result.model_dump()

    strategy_result = strategy_agent.run(
        business_idea=business_idea,
        competitor_analysis=competitor_result,
        market_research=market_result,
        swot_analysis=swot_result
    )
    state["strategy"] = strategy_result.model_dump()

    report_result = report_agent.run(
        business_idea=business_idea,
        competitor_analysis=competitor_result,
        market_research=market_result,
        swot_analysis=swot_result,
        strategy_analysis=strategy_result
    )
    state["report"] = report_result.model_dump()

    return state