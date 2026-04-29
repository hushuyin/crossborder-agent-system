from app.agents.base import BaseAgent


class MarketIntelligenceAgent(BaseAgent):
    name = "Market Radar Agent"
    role = "市场机会与竞品雷达"

    def analyze(self, context: dict) -> dict:
        return {
            "agent": self.name,
            "role": self.role,
            "confidence": 0.86,
            "insight": f"{context['marketplace']} 的 {context['category']} 类目适合用长尾场景词打开新增量。",
            "action": "建立竞品价格带、Review 情绪、关键词热度三维机会池。",
        }
