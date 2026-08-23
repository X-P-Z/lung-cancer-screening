from datetime import datetime

from pydantic import BaseModel, Field


class AssessmentSubmit(BaseModel):
    age: int = Field(..., ge=1, le=120, description="年龄")
    smoking_status: str = Field(..., pattern="^(never|quit|current)$", description="吸烟状态")
    pack_years: float = Field(0, ge=0, le=100, description="吸烟包年数")
    secondhand_smoke: bool = Field(False, description="是否有二手烟暴露")
    family_history: bool = Field(False, description="是否有肺癌家族史")
    lung_disease: bool = Field(False, description="是否有慢性肺病史")
    occupational_exposure: bool = Field(False, description="是否有职业暴露")


class FactorScore(BaseModel):
    name: str
    label: str
    value: str
    score: int
    max_score: int


class AssessmentResult(BaseModel):
    id: int
    age: int
    smoking_status: str
    pack_years: float
    secondhand_smoke: bool
    family_history: bool
    lung_disease: bool
    occupational_exposure: bool
    total_score: int
    risk_level: str
    risk_label: str
    risk_color: str
    risk_advice: str
    factor_scores: list[FactorScore]
    created_at: datetime

    model_config = {"from_attributes": True}


class AssessmentHistoryItem(BaseModel):
    id: int
    total_score: int
    risk_level: str
    risk_label: str
    risk_color: str
    created_at: datetime

    model_config = {"from_attributes": True}
