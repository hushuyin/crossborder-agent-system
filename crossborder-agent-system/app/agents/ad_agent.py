from app.agents.base import BaseAgent


class AdvertisingAgent(BaseAgent):
    name = "Growth Bidding Agent"
    role = "广告投放与预算编排"

    def analyze(self, context: dict) -> dict:
        daily_budget = context["budget_usd"] / 30 if context["budget_usd"] else 0
        return {
            "agent": self.name,
            "role": self.role,
            "confidence": 0.8,
            "insight": f"建议日预算基线约 ${daily_budget:,.0f}，按关键词意图分层测试。",
            "action": "拆分品牌防守、类目拓词、ASIN 定向与再营销四组 campaign。",
        }
