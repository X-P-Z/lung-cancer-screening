from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import engine, Base
from app.routers import auth, assessment, admin

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="居民肺癌早筛自助评估系统",
    description="基于多维度风险因子的肺癌风险评估API",
    version="1.0.0",
)

# CORS 跨域配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth.router)
app.include_router(assessment.router)
app.include_router(admin.router)


@app.get("/", tags=["健康检查"])
def root():
    return {"message": "居民肺癌早筛自助评估系统 API", "version": "1.0.0"}


@app.get("/health", tags=["健康检查"])
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
