from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.assessment import Assessment
from app.models.user import User
from app.schemas.assessment import (
    AssessmentSubmit,
    AssessmentResult,
    AssessmentHistoryItem,
    FactorScore,
)


# ============================================================
# 风险因子评分规则
# ============================================================

RISK_LEVELS = {
    "low": {"label": "低风险", "color": "#52c41a", "range": "0-5分"},
    "medium": {"label": "中风险", "color": "#faad14", "range": "6-12分"},
    "high": {"label": "高风险", "color": "#f5222d", "range": "13-26分"},
}

RISK_ADVICE = {
    "low": (
        "您的肺癌风险评估为低风险。建议保持健康生活方式，"
        "远离烟草，定期进行常规体检即可。如有疑虑，可咨询社区卫生服务中心。"
    ),
    "medium": (
        "您的肺癌风险评估为中风险。建议每年进行一次低剂量螺旋CT（LDCT）筛查，"
        "这是目前最有效的肺癌早期筛查手段。同时建议戒烟、减少有害环境暴露，"
        "并定期到医院进行肺功能检查。"
    ),
    "high": (
        "您的肺癌风险评估为高风险。强烈建议尽快到正规医院进行低剂量螺旋CT（LDCT）筛查，"
        "并咨询呼吸内科或胸外科专科医生。同时建议立即戒烟，"
        "避免职业暴露，保持良好的生活习惯。早发现、早诊断、早治疗是提高肺癌治愈率的关键。"
    ),
}


def _calc_age_score(age: int) -> int:
    if age < 40:
        return 0
    elif age < 50:
        return 2
    elif age < 60:
        return 4
    else:
        return 5


def _calc_smoking_score(smoking_status: str) -> int:
    return {"never": 0, "quit": 2, "current": 4}[smoking_status]


def _calc_pack_years_score(pack_years: float) -> int:
    if pack_years <= 0:
        return 0
    elif pack_years < 10:
        return 1
    elif pack_years < 20:
        return 2
    elif pack_years < 30:
        return 3
    else:
        return 5


def calculate_score(data: AssessmentSubmit) -> tuple[int, str, list[FactorScore]]:
    """
    计算评估得分，返回 (总分, 风险等级, 各因子得分详情)
    """
    factors: list[FactorScore] = []

    # 1. 年龄
    age_score = _calc_age_score(data.age)
    age_label = f"{data.age}岁"
    factors.append(FactorScore(name="age", label="年龄", value=age_label, score=age_score, max_score=5))

    # 2. 吸烟状态
    smoking_score = _calc_smoking_score(data.smoking_status)
    smoking_labels = {"never": "从不吸烟", "quit": "已戒烟", "current": "当前吸烟"}
    factors.append(
        FactorScore(
            name="smoking_status",
            label="吸烟状态",
            value=smoking_labels[data.smoking_status],
            score=smoking_score,
            max_score=4,
        )
    )

    # 3. 吸烟包年
    pack_years_score = _calc_pack_years_score(data.pack_years)
    factors.append(
        FactorScore(
            name="pack_years",
            label="吸烟包年数",
            value=f"{data.pack_years} 包年",
            score=pack_years_score,
            max_score=5,
        )
    )

    # 4. 二手烟
    shs_score = 2 if data.secondhand_smoke else 0
    factors.append(
        FactorScore(
            name="secondhand_smoke",
            label="二手烟暴露",
            value="有" if data.secondhand_smoke else "无",
            score=shs_score,
            max_score=2,
        )
    )

    # 5. 家族史
    family_score = 4 if data.family_history else 0
    factors.append(
        FactorScore(
            name="family_history",
            label="肺癌家族史",
            value="一级亲属有" if data.family_history else "无",
            score=family_score,
            max_score=4,
        )
    )

    # 6. 慢性肺病
    lung_score = 3 if data.lung_disease else 0
    factors.append(
        FactorScore(
            name="lung_disease",
            label="慢性肺病史",
            value="有" if data.lung_disease else "无",
            score=lung_score,
            max_score=3,
        )
    )

    # 7. 职业暴露
    occ_score = 3 if data.occupational_exposure else 0
    factors.append(
        FactorScore(
            name="occupational_exposure",
            label="职业暴露",
            value="有" if data.occupational_exposure else "无",
            score=occ_score,
            max_score=3,
        )
    )

    total = age_score + smoking_score + pack_years_score + shs_score + family_score + lung_score + occ_score

    # 确定风险等级
    if total <= 5:
        level = "low"
    elif total <= 12:
        level = "medium"
    else:
        level = "high"

    return total, level, factors


