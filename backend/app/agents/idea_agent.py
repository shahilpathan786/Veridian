from groq import Groq
from dotenv import load_dotenv
import os
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


class IdeaAnalysis(BaseModel):
    startup_name: str
    industry: str
    target_audience: str
    problem_statement: str
    proposed_solution: str
    business_model: str
    unique_value_proposition: str


class IdeaAgent:
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.3
        )

    def analyze_idea(self, idea: str):
        prompt = f"""
        You are a startup validation expert.

        Analyze the following startup idea and extract:

        1. Startup Name (if not provided, create one)
        2. Industry
        3. Target Audience
        4. Problem Statement
        5. Proposed Solution
        6. Business Model
        7. Unique Value Proposition

        Startup Idea:
        {idea}

        Return the response in structured JSON format.
        """

        structured_llm = self.llm.with_structured_output(IdeaAnalysis)

        result = structured_llm.invoke(prompt)

        return result