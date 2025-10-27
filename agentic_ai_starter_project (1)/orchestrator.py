from agents.researchagent import ResearchAgent
from agents.writeragent import WriterAgent
from agents.criticagent import CriticAgent
from utils.logger import Logger

def main():
    logger = Logger()
    topic = input("Enter topic: ")

    research_agent = ResearchAgent()
    writer_agent = WriterAgent()
    #critic_agent = CriticAgent()

    logger.log(f"Starting research on topic: {topic}")
    sources = research_agent.research(topic)
    #draft = writer_agent.act(sources)
    final = writer_agent.act(sources)
    #final = critic_agent.act(draft)

    with open("outputs/final_article.txt", "w", encoding="utf-8") as f:
        f.write(final["improved_draft"])

    logger.log("Pipeline complete. Final article saved to outputs/final_article.txt")

if __name__ == "__main__":
    main()
