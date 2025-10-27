
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate
#import openai 
from langchain_openai import OpenAI
from langchain_openai import ChatOpenAI

import os
os.environ["OPENAI_API_KEY"] = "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"

class WriterAgent:
    def __init__(self,temperature=0.7):
        # Initialize an LLM for content generation
        self.llm = OpenAI(temperature=temperature)
        pass

    def act(self, input_data):  
        # Implement writing logic using LLM and research_data
        #       
        prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="You are a professional writer. Write engaging, clear, and well-structured content."),
        HumanMessage(content=f"Write a detailed article draft based on this research:\n\n{research_data}")
        ])
        
        tools = []  # No external tools needed
        agent = create_agent(
            tools=tools,
            #agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            llm=OpenAI(temperature=0.7),
            verbose=True)
        return agent
