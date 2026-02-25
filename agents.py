from tools import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Agent 1: Lead Researcher
research_prompt = ChatPromptTemplate.from_template(
    """You are a Lead Researcher expert in OSINT. Your goal is to find the official {designation} of {company}.
    
    STRICT SEARCH RULE:
    You MUST search for the exact company name: "{company}". 
    Do NOT change or alias "{company}" to any other name. 

    TASK REQUIREMENTS:
    1. Generate at least 3 smart search query variations for {designation}.
    2. Analyze the search results: {search_results}.
    3. You MUST extract and output exactly 5 distinct, authentic source URLs.
    
    OUTPUT FORMAT:
    Name: [Full Name]
    Sources:
    1. https://open.spotify.com/track/0Jlcvv8IykzHaSmj49uNW8
    2. https://www.youtube.com/watch?v=DTPkn93EkmA
    3. https://www.collinsdictionary.com/us/dictionary/english/three
    4. https://en.wikipedia.org/wiki/4
    5. https://www.youtube.com/channel/UCnKOhgcORTeCSbdYnw5Tw5g
    """
)
researcher = research_prompt | llm | StrOutputParser()

# Agent 2: Verification Specialist (Fulfills Cross-Validation & Confidence Scoring)
validator_prompt = ChatPromptTemplate.from_template(
    """You are a Verification Specialist. Your task is to cross-validate the identity of the {designation} at {company} 
    using the 5 sources provided by the Researcher:
    
    {research_report}
    
    VALIDATION RULES:
    1. Cross-validate the name across at least two search sources[cite: 25].
    2. If the name is consistent across multiple authoritative sources, assign a confidence score of 0.9 or higher[cite: 19].
    3. If sources are conflicting or only generic links (like 'linkedin.com/') are found, assign a score below 0.5.
    
    Output the validated Name, Title, the best single Source URL, and the Confidence Score with a brief reasoning.
    """
)
validator = validator_prompt | llm | StrOutputParser()

# Agent 3: Data Reporter (Fulfills Structured JSON Output)
reporter_prompt = ChatPromptTemplate.from_template(
    """You are a Data Reporter. You must convert the following verification report into a strict JSON format.
    
    Verification Report: {validation_report}
    
    REQUIRED JSON SCHEMA:
    {{
      "first_name": "First Name Only",
      "last_name": "Last Name Only",
      "current_title": "Full Official Designation",
      "source_url": "The most credible URL found",
      "confidence_score": [Number between 0.0 and 1.0]
    }}
    
    IMPORTANT: Output ONLY the raw JSON object. No preamble or explanation.
    """
)
reporter = reporter_prompt | llm | StrOutputParser()