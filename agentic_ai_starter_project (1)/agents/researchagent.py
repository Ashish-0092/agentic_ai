
from langchain.agents import create_agent
from langchain_community.tools import DuckDuckGoSearchRun




class ResearchAgent:
    def __init__(self):
        # Initialize tools like a web search API client 
        
        pass

    def research(self, topic):
        '''search = DuckDuckGoSearchRun()
        tools = [search]
        llm = ChatOpenAI(model="gpt-4o-mini", openai_api_key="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")
        agent = create_agent(
            tools=tools,
            #agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            #llm=OpenAI(temperature=0),
            llm = llm,
            verbose=True)'''
        search = DuckDuckGoSearchRun()
        result = search.invoke(topic)

        return result
