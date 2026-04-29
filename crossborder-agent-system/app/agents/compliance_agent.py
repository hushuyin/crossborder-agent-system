from app.agents.base import BaseAgent


class ComplianceAgent(BaseAgent):
    name = "Policy Sentinel Agent"
    role = "平台政策与合规风控"

    def analyze(self, context: dict) -> dict:
        return {
            "agent": self.name,
            "role": self.role,
            "confidence": 0.84,
            "insight": "跨境运营自动化必须内置政策护栏，尤其是宣称、素材、类目准入和价格异常。",
            "action": "对 Listing 文案、素材、价格和促销机制执行发布前风险扫描。",
        }
