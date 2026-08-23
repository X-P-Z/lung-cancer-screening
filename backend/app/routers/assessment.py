from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.assessment import AssessmentSubmit, AssessmentResult, AssessmentHistoryItem
from app.services import assessment_service
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/api/assessment", tags=["评估"])


@router.post("/submit", response_model=AssessmentResult, summary="提交评估")
def submit_assessment(
    data: AssessmentSubmit,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return assessment_service.submit_assessment(db, current_user, data)


@router.get("/history", response_model=list[AssessmentHistoryItem], summary="获取评估历史")
def get_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return assessment_service.get_history(db, current_user)


@router.get("/{assessment_id}", response_model=AssessmentResult, summary="获取评估详情")
def get_assessment_detail(
    assessment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return assessment_service.get_assessment_result(db, current_user, assessment_id)
