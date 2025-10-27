import os
os.environ["OPENAI_API_KEY"] = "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"
# multi_agent_pipeline.py

from langchain_openai import OpenAI
#from langchain.agents import tool
from langchain_community.tools import DuckDuckGoSearchRun

# -------------------------------
# ✍️ WriterAgent
# -------------------------------
class WriterAgent:
    def __init__(self):
        """Initializes writer LLM."""
        self.llm = OpenAI(temperature=0.7)

    def act(self, research_data):
        """Creates a detailed article draft from research data."""
        print("\n📝 [WriterAgent] Writing article draft...")
        prompt = f"""
        You are a professional content writer.
        Based on the research below, write a detailed, engaging, and well-structured article.

        Research:
        {research_data}

        Article:
        """
        article = self.llm.invoke(prompt)
        return article