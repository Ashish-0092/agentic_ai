import os
os.environ["OPENAI_API_KEY"] = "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"
# multi_agent_pipeline.py


from langchain_openai import OpenAI
#from langchain.agents import tool
from langchain_community.tools import DuckDuckGoSearchRun

# -------------------------------
# 🧩 ResearchAgent
# -------------------------------
class ResearchAgent:
    def __init__(self):
        """Initializes search tool and LLM."""
        self.search_tool = DuckDuckGoSearchRun()
        self.llm = OpenAI(temperature=0.3)

    def act(self, topic):
        """Performs research and summarizes findings."""
        print("\n🔎 [ResearchAgent] Researching topic...")
        search_results = self.search_tool.run(topic)

        prompt = f"""
        You are a research analyst. Summarize the following search results
        into a clear and informative research brief:

        Topic: {topic}
        Results: {search_results}
        """
        summary = self.llm.invoke(prompt)
        return summary
