from pydantic import BaseModel, Field


class OperationRequest(BaseModel):
    marketplace: str = Field(default="Amazon US", examples=["Amazon US", "TikTok Shop US"])
    category: str = Field(default="Home & Kitchen", examples=["Beauty", "Electronics"])
    objective: str = Field(default="提升新品 30 天转化率", examples=["降低广告 ACOS", "优化 Listing"])
    budget_usd: float = Field(default=8000, ge=0)
    risk_level: str = Field(default="balanced", examples=["conservative", "balanced", "aggressive"])


class AgentSignal(BaseModel):
    agent: str
    role: str
    confidence: float
    insight: str
    action: str


class OperationResponse(BaseModel):
    mission_id: str
    executive_summary: str
    strategy: list[str]
    signals: list[AgentSignal]
    kpis: dict[str, str]
    next_actions: list[str]
