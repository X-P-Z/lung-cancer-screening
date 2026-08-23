from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.services import admin_service
from app.utils.dependencies import require_admin

router = APIRouter(prefix="/api/admin", tags=["管理后台"])


@router.get("/stats", summary="系统统计数据")
def get_stats(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    return admin_service.get_stats(db)


@router.get("/users", summary="用户列表")
def get_users(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    return admin_service.get_users(db, page, size)


@router.get("/assessments", summary="所有评估记录")
def get_all_assessments(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    risk_level: str | None = Query(None, pattern="^(low|medium|high)$"),
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    return admin_service.get_all_assessments(db, page, size, risk_level)


@router.delete("/users/{user_id}", summary="删除用户")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    success = admin_service.delete_user(db, user_id)
    if not success:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="用户不存在")
    return {"message": "删除成功"}
