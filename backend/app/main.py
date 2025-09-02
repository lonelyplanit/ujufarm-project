from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.location import router as location_router

# FastAPI 앱 생성
app = FastAPI(
    title="스마트팜 위치 정보 API",
    description="위치 기반 스마트팜 정보 시스템 API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS 미들웨어 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(location_router)


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "스마트팜 위치 정보 API에 오신 것을 환영합니다!",
        "docs": "/docs",
        "health": "/api/v1/health"
    }


@app.get("/ping")
async def ping():
    """핑 테스트"""
    return {"message": "pong"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )

