from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.assessment import Assessment


def get_stats(db: Session) -> dict:
    """获取系统统计数据"""
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_assessments = db.query(func.count(Assessment.id)).scalar() or 0

    # 风险等级分布
    distribution = (
        db.query(Assessment.risk_level, func.count(Assessment.id))
        .group_by(Assessment.risk_level)
        .all()
    )
    risk_distribution = {level: count for level, count in distribution}

    # 最近7天每日评估数
    from datetime import datetime, timedelta

    seven_days_ago = datetime.now() - timedelta(days=7)
    daily_counts = (
        db.query(
            func.date(Assessment.created_at).label("date"),
            func.count(Assessment.id).label("count"),
        )
        .filter(Assessment.created_at >= seven_days_ago)
        .group_by(func.date(Assessment.created_at))
        .order_by(func.date(Assessment.created_at))
        .all()
    )
    daily_data = [{"date": str(d), "count": c} for d, c in daily_counts]

    return {
        "total_users": total_users,
        "total_assessments": total_assessments,
        "risk_distribution": risk_distribution,
        "daily_assessments": daily_data,
    }


def get_users(db: Session, page: int = 1, size: int = 20) -> dict:
    """获取用户列表（分页）"""
    query = db.query(User).order_by(User.created_at.desc())
    total = query.count()
    users = query.offset((page - 1) * size).limit(size).all()
    return {
        "total": total,
        "page": page,
        "size": size,
        "items": [
            {
                "id": u.id,
                "username": u.username,
                "name": u.name,
                "phone": u.phone,
                "role": u.role,
                "created_at": u.created_at.isoformat(),
            }
            for u in users
        ],
    }


def get_all_assessments(
    db: Session, page: int = 1, size: int = 20, risk_level: str | None = None
) -> dict:
    """获取所有评估记录（分页，可筛选）"""
    query = db.query(Assessment).order_by(Assessment.created_at.desc())
    if risk_level:
        query = query.filter(Assessment.risk_level == risk_level)

    total = query.count()
    records = query.offset((page - 1) * size).limit(size).all()

    return {
        "total": total,
        "page": page,
        "size": size,
        "items": [
            {
                "id": r.id,
                "user_id": r.user_id,
                "username": r.user.username if r.user else "未知",
                "age": r.age,
                "smoking_status": r.smoking_status,
                "total_score": r.total_score,
                "risk_level": r.risk_level,
                "created_at": r.created_at.isoformat(),
            }
            for r in records
        ],
    }


def delete_user(db: Session, user_id: int) -> bool:
    """删除用户及其评估记录"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True
