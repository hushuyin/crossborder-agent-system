from datetime import datetime, timezone
from uuid import uuid4

from app.agents.ad_agent import AdvertisingAgent
from app.agents.compliance_agent import ComplianceAgent
from app.agents.inventory_agent import InventoryAgent
from app.agents.listing_agent import ListingAgent
from app.agents.market_agent import MarketIntelligenceAgent
from app.core.schemas import AgentSignal, OperationRequest, OperationResponse


class CommerceAgentOrchestrator:
    def __init__(self) -> None:
        self.agents = [
            MarketIntelligenceAgent(),
            ListingAgent(),
            AdvertisingAgent(),
            InventoryAgent(),
            ComplianceAgent(),
        ]

    def agent_catalog(self) -> list[dict[str, str]]:
        return [{"name": agent.name, "role": agent.role} for agent in self.agents]

    def run(self, request: OperationRequest) -> OperationResponse:
        context = {
            "marketplace": request.marketplace,
            "category": request.category,
            "objective": request.objective,
            "budget_usd": request.budget_usd,
            "risk_level": request.risk_level,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        signals = [AgentSignal(**agent.analyze(context)) for agent in self.agents]
        strategy = self._build_strategy(request, signals)
        return OperationResponse(
            mission_id=f"XCOM-{uuid4().hex[:8].upper()}",
            executive_summary=(
                f"系统已为 {request.marketplace} / {request.category} 生成一套以“{request.objective}”为核心的"
                "跨境运营作战方案，覆盖机会识别、内容转化、广告投放、库存节奏与合规风控。"
            ),
            strategy=strategy,
            signals=signals,
            kpis={
                "GMV uplift": "预计 12%-28%",
                "Listing CVR": "目标提升 8%-15%",
                "ACOS guardrail": "控制在 18%-26%",
                "Stockout risk": "低于 5%",
                "Compliance SLA": "24 小时内完成高风险项复核",
            },
            next_actions=[
                "同步近 30 天订单、广告、库存与评价数据，替换当前演示数据源。",
                "为核心 SKU 建立“关键词-卖点-素材-投放”四层映射。",
                "开启每日自动巡检：价格、Buy Box、差评、库存、政策风险。",
                "将 Agent 建议接入飞书/Slack/企业微信形成闭环审批。",
            ],
        )

    def _build_strategy(self, request: OperationRequest, signals: list[AgentSignal]) -> list[str]:
        budget = request.budget_usd
        launch_budget = max(budget * 0.35, 500)
        scale_budget = max(budget * 0.45, 500)
        test_budget = max(budget * 0.2, 300)
        return [
            f"机会层：优先切入 {request.category} 中搜索热度上升但头部垄断较弱的长尾需求。",
            f"内容层：用“场景痛点 + 可信参数 + 本地化表达”重构标题、五点、A+ 与短视频脚本。",
            f"增长层：首轮冷启动预算约 ${launch_budget:,.0f}，放大预算约 ${scale_budget:,.0f}，实验预算约 ${test_budget:,.0f}。",
            "供应层：按广告放量节奏建立 14/30/60 天库存水位，避免爆单断货与滞销并存。",
            "治理层：所有自动化动作先进入策略队列，命中高风险规则时转人工确认。",
            f"智能体共识：{len(signals)} 个 Agent 已完成协同评估，建议以小步实验方式进入执行。",
        ]
