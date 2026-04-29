from app.agents.base import BaseAgent


class ListingAgent(BaseAgent):
    name = "Listing Alchemist Agent"
    role = "商品内容与转化优化"

    def analyze(self, context: dict) -> dict:
        tone = "稳健可信" if context["risk_level"] == "conservative" else "高转化"
        return {
            "agent": self.name,
            "role": self.role,
            "confidence": 0.82,
            "insight": f"Listing 应采用{tone}表达，把功能参数翻译成消费者场景收益。",
            "action": "输出标题、五点、A+、FAQ、短视频脚本与本地化关键词矩阵。",
        }
