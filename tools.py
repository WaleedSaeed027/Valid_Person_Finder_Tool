import os
from dotenv import load_dotenv
load_dotenv()
from langchain_community.tools import DuckDuckGoSearchResults
from langchain_groq import ChatGroq

# Reliable search tool
search_tool = DuckDuckGoSearchResults()

# Using ChatGroq directly for stability
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)