def submit_assessment(db: Session, user: User, data: AssessmentSubmit) -> AssessmentResult:
    """提交评估并保存到数据库"""
    total_score, risk_level, factor_scores = calculate_score(data)

    assessment = Assessment(
        user_id=user.id,
        age=data.age,
        smoking_status=data.smoking_status,
        pack_years=data.pack_years,
        secondhand_smoke=data.secondhand_smoke,
        family_history=data.family_history,
        lung_disease=data.lung_disease,
        occupational_exposure=data.occupational_exposure,
        total_score=total_score,
        risk_level=risk_level,
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    level_info = RISK_LEVELS[risk_level]
    return AssessmentResult(
        id=assessment.id,
        age=assessment.age,
        smoking_status=assessment.smoking_status,
        pack_years=assessment.pack_years,
        secondhand_smoke=assessment.secondhand_smoke,
        family_history=assessment.family_history,
        lung_disease=assessment.lung_disease,
        occupational_exposure=assessment.occupational_exposure,
        total_score=assessment.total_score,
        risk_level=assessment.risk_level,
        risk_label=level_info["label"],
        risk_color=level_info["color"],
        risk_advice=RISK_ADVICE[risk_level],
        factor_scores=factor_scores,
        created_at=assessment.created_at,
    )


def get_assessment_result(db: Session, user: User, assessment_id: int) -> AssessmentResult:
    """获取单次评估结果"""
    assessment = db.query(Assessment).filter(
        Assessment.id == assessment_id, Assessment.user_id == user.id
    ).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="评估记录不存在")

    # 重新计算因子得分（用于展示）
    dummy = AssessmentSubmit(
        age=assessment.age,
        smoking_status=assessment.smoking_status,
        pack_years=assessment.pack_years,
        secondhand_smoke=assessment.secondhand_smoke,
        family_history=assessment.family_history,
        lung_disease=assessment.lung_disease,
        occupational_exposure=assessment.occupational_exposure,
    )
    _, _, factor_scores = calculate_score(dummy)
    level_info = RISK_LEVELS[assessment.risk_level]

    return AssessmentResult(
        id=assessment.id,
        age=assessment.age,
        smoking_status=assessment.smoking_status,
        pack_years=assessment.pack_years,
        secondhand_smoke=assessment.secondhand_smoke,
        family_history=assessment.family_history,
        lung_disease=assessment.lung_disease,
        occupational_exposure=assessment.occupational_exposure,
        total_score=assessment.total_score,
        risk_level=assessment.risk_level,
        risk_label=level_info["label"],
        risk_color=level_info["color"],
        risk_advice=RISK_ADVICE[assessment.risk_level],
        factor_scores=factor_scores,
        created_at=assessment.created_at,
    )


def get_history(db: Session, user: User) -> list[AssessmentHistoryItem]:
    """获取用户的评估历史"""
    records = (
        db.query(Assessment)
        .filter(Assessment.user_id == user.id)
        .order_by(Assessment.created_at.desc())
        .all()
    )
    result = []
    for r in records:
        info = RISK_LEVELS[r.risk_level]
        result.append(
            AssessmentHistoryItem(
                id=r.id,
                total_score=r.total_score,
                risk_level=r.risk_level,
                risk_label=info["label"],
                risk_color=info["color"],
                created_at=r.created_at,
            )
        )
    return result
