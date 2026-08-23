from datetime import datetime

from sqlalchemy import Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Assessment(Base):
    __tablename__ = "assessments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    # 评估因子
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    smoking_status: Mapped[str] = mapped_column(String(20), nullable=False)  # never/quit/current
    pack_years: Mapped[float] = mapped_column(Float, nullable=True, default=0)
    secondhand_smoke: Mapped[bool] = mapped_column(Boolean, default=False)
    family_history: Mapped[bool] = mapped_column(Boolean, default=False)
    lung_disease: Mapped[bool] = mapped_column(Boolean, default=False)
    occupational_exposure: Mapped[bool] = mapped_column(Boolean, default=False)

    # 评估结果
    total_score: Mapped[int] = mapped_column(Integer, nullable=False)
    risk_level: Mapped[str] = mapped_column(String(10), nullable=False)  # low/medium/high

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    # 关联用户
    user = relationship("User", back_populates="assessments")
