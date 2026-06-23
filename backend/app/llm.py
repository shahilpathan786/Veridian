from groq import Groq
from dotenv import load_dotenv
import os
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_groq import ChatGroq


llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.3
        )