from app.agents.base import BaseAgent


class InventoryAgent(BaseAgent):
    name = "Supply Pulse Agent"
    role = "库存水位与补货节奏"

    def analyze(self, context: dict) -> dict:
        return {
            "agent": self.name,
            "role": self.role,
            "confidence": 0.78,
            "insight": "库存策略需要跟广告放量同步，否则转化提升会被断货风险吞噬。",
            "action": "建立 SKU 级安全库存、在途库存、促销峰值和补货提前期模型。",
        }
