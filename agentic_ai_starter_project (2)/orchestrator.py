from agents.researchagent import ResearchAgent
from agents.writeragent import WriterAgent


# -------------------------------
# 🔗 Multi-Agent Orchestration
# -------------------------------
class MultiAgentPipeline:
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.writer_agent = WriterAgent()
        #self.critic_agent = CriticAgent()
        #self.editor_agent = EditorAgent()

    def run(self, topic):
        """Runs the entire research-to-article pipeline automatically."""
        print(f"\n🚀 Starting pipeline for topic: {topic}")

        research_data = self.research_agent.act(topic)
        draft = self.writer_agent.act(research_data)
        #feedback = self.critic_agent.act(draft)
        #final_article = self.editor_agent.act(draft, feedback)

        print("\n✅ [Pipeline Complete] Final Article Generated!")
        #return final_article
        return draft


# -------------------------------
# 🧪 Example Usage
# -------------------------------
if __name__ == "__main__":
    pipeline = MultiAgentPipeline()
    topic = "Impact of AI agents on content creation"
    final_output = pipeline.run(topic)
    print("\n\n📰 Final Article:\n")
    print(final_output)